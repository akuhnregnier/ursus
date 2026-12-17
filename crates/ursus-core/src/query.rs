//! Graph queries, kept edge-name agnostic: transitive dependency closure (`depends_on` BFS keeping the minimal
//! depth), group subgraph (transitive `contains` closure) and text search. Pinned by `tests/golden/query`.
use crate::constraints::{affected_by, effective_constraints, propagated_decisions, Origin};
use crate::model::Graph;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::collections::{BTreeMap, VecDeque};

/// Which way to follow edges.
#[derive(Clone, Copy, Debug, Default, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum Direction {
    /// Source to target (e.g. dependencies of a `depends_on` source).
    #[default]
    Out,
    /// Target to source (inverse edges, e.g. dependents).
    In,
    Both,
}

/// Minimal hop count from `start` (0 for `start` itself) over edges whose type is in `types`
/// (empty = all). `None` = unreachable. `max_depth` bounds the search.
pub fn reach_depths(
    g: &Graph,
    start: usize,
    types: &[String],
    dir: Direction,
    max_depth: Option<usize>,
) -> Vec<Option<usize>> {
    let n = g.nodes.len();
    let mut depth = vec![None; n];
    if start >= n {
        return depth;
    }
    let (mut out, mut inc) = (vec![vec![]; n], vec![vec![]; n]);
    for e in g
        .edges
        .iter()
        .filter(|e| types.is_empty() || types.contains(&e.ty))
    {
        out[e.from].push(e.to);
        inc[e.to].push(e.from);
    }
    depth[start] = Some(0);
    let mut q = VecDeque::from([start]);
    while let Some(u) = q.pop_front() {
        let d = depth[u].unwrap();
        if max_depth.is_some_and(|m| d >= m) {
            continue;
        }
        let (a, b): (&[usize], &[usize]) = match dir {
            Direction::Out => (&out[u], &[]),
            Direction::In => (&inc[u], &[]),
            Direction::Both => (&out[u], &inc[u]),
        };
        for &v in a.iter().chain(b) {
            if depth[v].is_none() {
                depth[v] = Some(d + 1);
                q.push_back(v);
            }
        }
    }
    depth
}

/// Nodes reachable from `start` over `types` in direction `dir` (excluding `start`), as
/// `(index, depth)` sorted by depth then id (dependency listing order).
pub fn reachable(
    g: &Graph,
    start: usize,
    types: &[String],
    dir: Direction,
    max_depth: Option<usize>,
) -> Vec<(usize, usize)> {
    let mut v: Vec<(usize, usize)> = reach_depths(g, start, types, dir, max_depth)
        .into_iter()
        .enumerate()
        .filter_map(|(i, d)| d.filter(|_| i != start).map(|d| (i, d)))
        .collect();
    v.sort_by(|a, b| {
        a.1.cmp(&b.1)
            .then_with(|| g.nodes[a.0].id.cmp(&g.nodes[b.0].id))
    });
    v
}

/// Group subgraph: `group` plus its transitive `contains` closure (the group node itself is first). Containment edge type comes from `g.rules.contains`.
pub fn group_subgraph(g: &Graph, group: usize) -> Vec<usize> {
    let c = &g.rules.contains;
    if c.is_empty() {
        return vec![group];
    }
    let mut v: Vec<usize> = reach_depths(g, group, std::slice::from_ref(c), Direction::Out, None)
        .into_iter()
        .enumerate()
        .filter_map(|(i, d)| d.map(|_| i))
        .collect();
    v.sort_unstable();
    v
}

/// Search semantics: trimmed, case-insensitive substring over id, title,
/// description, expectation, statement, verification (strings or string arrays) and
/// `metadata.{rationale,notes,owner,tags,rejected_alternatives[].{title,reason}}`.
/// An empty query matches nothing.
pub fn search_text(node: &crate::model::Node, query: &str) -> bool {
    let q = query.trim().to_lowercase();
    if q.is_empty() {
        return false;
    }
    let s = |v: Option<&serde_json::Value>| -> String {
        match v {
            Some(serde_json::Value::String(s)) => s.clone(),
            Some(serde_json::Value::Array(a)) => a
                .iter()
                .map(|x| x.as_str().unwrap_or(""))
                .collect::<Vec<_>>()
                .join(" "),
            _ => String::new(),
        }
    };
    let d = &node.data;
    let mut parts = vec![node.id.clone()];
    for f in [
        "title",
        "description",
        "expectation",
        "statement",
        "verification",
    ] {
        parts.push(s(d.get(f)));
    }
    if let Some(m) = d.get("metadata").filter(|m| m.is_object()) {
        for f in ["rationale", "notes", "owner", "tags"] {
            parts.push(s(m.get(f)));
        }
        for alt in m
            .get("rejected_alternatives")
            .and_then(|a| a.as_array())
            .into_iter()
            .flatten()
        {
            if alt.is_object() {
                parts.push(format!("{} {}", s(alt.get("title")), s(alt.get("reason"))));
            }
        }
    }
    parts.join(" ").to_lowercase().contains(&q)
}

/// A linked node as listed by [`show`] and [`context`].
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Link {
    pub edge: String,
    pub id: String,
    pub title: String,
}

/// A node with the links out of and into it (each sorted by edge type, then id).
#[derive(Clone, Debug, Serialize)]
pub struct NodeView {
    pub node: Value,
    pub links_out: Vec<Link>,
    pub links_in: Vec<Link>,
}

/// `ursus show`: the node and its neighbours. Panics if `i` is out of range.
pub fn show(g: &Graph, i: usize) -> NodeView {
    let side = |out: bool| {
        let mut v: Vec<Link> = g
            .edges
            .iter()
            .filter(|e| if out { e.from == i } else { e.to == i })
            .map(|e| {
                let n = &g.nodes[if out { e.to } else { e.from }];
                Link {
                    edge: e.ty.clone(),
                    id: n.id.clone(),
                    title: n.label.clone(),
                }
            })
            .collect();
        v.sort_by(|a, b| (&a.edge, &a.id).cmp(&(&b.edge, &b.id)));
        v
    };
    NodeView {
        node: g.nodes[i].data.clone(),
        links_out: side(true),
        links_in: side(false),
    }
}

/// First of `statement`, `expectation`, `description` that is a string, else empty.
pub fn body(n: &crate::model::Node) -> String {
    ["statement", "expectation", "description"]
        .iter()
        .find_map(|k| n.data.get(k).and_then(Value::as_str))
        .unwrap_or("")
        .to_owned()
}

/// One effective constraint of a node. `text` is set for the node's own `constraints[]` strings; otherwise
/// `body` is the constraining node's normative text. `title` is for display only (not serialised).
#[derive(Clone, Debug, Serialize)]
pub struct ConstraintView {
    pub source: String,
    pub text: Option<String>,
    /// `own` (a `constraints[]` string), `direct` (constrainer on the node), `inherited` (via `contains`),
    /// `layer` or `direct+layer`.
    pub origin: &'static str,
    pub inherited: bool,
    pub distance: usize,
    pub via_layers: Vec<String>,
    /// Nearest of `via_layers`.
    pub layer: Option<String>,
    /// Node ids from the source to the node (`[node]` for own text), see `EffectiveConstraint::path`.
    pub path: Vec<String>,
    pub body: Option<String>,
    #[serde(skip)]
    pub title: String,
}

/// The single derivation of a node's effective constraints with origin, layer and source path, as ids and
/// text ready to render (`ursus context`, sgui). Panics if `i` is out of range.
pub fn constraints_of(g: &Graph, i: usize) -> Vec<ConstraintView> {
    let ids = |v: &[usize]| -> Vec<String> { v.iter().map(|&l| g.nodes[l].id.clone()).collect() };
    effective_constraints(g, i)
        .into_iter()
        .map(|c| ConstraintView {
            source: g.nodes[c.source].id.clone(),
            origin: match (c.text.is_some(), c.origin, c.inherited) {
                (true, _, _) => "own",
                (_, Origin::Layer, _) => "layer",
                (_, Origin::DirectAndLayer, _) => "direct+layer",
                (_, _, true) => "inherited",
                _ => "direct",
            },
            inherited: c.inherited,
            distance: c.distance,
            via_layers: ids(&c.via_layers),
            layer: c.via_layer.map(|l| g.nodes[l].id.clone()),
            path: ids(&c.path),
            body: c.text.is_none().then(|| body(&g.nodes[c.source])),
            text: c.text,
            title: g.nodes[c.source].label.clone(),
        })
        .collect()
}

/// A node reached from the subject, `hops` away.
#[derive(Clone, Debug, Serialize)]
pub struct Reached {
    pub id: String,
    pub hops: usize,
    #[serde(skip)]
    pub title: String,
}

/// Dependency entry serialised with its body.
#[derive(Clone, Debug, Serialize)]
pub struct Dependency {
    pub id: String,
    pub hops: usize,
    pub body: String,
    #[serde(skip)]
    pub title: String,
}

#[derive(Clone, Debug, Serialize)]
pub struct LayerDecision {
    pub id: String,
    pub distance: usize,
    pub via_layers: Vec<String>,
    #[serde(skip)]
    pub title: String,
    #[serde(skip)]
    pub body: String,
}

/// Everything an agent needs to implement a node (`ursus context`).
#[derive(Clone, Debug, Serialize)]
pub struct Context {
    pub node: Value,
    pub constraints: Vec<ConstraintView>,
    /// Transitive `contains` ancestors, nearest first.
    pub ancestors: Vec<Reached>,
    /// Transitive `depends_on` targets, nearest first.
    pub dependencies: Vec<Dependency>,
    pub layer_decisions: Vec<LayerDecision>,
}

/// `ursus context`: effective constraints, `contains` ancestors, transitive dependencies and
/// layer-propagated decisions of node `i`. Panics if `i` is out of range.
pub fn context(g: &Graph, i: usize) -> Context {
    let ids = |v: &[usize]| -> Vec<String> { v.iter().map(|&l| g.nodes[l].id.clone()).collect() };
    let constraints = constraints_of(g, i);
    let ancestors = reachable(g, i, &["contains".into()], Direction::In, None)
        .into_iter()
        .map(|(j, hops)| Reached {
            id: g.nodes[j].id.clone(),
            hops,
            title: g.nodes[j].label.clone(),
        })
        .collect();
    let dependencies = reachable(g, i, &["depends_on".into()], Direction::Out, None)
        .into_iter()
        .map(|(j, hops)| Dependency {
            id: g.nodes[j].id.clone(),
            hops,
            body: body(&g.nodes[j]),
            title: g.nodes[j].label.clone(),
        })
        .collect();
    let layer_decisions = propagated_decisions(g, i)
        .into_iter()
        .map(|d| LayerDecision {
            id: g.nodes[d.decision].id.clone(),
            distance: d.distance,
            via_layers: ids(&d.via_layers),
            title: g.nodes[d.decision].label.clone(),
            body: body(&g.nodes[d.decision]),
        })
        .collect();
    Context {
        node: g.nodes[i].data.clone(),
        constraints,
        ancestors,
        dependencies,
        layer_decisions,
    }
}

/// Nodes whose spec changes when node `X` changes (`ursus affected`).
#[derive(Clone, Debug, Serialize)]
pub struct Affected {
    /// `X` is an effective constraint on these (direct, inherited via `contains`, or layer), nearest first; `hops` = constraint distance.
    pub constrained: Vec<Reached>,
    /// `X` is a decision propagated to these through layers, nearest first; `hops` = layer distance.
    pub decided: Vec<Reached>,
    /// Transitive `depends_on` dependents of `X`, nearest first; `hops` = dependency depth.
    pub dependents: Vec<Reached>,
}

/// What must be revisited after a change to node `i`. Panics if `i` is out of range.
pub fn affected(g: &Graph, i: usize) -> Affected {
    let reached = |v: Vec<(usize, usize)>| -> Vec<Reached> {
        v.into_iter()
            .map(|(j, hops)| Reached {
                id: g.nodes[j].id.clone(),
                hops,
                title: g.nodes[j].label.clone(),
            })
            .collect()
    };
    let (constrained, decided) = affected_by(g, i);
    let others = |v: Vec<(usize, usize)>| v.into_iter().filter(|&(j, _)| j != i).collect();
    Affected {
        constrained: reached(others(constrained)),
        decided: reached(others(decided)),
        dependents: reached(reachable(g, i, &["depends_on".into()], Direction::In, None)),
    }
}

/// Counts for `ursus stats`.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Stats {
    pub nodes: usize,
    pub edges: usize,
    pub dangling: usize,
    pub node_types: BTreeMap<String, usize>,
    pub edge_types: BTreeMap<String, usize>,
}

pub fn stats(g: &Graph) -> Stats {
    let count = |keys: Vec<&String>| {
        let mut m = BTreeMap::new();
        for k in keys {
            *m.entry(k.clone()).or_insert(0usize) += 1;
        }
        m
    };
    Stats {
        nodes: g.nodes.len(),
        edges: g.edges.len(),
        dangling: g.dangling.len(),
        node_types: count(g.nodes.iter().map(|n| &n.ty).collect()),
        edge_types: count(g.edges.iter().map(|e| &e.ty).collect()),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn graph() -> Graph {
        let nodes = [
            json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B"]}}),
            json!({"id": "B", "type": "behavior", "title": "Beh", "expectation": "does the thing", "links": {"depends_on": ["D"], "constrains": ["Z"]}}),
            json!({"id": "D", "type": "domain", "title": "Dom", "statement": "a domain"}),
        ];
        let refs: Vec<Value> = nodes.iter().map(|n| json!({"id": n["id"]})).collect();
        let map: serde_json::Map<String, Value> = nodes
            .into_iter()
            .map(|n| (n["id"].as_str().unwrap().to_owned(), n))
            .collect();
        Graph::from_bundle(&json!({"graph": {"nodes": refs}, "nodes": map})).unwrap()
    }

    #[test]
    fn show_lists_sorted_links_both_ways() {
        let g = graph();
        let v = show(&g, g.index_of("B").unwrap());
        assert_eq!(v.links_out.len(), 1);
        assert_eq!(v.links_out[0].id, "D");
        assert_eq!(v.links_in[0].edge, "contains");
        assert_eq!(v.links_in[0].title, "Feat");
    }

    #[test]
    fn context_gathers_ancestors_and_dependencies() {
        let g = graph();
        let c = context(&g, g.index_of("B").unwrap());
        assert_eq!(c.ancestors.len(), 1);
        assert_eq!(c.ancestors[0].id, "F");
        assert_eq!(c.dependencies[0].id, "D");
        assert_eq!(c.dependencies[0].body, "a domain");
        let j = serde_json::to_value(&c).unwrap();
        assert!(j["ancestors"][0].get("title").is_none());
        assert_eq!(j["dependencies"][0]["hops"], 1);
    }

    #[test]
    fn constraints_of_reports_origin_source_and_path() {
        let nodes = [
            json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B"]}}),
            json!({"id": "P", "type": "policy", "title": "Pol", "statement": "be nice", "links": {"constrains": ["F"]}}),
            json!({"id": "B", "type": "behavior", "title": "Beh", "constraints": ["own rule"]}),
        ];
        let refs: Vec<Value> = nodes.iter().map(|n| json!({"id": n["id"]})).collect();
        let map: serde_json::Map<String, Value> = nodes
            .into_iter()
            .map(|n| (n["id"].as_str().unwrap().to_owned(), n))
            .collect();
        let g = Graph::from_bundle(&json!({"graph": {"nodes": refs}, "nodes": map})).unwrap();
        let v = constraints_of(&g, g.index_of("B").unwrap());
        assert_eq!(v.len(), 2);
        assert_eq!(
            (v[0].origin, v[0].text.as_deref()),
            ("own", Some("own rule"))
        );
        assert_eq!((v[1].origin, v[1].source.as_str()), ("inherited", "P"));
        assert_eq!(v[1].path, ["P", "F", "B"]);
        assert!(v[1].inherited && v[1].layer.is_none());
        assert_eq!(context(&g, g.index_of("B").unwrap()).constraints.len(), 2);
    }

    #[test]
    fn stats_counts_by_type() {
        let s = stats(&graph());
        assert_eq!((s.nodes, s.edges, s.dangling), (3, 2, 1));
        assert_eq!(s.node_types["behavior"], 1);
        assert_eq!(s.edge_types["contains"], 1);
    }
}
