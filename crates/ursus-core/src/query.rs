//! Graph queries, kept edge-name agnostic: transitive dependency closure (`depends_on` BFS keeping the minimal
//! depth), group subgraph (transitive `contains` closure) and text search. Pinned by `tests/golden/query`.
use crate::constraints::{
    affected_by, binding, effective_constraints, propagated_decisions, Origin,
};
use crate::model::Graph;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::collections::{BTreeMap, BTreeSet, HashMap, VecDeque};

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
/// description, expectation, statement, constraints, verification (every text in it, of structured checks too) and
/// `metadata.{rationale,notes,owner,tags,rejected_alternatives[].{title,reason}}`.
/// An empty query matches nothing.
pub fn search_text(node: &crate::model::Node, query: &str) -> bool {
    let q = query.trim().to_lowercase();
    if q.is_empty() {
        return false;
    }
    fn text(v: &Value) -> String {
        match v {
            Value::String(s) => s.clone(),
            Value::Array(a) => a.iter().map(text).collect::<Vec<_>>().join(" "),
            Value::Object(o) => o.values().map(text).collect::<Vec<_>>().join(" "),
            _ => String::new(),
        }
    }
    let s = |v: Option<&Value>| v.map(text).unwrap_or_default();
    let d = &node.data;
    let mut parts = vec![node.id.clone()];
    for f in [
        "title",
        "description",
        "expectation",
        "statement",
        "constraints",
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

fn strings(node: &Value, field: &str) -> Vec<String> {
    let list = node.get(field).and_then(Value::as_array);
    let texts = list.into_iter().flatten().filter_map(Value::as_str);
    texts.map(str::to_owned).collect()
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
    /// The constraining node's own `constraints[]`, which bind as much as its `body` (empty for own text).
    pub constraints: Vec<String>,
    #[serde(skip)]
    pub title: String,
}

/// The single derivation of a node's effective constraints with origin, layer and source path, as ids and
/// text ready to render (viewers; `context` builds on it). Panics if `i` is out of range.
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
            constraints: match &c.text {
                Some(_) => vec![],
                None => strings(&g.nodes[c.source].data, "constraints"),
            },
            text: c.text,
            title: g.nodes[c.source].label.clone(),
        })
        .collect()
}

/// A node reached from the subject, `hops` away.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Reached {
    pub id: String,
    pub hops: usize,
    pub title: String,
}

fn reached(g: &Graph, v: impl IntoIterator<Item = (usize, usize)>) -> Vec<Reached> {
    v.into_iter()
        .map(|(j, hops)| Reached {
            id: g.nodes[j].id.clone(),
            hops,
            title: g.nodes[j].label.clone(),
        })
        .collect()
}

/// A node whose text binds the subject.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Rule {
    pub id: String,
    /// `direct`, `inherited`, `layer` or `direct+layer` as in [`ConstraintView`]; `layer-decision` for a
    /// decision that arrives through a layer without constraining anything.
    pub origin: &'static str,
    /// Node ids from the rule to the subject (empty for a `layer-decision`).
    pub path: Vec<String>,
    pub via_layers: Vec<String>,
}

/// One requested node of a [`Brief`]: the node itself and which other nodes matter to it, by id.
#[derive(Clone, Debug, Serialize)]
pub struct Context {
    pub node: Value,
    /// Not asked for, but something asked for depends on it (see [`context`]).
    pub basis: bool,
    pub rules: Vec<Rule>,
    /// Transitive `implements` targets, nearest first.
    pub implements: Vec<Reached>,
    /// Transitive `depends_on` targets, nearest first.
    pub depends_on: Vec<Reached>,
    /// Transitive `contains` ancestors, nearest first.
    pub within: Vec<Reached>,
    /// Direct `contains` members.
    pub contains: Vec<Reached>,
}

/// A rule that binds every node of a [`Brief`] (except itself, if it is one of them).
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Shared {
    pub id: String,
    pub title: String,
    /// As in [`Rule`]; `None` when it reaches some nodes directly and others through a group.
    pub origin: Option<&'static str>,
    pub via_layers: Vec<String>,
}

/// A group around the requested nodes.
#[derive(Clone, Debug, Serialize)]
pub struct Group {
    pub node: Value,
    /// Direct members of a requested node's parent that are not in the brief: they exist, but are other work.
    pub others: Vec<Reached>,
}

/// Everything needed to implement the requested nodes (`ursus context`), each node's text exactly once.
#[derive(Clone, Debug, Serialize)]
pub struct Brief {
    pub nodes: Vec<Context>,
    /// Rules that bind all of several `nodes`; they are in the `rules` of each node as well.
    pub shared: Vec<Shared>,
    /// Rules and `implements` targets in full, `depends_on` targets without `verification` and `metadata`
    /// (relied on, not to be built or verified here).
    pub referenced: Vec<Value>,
    pub groups: Vec<Group>,
    /// Nodes named in the text above whose own text is not included.
    pub mentioned: Vec<Reached>,
    /// Nodes in full above that another node replaces, with the ids of those that `supersedes` them.
    pub superseded: BTreeMap<String, Vec<String>>,
}

/// A rule in an [`Outline`], with its normative text only.
#[derive(Clone, Debug, Serialize)]
pub struct OutlineRule {
    pub id: String,
    #[serde(rename = "type")]
    pub ty: String,
    pub title: String,
    pub severity: Option<String>,
    pub text: String,
    pub constraints: Vec<String>,
    /// The nodes of the outline that it binds, in their order there.
    pub binds: Vec<String>,
    pub superseded_by: Vec<String>,
}

#[derive(Clone, Debug, Serialize)]
pub struct OutlineNode {
    pub id: String,
    #[serde(rename = "type")]
    pub ty: String,
    pub title: String,
    /// Links from the requested node to this one along `contains`, on the way it was first found.
    pub depth: usize,
    pub superseded_by: Vec<String>,
}

/// What is in some groups and which rules bind there (`ursus context --outline`).
#[derive(Clone, Debug, Serialize)]
pub struct Outline {
    /// Each group is followed by what it contains.
    pub nodes: Vec<OutlineNode>,
    pub rules: Vec<OutlineRule>,
}

/// The outline of the nodes `asked` and everything they contain. Panics if an index is out of range.
pub fn outline(g: &Graph, asked: &[usize]) -> Outline {
    let mut order: Vec<(usize, usize)> = vec![];
    let mut seen = vec![false; g.nodes.len()];
    let mut stack: Vec<(usize, usize)> = asked.iter().rev().map(|&i| (i, 0)).collect();
    while let Some((i, depth)) = stack.pop() {
        if std::mem::replace(&mut seen[i], true) {
            continue;
        }
        order.push((i, depth));
        let members = reachable(g, i, &["contains".into()], Direction::Out, Some(1));
        stack.extend(members.iter().rev().map(|&(j, _)| (j, depth + 1)));
    }
    let mut rules: Vec<OutlineRule> = vec![];
    for &(i, _) in &order {
        for r in rules_of(g, i) {
            if let Some(known) = rules.iter_mut().find(|x| x.id == r.id) {
                known.binds.push(g.nodes[i].id.clone());
                continue;
            }
            let j = g.index_of(&r.id).expect("id taken from the graph");
            let d = &g.nodes[j].data;
            let text = |k: &str| d.get(k).and_then(Value::as_str).map(str::to_owned);
            let own = d.get("constraints").and_then(Value::as_array);
            rules.push(OutlineRule {
                ty: g.nodes[j].ty.clone(),
                title: text("title").unwrap_or_default(),
                severity: text("severity"),
                text: ["statement", "expectation", "description"]
                    .iter()
                    .find_map(|k| text(k))
                    .unwrap_or_default(),
                constraints: own
                    .into_iter()
                    .flatten()
                    .filter_map(|c| c.as_str().map(str::to_owned))
                    .collect(),
                binds: vec![g.nodes[i].id.clone()],
                superseded_by: superseded_by(g, j),
                id: r.id,
            });
        }
    }
    let node = |&(i, depth): &(usize, usize)| OutlineNode {
        id: g.nodes[i].id.clone(),
        ty: g.nodes[i].ty.clone(),
        title: g.nodes[i].label.clone(),
        depth,
        superseded_by: superseded_by(g, i),
    };
    Outline {
        nodes: order.iter().map(node).collect(),
        rules,
    }
}

/// The nodes whose text binds node `i`: its effective constraints, then the decisions its layers bring.
fn rules_of(g: &Graph, i: usize) -> Vec<Rule> {
    let mut rules: Vec<Rule> = constraints_of(g, i)
        .into_iter()
        .filter(|c| c.text.is_none() && c.source != g.nodes[i].id)
        .map(|c| Rule {
            id: c.source,
            origin: c.origin,
            path: c.path,
            via_layers: c.via_layers,
        })
        .collect();
    for d in propagated_decisions(g, i) {
        let id = &g.nodes[d.decision].id;
        if d.decision != i && !rules.iter().any(|r| r.id == *id) {
            let layers = d.via_layers.iter().map(|&l| g.nodes[l].id.clone());
            rules.push(Rule {
                id: id.clone(),
                origin: "layer-decision",
                path: vec![],
                via_layers: layers.collect(),
            });
        }
    }
    rules
}

/// The rules that bind each of `nodes`, when there are several. One that takes different layers to them is left
/// out, since no one line could say how it gets there.
fn shared_rules(g: &Graph, nodes: &[Context]) -> Vec<Shared> {
    let mut out: Vec<Shared> = vec![];
    if nodes.len() < 2 {
        return out;
    }
    for r in nodes.iter().flat_map(|c| &c.rules) {
        if out.iter().any(|s| s.id == r.id) {
            continue;
        }
        let subjects = nodes.iter().filter(|c| c.node["id"] != r.id.as_str());
        let on_each: Option<Vec<&Rule>> = subjects
            .map(|c| c.rules.iter().find(|x| x.id == r.id))
            .collect();
        let Some(on_each) = on_each.filter(|v| v.iter().all(|x| x.via_layers == r.via_layers))
        else {
            continue;
        };
        let same = on_each.iter().all(|x| x.origin == r.origin);
        out.push(Shared {
            id: r.id.clone(),
            title: g
                .index_of(&r.id)
                .map_or(String::new(), |j| g.nodes[j].label.clone()),
            origin: same.then_some(r.origin),
            via_layers: r.via_layers.clone(),
        });
    }
    out
}

/// Ids of the nodes that directly `supersedes` node `i`.
pub fn superseded_by(g: &Graph, i: usize) -> Vec<String> {
    let by = |e: &&crate::model::Edge| e.to == i && e.ty == g.rules.supersedes;
    let found = g.edges.iter().filter(by);
    found.map(|e| g.nodes[e.from].id.clone()).collect()
}

/// The requested nodes, each with its transitive `contains` closure when `subtree` is set, in graph order per
/// requested node and without duplicates.
pub fn select(g: &Graph, ids: &[usize], subtree: bool) -> Vec<usize> {
    let mut out = Vec::new();
    for &i in ids {
        let v = if subtree {
            group_subgraph(g, i)
        } else {
            vec![i]
        };
        for j in v {
            if !out.contains(&j) {
                out.push(j);
            }
        }
    }
    out
}

/// `ursus context`: the brief for implementing the nodes `asked`. With `basis`, everything they transitively
/// depend on is treated like them (full text, own rules and contracts), for code that does not have it yet.
/// Panics if an index is out of range.
pub fn context(g: &Graph, asked: &[usize], basis: bool) -> Brief {
    let at = |id: &str| g.index_of(id).expect("id taken from the graph");
    let follow = |i, edge: &str, dir| reachable(g, i, &[edge.to_owned()], dir, None);
    let members = |i| reachable(g, i, &["contains".into()], Direction::Out, Some(1));
    let mut wanted = asked.to_vec();
    if basis {
        for &i in asked {
            for (j, _) in follow(i, "depends_on", Direction::Out) {
                if !wanted.contains(&j) {
                    wanted.push(j);
                }
            }
        }
    }
    let wanted = wanted.as_slice();
    let nodes: Vec<Context> = wanted
        .iter()
        .map(|&i| Context {
            node: g.nodes[i].data.clone(),
            basis: !asked.contains(&i),
            rules: rules_of(g, i),
            implements: reached(g, follow(i, "implements", Direction::Out)),
            depends_on: reached(g, follow(i, "depends_on", Direction::Out)),
            within: reached(g, follow(i, "contains", Direction::In)),
            contains: reached(g, members(i)),
        })
        .collect();

    let push = |v: &mut Vec<usize>, id: &str| {
        let j = at(id);
        if !wanted.contains(&j) && !v.contains(&j) {
            v.push(j);
        }
    };
    let (mut binding, mut relied, mut around) = (vec![], vec![], vec![]);
    for c in &nodes {
        c.rules.iter().for_each(|r| push(&mut binding, &r.id));
        c.implements.iter().for_each(|r| push(&mut binding, &r.id));
        c.depends_on.iter().for_each(|r| push(&mut relied, &r.id));
        c.within.iter().for_each(|r| push(&mut around, &r.id));
    }
    // a replaced rule whose successor does not reach the node itself: the successor's text has to come along
    let mut k = 0;
    while k < binding.len() {
        for id in superseded_by(g, binding[k]) {
            push(&mut binding, &id);
        }
        k += 1;
    }
    relied.retain(|j| !binding.contains(j));
    around.retain(|j| !binding.contains(j) && !relied.contains(j));
    let parents: Vec<&str> = nodes
        .iter()
        .flat_map(|c| &c.within)
        .filter(|r| r.hops == 1)
        .map(|r| r.id.as_str())
        .collect();
    let groups: Vec<Group> = around
        .iter()
        .map(|&j| {
            let mut others = members(j);
            others.retain(|(k, _)| {
                let seen = [wanted, &binding, &relied, &around];
                parents.contains(&g.nodes[j].id.as_str()) && !seen.iter().any(|v| v.contains(k))
            });
            Group {
                node: g.nodes[j].data.clone(),
                others: reached(g, others),
            }
        })
        .collect();
    let referenced: Vec<Value> = binding
        .iter()
        .map(|&j| g.nodes[j].data.clone())
        .chain(relied.iter().map(|&j| {
            let mut d = g.nodes[j].data.clone();
            if let Some(o) = d.as_object_mut() {
                o.shift_remove("verification");
                o.shift_remove("metadata");
            }
            d
        }))
        .collect();

    let mut known: Vec<usize> = [wanted, &binding, &relied, &around].concat();
    let superseded = known
        .iter()
        .map(|&j| (g.nodes[j].id.clone(), superseded_by(g, j)))
        .filter(|(_, by)| !by.is_empty())
        .collect();
    let mut mentioned = vec![];
    let printed = nodes.iter().map(|c| &c.node);
    for n in printed
        .chain(&referenced)
        .chain(groups.iter().map(|x| &x.node))
    {
        for j in named_nodes(g, n) {
            if !known.contains(&j) {
                known.push(j);
                mentioned.push((j, 0));
            }
        }
    }
    Brief {
        shared: shared_rules(g, &nodes),
        nodes,
        referenced,
        groups,
        mentioned: reached(g, mentioned),
        superseded,
    }
}

/// Calls `f` with each id-like word (letters, digits and `-`) in the text fields of `node`, and the field.
/// Its own id, type and links are not text.
fn text_words(node: &Value, mut f: impl FnMut(&str, &str)) {
    fn walk(v: &Value, f: &mut impl FnMut(&str)) {
        match v {
            Value::String(s) => s
                .split(|c: char| !c.is_ascii_alphanumeric() && c != '-')
                .for_each(|w| f(w.trim_matches('-'))),
            Value::Array(a) => a.iter().for_each(|x| walk(x, f)),
            Value::Object(o) => o.values().for_each(|x| walk(x, f)),
            _ => {}
        }
    }
    let skip = ["$schema", "id", "type", "links", "pins"];
    for (k, v) in node.as_object().into_iter().flatten() {
        if !skip.contains(&k.as_str()) {
            walk(v, &mut |w| f(k, w));
        }
    }
}

/// Nodes whose id stands in the text of `node`. Only ids with a `-` count: a plain capitalised word is too
/// often just a word.
fn named_nodes(g: &Graph, node: &Value) -> Vec<usize> {
    let mut out = vec![];
    text_words(node, |_, w| {
        out.extend(w.contains('-').then(|| g.index_of(w)).flatten());
    });
    out
}

/// Where text names `id` (which need not exist any more), as `(node id, field)`: what to reread after a node was
/// removed or renamed.
pub fn mentions(g: &Graph, id: &str) -> Vec<(String, String)> {
    let mut out: Vec<(String, String)> = vec![];
    for n in &g.nodes {
        text_words(&n.data, |field, w| {
            let hit = (n.id.clone(), field.to_owned());
            if w == id && !out.contains(&hit) {
                out.push(hit);
            }
        });
    }
    out
}

/// Nodes whose spec changes when node `X` changes (`ursus affected`).
#[derive(Clone, Debug, Serialize)]
pub struct Affected {
    /// `X` is an effective constraint on these (direct, inherited via `contains`, or layer), nearest first; `hops` = constraint distance.
    pub constrained: Vec<Reached>,
    /// `X` is a decision propagated to these through layers, nearest first; `hops` = layer distance.
    pub decided: Vec<Reached>,
    /// Transitive `implements` sources of `X` (what realises a contract or domain), nearest first.
    pub implementers: Vec<Reached>,
    /// Transitive `depends_on` dependents of `X`, nearest first; `hops` = dependency depth.
    pub dependents: Vec<Reached>,
}

/// What must be revisited after a change to the nodes `ids`: each reached node once per list with its smallest
/// distance, without `ids` themselves. Panics if an index is out of range.
pub fn affected(g: &Graph, ids: &[usize]) -> Affected {
    let merge = |lists: Vec<Vec<(usize, usize)>>| {
        let mut v: Vec<(usize, usize)> = vec![];
        for (j, d) in lists.into_iter().flatten().filter(|x| !ids.contains(&x.0)) {
            match v.iter_mut().find(|x| x.0 == j) {
                Some(x) => x.1 = x.1.min(d),
                None => v.push((j, d)),
            }
        }
        v.sort_by_key(|x| x.1);
        reached(g, v)
    };
    let (constrained, decided) = ids.iter().map(|&i| affected_by(g, i)).unzip();
    let into = |edge: &str| {
        let one = |&i: &usize| reachable(g, i, &[edge.to_owned()], Direction::In, None);
        merge(ids.iter().map(one).collect())
    };
    Affected {
        constrained: merge(constrained),
        decided: merge(decided),
        implementers: into("implements"),
        dependents: into("depends_on"),
    }
}

/// What a set of graph edits reaches (`ursus affected --since`), see [`since`].
#[derive(Clone, Debug, Default, Serialize)]
pub struct Since {
    /// Nodes that are new or whose normative text differs.
    pub changed: Vec<String>,
    /// Nodes that differ, but not in what they say (verification, title, metadata, links).
    pub minor: Vec<String>,
    pub removed: Vec<String>,
    /// Untouched nodes that implement or depend on a changed or removed one, with those nodes.
    pub built_on: Vec<Via>,
    /// Rules that say something else than before, or that bind other nodes than before.
    pub rules: Vec<RuleChange>,
}

/// A node and the changed nodes it is built on.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Via {
    pub id: String,
    pub title: String,
    pub nodes: Vec<String>,
}

/// A rule whose text or reach differs, with nodes that were not edited themselves.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct RuleChange {
    pub id: String,
    pub title: String,
    /// The rule is new, gone or says something else, so `binds` lists all it binds; else only what it did not
    /// bind before.
    pub changed: bool,
    pub binds: Vec<String>,
    /// Nodes it bound before and does not bind any more.
    pub released: Vec<String>,
}

/// Compare the graph `old` with `new` and list the nodes the edits reach that were not edited themselves.
pub fn since(old: &Graph, new: &Graph) -> Since {
    // `$schema` and key order never matter; the rest is compared as text to others and as the whole node
    let says = |n: &Value| {
        let part = |k: &str| n.get(k).cloned().unwrap_or(Value::Null);
        let text = ["type", "statement", "expectation", "description"].map(part);
        (text, ["constraints", "severity", "category"].map(part))
    };
    let whole = |n: &Value| {
        let mut n = n.clone();
        n.as_object_mut().map(|o| o.shift_remove("$schema"));
        n
    };
    let mut out = Since::default();
    let mut edited: BTreeSet<&str> = BTreeSet::new();
    let mut sources: Vec<(&Graph, usize)> = vec![];
    for (i, n) in new.nodes.iter().enumerate() {
        let before = old.index_of(&n.id);
        let same = |f: &dyn Fn(&Value, &Value) -> bool| {
            before.is_some_and(|b| f(&old.nodes[b].data, &n.data))
        };
        if same(&|a, b| whole(a) == whole(b)) {
            continue;
        }
        edited.insert(&n.id);
        if same(&|a, b| says(a) == says(b)) {
            out.minor.push(n.id.clone());
            continue;
        }
        out.changed.push(n.id.clone());
        // what was built on the old version matters too
        sources.extend(before.map(|b| (old, b)));
        sources.push((new, i));
    }
    for (i, n) in old.nodes.iter().enumerate() {
        if new.index_of(&n.id).is_none() {
            edited.insert(&n.id);
            out.removed.push(n.id.clone());
            sources.push((old, i));
        }
    }
    for (g, i) in sources {
        let (a, by) = (affected(g, &[i]), &g.nodes[i].id);
        let reached = a.implementers.into_iter().chain(a.dependents);
        for r in reached.filter(|r| !edited.contains(r.id.as_str())) {
            match out.built_on.iter_mut().find(|v| v.id == r.id) {
                Some(v) if v.nodes.contains(by) => {}
                Some(v) => v.nodes.push(by.clone()),
                None => out.built_on.push(Via {
                    id: r.id,
                    title: r.title,
                    nodes: vec![by.clone()],
                }),
            }
        }
    }
    // rule -> unedited nodes it binds, in node order; any link can change this, not only the rule's own
    let bound = |g: &Graph| {
        let mut m: HashMap<String, Vec<String>> = HashMap::new();
        for (n, by) in g.nodes.iter().zip(binding(g)) {
            if !edited.contains(n.id.as_str()) {
                for r in by.into_iter().filter(|&r| g.nodes[r].id != n.id) {
                    let list = m.entry(g.nodes[r].id.clone()).or_default();
                    list.push(n.id.clone());
                }
            }
        }
        m
    };
    let (was, now) = (bound(old), bound(new));
    let gone = old.nodes.iter().filter(|n| new.index_of(&n.id).is_none());
    for n in new.nodes.iter().chain(gone) {
        let changed = out.changed.contains(&n.id) || out.removed.contains(&n.id);
        let of = |m: &HashMap<String, Vec<String>>| m.get(&n.id).cloned().unwrap_or_default();
        let (before, mut binds) = (of(&was), of(&now));
        let mut released = before.clone();
        released.retain(|x| !binds.contains(x));
        if !changed {
            binds.retain(|x| !before.contains(x));
        }
        if !(binds.is_empty() && released.is_empty()) {
            out.rules.push(RuleChange {
                id: n.id.clone(),
                title: n.label.clone(),
                changed,
                binds,
                released,
            });
        }
    }
    out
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

    fn build(nodes: &[Value]) -> Graph {
        let refs: Vec<Value> = nodes.iter().map(|n| json!({"id": n["id"]})).collect();
        let map: serde_json::Map<String, Value> = nodes
            .iter()
            .map(|n| (n["id"].as_str().unwrap().to_owned(), n.clone()))
            .collect();
        Graph::from_bundle(&json!({"graph": {"nodes": refs}, "nodes": map})).unwrap()
    }

    fn graph() -> Graph {
        build(&[
            json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B"]}}),
            json!({"id": "B", "type": "behavior", "title": "Beh", "expectation": "does the thing", "links": {"depends_on": ["D"], "constrains": ["Z"]}}),
            json!({"id": "D", "type": "domain", "title": "Dom", "statement": "a domain"}),
        ])
    }

    /// Two behaviors of one feature under a shared policy; `B-1` implements a contract that implements a domain.
    fn unit() -> Graph {
        build(&[
            json!({"id": "F", "type": "feature", "title": "Feat", "description": "scope note", "links": {"contains": ["B-1", "B-2", "B-3", "POL-1"]}}),
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "see DOM-FAR", "links": {"implements": ["API-1"], "depends_on": ["B-3"]}}),
            json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two", "links": {"depends_on": ["POL-1"]}}),
            json!({"id": "B-3", "type": "behavior", "title": "Three", "expectation": "three", "constraints": ["rely on me"], "verification": [{"command": "run three", "asserts": ["Third comes last"]}]}),
            json!({"id": "B-4", "type": "behavior", "title": "Four", "expectation": "four", "links": {"depends_on": ["F"]}}),
            json!({"id": "POL-1", "type": "policy", "title": "Pol", "statement": "be nice", "constraints": ["really"], "verification": ["run pol"], "links": {"constrains": ["F"]}}),
            json!({"id": "API-1", "type": "api_contract", "title": "Api", "statement": "api", "links": {"implements": ["DOM-1"]}}),
            json!({"id": "DOM-1", "type": "domain", "title": "Dom", "statement": "dom"}),
            json!({"id": "DOM-FAR", "type": "domain", "title": "Far", "statement": "far"}),
        ])
    }

    fn at(g: &Graph, ids: &[&str]) -> Vec<usize> {
        ids.iter().map(|i| g.index_of(i).unwrap()).collect()
    }
    fn names(v: &[Reached]) -> Vec<&str> {
        v.iter().map(|r| r.id.as_str()).collect()
    }
    fn ids(v: &[Value]) -> Vec<&str> {
        v.iter().map(|n| n["id"].as_str().unwrap()).collect()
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
    fn context_carries_everything_that_binds_a_node() {
        let g = unit();
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(c.nodes[0].rules.len(), 1);
        assert_eq!(
            (c.nodes[0].rules[0].id.as_str(), c.nodes[0].rules[0].origin),
            ("POL-1", "inherited")
        );
        assert_eq!(names(&c.nodes[0].implements), ["API-1", "DOM-1"]);
        assert_eq!(names(&c.nodes[0].depends_on), ["B-3"]);
        assert_eq!(ids(&c.referenced), ["POL-1", "API-1", "DOM-1", "B-3"]);
        // a rule comes with its constraints[] and verification, a dependency without verification
        assert_eq!(c.referenced[0]["constraints"], json!(["really"]));
        assert_eq!(c.referenced[0]["verification"], json!(["run pol"]));
        assert_eq!(c.referenced[3]["constraints"], json!(["rely on me"]));
        assert!(c.referenced[3].get("verification").is_none());
        assert_eq!(c.groups[0].node["description"], "scope note");
        assert_eq!(names(&c.groups[0].others), ["B-2"]);
        assert_eq!(names(&c.mentioned), ["DOM-FAR"]);
    }

    #[test]
    fn context_of_several_nodes_prints_each_node_once() {
        let g = unit();
        let c = context(&g, &at(&g, &["B-1", "B-2", "B-3"]), false);
        assert_eq!(c.nodes.len(), 3);
        assert_eq!(ids(&c.referenced), ["POL-1", "API-1", "DOM-1"]);
        assert!(c.groups[0].others.is_empty());
        // POL-1 binds and is a dependency of B-2: once, as a rule with its verification
        assert!(c.referenced[0].get("verification").is_some());
        // the policy sits in the feature it constrains: it is no rule for itself
        assert!(context(&g, &at(&g, &["POL-1"]), false).nodes[0]
            .rules
            .is_empty());
    }

    #[test]
    fn context_names_a_sibling_the_text_relies_on() {
        let mut nodes: Vec<Value> = unit().nodes.iter().map(|n| n.data.clone()).collect();
        nodes[1]["expectation"] = json!("after B-2, see DOM-FAR");
        let g = build(&nodes);
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(names(&c.mentioned), ["B-2", "DOM-FAR"]);
        assert_eq!(names(&c.groups[0].others), ["B-2"]);
    }

    #[test]
    fn context_with_basis_gives_dependencies_in_full_with_their_contracts() {
        let g = build(&[
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one", "links": {"depends_on": ["B-2"]}}),
            json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two", "verification": [{"command": "run two"}], "links": {"depends_on": ["B-3"], "implements": ["DOM-1"]}}),
            json!({"id": "B-3", "type": "behavior", "title": "Three", "expectation": "three"}),
            json!({"id": "DOM-1", "type": "domain", "title": "Dom", "statement": "dom"}),
        ]);
        let c = context(&g, &at(&g, &["B-1"]), true);
        let got: Vec<_> = c.nodes.iter().map(|n| (&n.node["id"], n.basis)).collect();
        assert_eq!(
            got,
            [
                (&json!("B-1"), false),
                (&json!("B-2"), true),
                (&json!("B-3"), true)
            ]
        );
        assert!(c.nodes[1].node.get("verification").is_some());
        assert_eq!(ids(&c.referenced), ["DOM-1"]);
        let short = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(ids(&short.referenced), ["B-2", "B-3"]);
    }

    #[test]
    fn context_leaves_out_a_replaced_rule_or_marks_it() {
        let nodes = |links: Value| {
            build(&[
                json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B-1", "B-2"]}}),
                json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one"}),
                json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two"}),
                json!({"id": "DEC-1", "type": "decision", "title": "Old", "statement": "old", "links": {"constrains": ["F"]}}),
                json!({"id": "DEC-2", "type": "decision", "title": "New", "statement": "new", "links": links}),
            ])
        };
        let g = nodes(json!({"constrains": ["F"], "supersedes": ["DEC-1"]}));
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(ids(&c.referenced), ["DEC-2"]);
        // the successor binds only B-2: the old rule still reaches B-1, marked, with the successor's text
        let g = nodes(json!({"constrains": ["B-2"], "supersedes": ["DEC-1"]}));
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(ids(&c.referenced), ["DEC-1", "DEC-2"]);
        assert_eq!(c.superseded["DEC-1"], ["DEC-2"]);
    }

    #[test]
    fn select_expands_groups_only_on_request() {
        let g = unit();
        let f = at(&g, &["B-2", "F"]);
        assert_eq!(select(&g, &f, false), f);
        assert_eq!(
            select(&g, &f, true),
            at(&g, &["B-2", "F", "B-1", "B-3", "POL-1"])
        );
        assert_eq!(
            names(&context(&g, &f, false).nodes[1].contains),
            ["B-1", "B-2", "B-3", "POL-1"]
        );
    }

    /// APP holds F1 (with B-1, B-2 and the rule P-1), F2 (with B-2) and B-3; two layers bring P-L to B-1 and B-3.
    fn product() -> Graph {
        let rule = |id: &str, to: Value| json!({"id": id, "type": "policy", "title": id, "statement": format!("{id} says"), "severity": "hard", "constraints": ["own"], "verification": ["run"], "links": {"constrains": to}});
        build(&[
            json!({"id": "APP", "type": "feature", "title": "App", "links": {"contains": ["F1", "F2", "B-3"]}}),
            json!({"id": "F1", "type": "feature", "title": "One", "links": {"contains": ["B-1", "B-2", "P-1"]}}),
            json!({"id": "F2", "type": "feature", "title": "Two", "links": {"contains": ["B-2"]}}),
            json!({"id": "B-1", "type": "behavior", "title": "B1", "expectation": "secret text", "links": {"depends_on": ["L1"]}}),
            json!({"id": "B-2", "type": "behavior", "title": "B2", "expectation": "b"}),
            json!({"id": "B-3", "type": "behavior", "title": "B3", "expectation": "b", "links": {"depends_on": ["L2"]}}),
            json!({"id": "L1", "type": "layer", "title": "L1", "links": {"contains": ["P-L"]}}),
            json!({"id": "L2", "type": "layer", "title": "L2", "links": {"contains": ["P-L"]}}),
            rule("P-1", json!(["APP"])),
            rule("P-2", json!(["F1"])),
            rule("P-L", json!(["L1", "L2"])),
        ])
    }

    #[test]
    fn context_names_the_rules_that_bind_every_node() {
        let g = product();
        let shared = |ids: &[&str], subtree| {
            let b = context(&g, &select(&g, &at(&g, ids), subtree), false);
            b.shared
                .into_iter()
                .map(|s| (s.id, s.origin))
                .collect::<Vec<_>>()
        };
        // P-1 is itself in the subtree and doesn't bind itself; it reaches APP directly, the others through it
        assert_eq!(shared(&["APP"], true), [("P-1".to_string(), None)]);
        assert_eq!(
            shared(&["B-1", "B-2"], false),
            [
                ("P-1".to_string(), Some("inherited")),
                ("P-2".to_string(), Some("inherited"))
            ]
        );
        // P-L reaches both, but through different layers; that stays with each node
        assert_eq!(
            shared(&["B-1", "B-3"], false),
            [("P-1".to_string(), Some("inherited"))]
        );
        assert!(
            shared(&["B-1"], false).is_empty(),
            "one node shares nothing"
        );
        let b = context(&g, &at(&g, &["B-1", "B-2"]), false);
        assert!(b.nodes[1].rules.iter().any(|r| r.id == "P-1"));
    }

    #[test]
    fn outline_follows_the_groups_and_says_what_each_rule_binds() {
        let g = product();
        let o = outline(&g, &at(&g, &["APP"]));
        let nodes: Vec<_> = o.nodes.iter().map(|n| (n.id.as_str(), n.depth)).collect();
        assert_eq!(
            nodes,
            [
                ("APP", 0),
                ("B-3", 1),
                ("F1", 1),
                ("B-1", 2),
                ("B-2", 2),
                ("P-1", 2),
                ("F2", 1)
            ]
        );
        let rule = |id: &str| o.rules.iter().find(|r| r.id == id).unwrap();
        assert_eq!(rule("P-1").binds, ["APP", "B-3", "F1", "B-1", "B-2", "F2"]);
        assert_eq!(rule("P-2").binds, ["F1", "B-1", "B-2", "P-1"]);
        assert_eq!(rule("P-L").binds, ["B-3", "B-1"]);
        assert_eq!(
            (rule("P-2").text.as_str(), &rule("P-2").constraints[..]),
            ("P-2 says", &["own".to_string()][..])
        );
        // a part that a rule from outside binds has that rule too
        let part = outline(&g, &at(&g, &["F2"]));
        assert_eq!(part.nodes.len(), 2);
        assert_eq!(part.rules.len(), 2);
        // P-2 is a rule of F1, and B-2 is in both
        let p2 = part.rules.iter().find(|r| r.id == "P-2").unwrap();
        assert_eq!(p2.binds, ["B-2"]);
    }

    #[test]
    fn context_lists_decisions_that_arrive_through_a_layer_once() {
        let g = build(&[
            json!({"id": "L", "type": "layer", "title": "Lay", "description": "l", "links": {"contains": ["DEC-1", "DEC-2"]}}),
            json!({"id": "DEC-1", "type": "decision", "title": "One", "statement": "one", "category": "stack"}),
            json!({"id": "DEC-2", "type": "decision", "title": "Two", "statement": "two", "category": "pattern", "links": {"constrains": ["L"]}}),
            json!({"id": "B-1", "type": "behavior", "title": "Beh", "expectation": "b", "links": {"depends_on": ["L"]}}),
        ]);
        let c = context(&g, &at(&g, &["B-1"]), false);
        let rules: Vec<_> = c.nodes[0]
            .rules
            .iter()
            .map(|r| (r.id.as_str(), r.origin))
            .collect();
        assert_eq!(rules, [("DEC-2", "layer"), ("DEC-1", "layer-decision")]);
        assert_eq!(ids(&c.referenced), ["DEC-2", "DEC-1", "L"]);
    }

    #[test]
    fn search_reads_structured_checks() {
        let g = unit();
        let hits = |q: &str| -> Vec<&str> {
            let found = g.nodes.iter().filter(|n| search_text(n, q));
            found.map(|n| n.id.as_str()).collect()
        };
        assert_eq!(hits("run three"), ["B-3"]);
        assert_eq!(hits("third comes"), ["B-3"]);
        assert_eq!(hits("really"), ["POL-1"], "own constraints");
    }

    #[test]
    fn mentions_finds_whole_ids_in_text_only() {
        let g = unit();
        let at = |id| mentions(&g, id);
        assert_eq!(
            at("DOM-FAR"),
            [("B-1".to_owned(), "expectation".to_owned())]
        );
        assert!(at("DOM").is_empty(), "part of an id");
        assert!(at("API-1").is_empty(), "a link is not text");
    }

    #[test]
    fn affected_follows_implements() {
        let g = unit();
        let a = affected(&g, &at(&g, &["DOM-1"]));
        assert_eq!(names(&a.implementers), ["API-1", "B-1"]);
        assert_eq!(a.implementers[1].hops, 2);
    }

    #[test]
    fn affected_merges_several_nodes() {
        let g = unit();
        let a = affected(&g, &at(&g, &["DOM-1", "API-1", "B-3"]));
        assert_eq!(names(&a.implementers), ["B-1"]);
        assert_eq!(a.implementers[0].hops, 1, "the nearest of both");
        assert_eq!(names(&a.dependents), ["B-1"]);
    }

    #[test]
    fn since_lists_reached_nodes_that_were_not_edited() {
        let old = unit();
        let mut nodes: Vec<Value> = old.nodes.iter().map(|n| n.data.clone()).collect();
        let set = |nodes: &mut Vec<Value>, id: &str, k: &str, v: Value| {
            nodes.iter_mut().find(|n| n["id"] == id).unwrap()[k] = v;
        };
        let seen = |v: &[Via]| -> Vec<(String, Vec<String>)> {
            v.iter().map(|x| (x.id.clone(), x.nodes.clone())).collect()
        };
        let rules = |r: &Since| -> Vec<(String, bool, Vec<String>, Vec<String>)> {
            let of =
                |x: &RuleChange| (x.id.clone(), x.changed, x.binds.clone(), x.released.clone());
            r.rules.iter().map(of).collect()
        };
        let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
        // verification and title bind nobody else
        set(&mut nodes, "DOM-1", "title", json!("Domain"));
        set(&mut nodes, "B-3", "verification", json!(["other"]));
        let r = since(&old, &build(&nodes));
        assert_eq!(
            (r.minor, r.changed),
            (s(&["B-3", "DOM-1"]), Vec::<String>::new())
        );
        assert!(r.built_on.is_empty() && r.rules.is_empty());
        // B-1 is edited itself, so only API-1 is left to look at; the policy binds all of F
        set(&mut nodes, "DOM-1", "statement", json!("changed"));
        set(&mut nodes, "B-1", "expectation", json!("changed"));
        set(&mut nodes, "POL-1", "constraints", json!(["harder"]));
        let r = since(&old, &build(&nodes));
        assert_eq!(r.changed, ["B-1", "POL-1", "DOM-1"]);
        assert_eq!(
            seen(&r.built_on),
            [
                ("B-2".into(), s(&["POL-1"])),
                ("API-1".into(), s(&["DOM-1"]))
            ]
        );
        assert_eq!(
            rules(&r),
            [("POL-1".into(), true, s(&["F", "B-2"]), s(&[]))]
        );
        // a removed node reaches what built on it before
        nodes.retain(|n| n["id"] != "POL-1");
        let r = since(&old, &build(&nodes));
        assert_eq!(r.removed, ["POL-1"]);
        assert_eq!(
            rules(&r),
            [("POL-1".into(), true, s(&[]), s(&["F", "B-2"]))]
        );
    }

    #[test]
    fn since_lists_only_the_nodes_whose_rules_differ_when_no_text_changed() {
        let old = unit();
        let edited = |id: &str, links: Value| {
            let mut nodes: Vec<Value> = old.nodes.iter().map(|n| n.data.clone()).collect();
            nodes.iter_mut().find(|n| n["id"] == id).unwrap()["links"] = links;
            since(&old, &build(&nodes))
        };
        let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
        let rule = |r: &Since| {
            assert_eq!((r.rules.len(), r.rules[0].id.as_str()), (1, "POL-1"));
            assert!(!r.rules[0].changed && r.changed.is_empty() && r.built_on.is_empty());
            (r.rules[0].binds.clone(), r.rules[0].released.clone())
        };
        // a further target: the nodes it bound already are not listed again
        let r = edited("POL-1", json!({"constrains": ["F", "B-4"]}));
        assert_eq!(r.minor, ["POL-1"]);
        assert_eq!(rule(&r), (s(&["B-4"]), s(&[])));
        // a rule taken off most nodes
        let r = edited("POL-1", json!({"constrains": ["B-3"]}));
        assert_eq!(rule(&r), (s(&[]), s(&["F", "B-1", "B-2"])));
        // a node that joins a group gets the rules of the group, though neither the rule nor the node was edited
        let r = edited(
            "F",
            json!({"contains": ["B-1", "B-2", "B-3", "B-4", "POL-1"]}),
        );
        assert_eq!(rule(&r), (s(&["B-4"]), s(&[])));
    }

    #[test]
    fn constraints_of_reports_origin_source_and_path() {
        let nodes = [
            json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B"]}}),
            json!({"id": "P", "type": "policy", "title": "Pol", "statement": "be nice", "constraints": ["really"], "links": {"constrains": ["F"]}}),
            json!({"id": "B", "type": "behavior", "title": "Beh", "constraints": ["own rule"]}),
        ];
        let g = build(&nodes);
        let v = constraints_of(&g, g.index_of("B").unwrap());
        assert_eq!(v.len(), 2);
        assert_eq!(
            (v[0].origin, v[0].text.as_deref()),
            ("own", Some("own rule"))
        );
        assert_eq!((v[1].origin, v[1].source.as_str()), ("inherited", "P"));
        assert_eq!(v[1].path, ["P", "F", "B"]);
        assert!(v[1].inherited && v[1].layer.is_none());
        assert_eq!(v[1].constraints, ["really"]);
    }

    #[test]
    fn stats_counts_by_type() {
        let s = stats(&graph());
        assert_eq!((s.nodes, s.edges, s.dangling), (3, 2, 1));
        assert_eq!(s.node_types["behavior"], 1);
        assert_eq!(s.edge_types["contains"], 1);
    }
}
