//! Minimalism / vetting heuristics on top of the integrity check. Advisory: nothing here makes a graph invalid.
//!
//! Orphans are an error in [`crate::check`], not a lint finding. [`components`] adds an informational report
//! of the weakly connected components. Codes: `redundant_edge` (a `depends_on` already implied by a longer
//! `depends_on` path), `near_duplicate` (same type, near-identical title or normative text), `stale_pin`
//! (`pin_missing` / `pin_mismatch` from [`crate::check`]), `outside_root` (see [`outside_root`]), `binds_nothing`
//! (see [`binds_nothing`]).
use crate::model::Graph;
use crate::query::{reachable, Direction};
use crate::specdir::SpecDir;
use serde_json::Value;
use std::collections::BTreeSet;
use std::path::Path;

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Finding {
    pub code: &'static str,
    pub node: String,
    pub message: String,
}

/// Jaccard similarity at or above which two same-type nodes are reported as near-duplicates.
pub const DUPLICATE_THRESHOLD: f64 = 0.8;

fn tokens(s: &str) -> BTreeSet<String> {
    s.to_lowercase()
        .split(|c: char| !c.is_alphanumeric())
        .filter(|w| w.len() > 1)
        .map(str::to_owned)
        .collect()
}

fn jaccard(a: &BTreeSet<String>, b: &BTreeSet<String>) -> f64 {
    let inter = a.intersection(b).count();
    let union = a.len() + b.len() - inter;
    if union == 0 {
        0.0
    } else {
        inter as f64 / union as f64
    }
}

/// The normative text of a node: title plus expectation / statement / description.
fn text_of(data: &Value) -> String {
    ["title", "expectation", "statement", "description"]
        .iter()
        .filter_map(|k| data.get(k).and_then(Value::as_str))
        .collect::<Vec<_>>()
        .join(" ")
}

/// Weakly connected components (edge direction ignored; dangling links do not connect anything).
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Components {
    pub count: usize,
    /// Node count of the largest component.
    pub largest: usize,
    /// Every component but the largest (first in node order on ties), as node ids in node order,
    /// biggest first.
    pub islands: Vec<Vec<String>>,
}

pub fn components(g: &Graph) -> Components {
    let mut parent: Vec<usize> = (0..g.nodes.len()).collect();
    fn find(p: &mut [usize], mut x: usize) -> usize {
        while p[x] != x {
            p[x] = p[p[x]];
            x = p[x];
        }
        x
    }
    for e in &g.edges {
        let (a, b) = (find(&mut parent, e.from), find(&mut parent, e.to));
        parent[a] = b;
    }
    let mut groups: Vec<Vec<String>> = Vec::new();
    let mut slot = std::collections::HashMap::new();
    for (i, node) in g.nodes.iter().enumerate() {
        let root = find(&mut parent, i);
        let k = *slot.entry(root).or_insert_with(|| {
            groups.push(Vec::new());
            groups.len() - 1
        });
        groups[k].push(node.id.clone());
    }
    // Stable sort: equal sizes keep the order of their first node.
    groups.sort_by_key(|c| std::cmp::Reverse(c.len()));
    Components {
        count: groups.len(),
        largest: groups.first().map_or(0, Vec::len),
        islands: groups.into_iter().skip(1).collect(),
    }
}

pub fn lint_graph(g: &Graph) -> Vec<Finding> {
    let mut out = Vec::new();
    let dep = vec!["depends_on".to_string()];
    for e in g.edges.iter().filter(|e| e.ty == "depends_on") {
        // A longer route from -> .. -> to exists if some other direct dependency of `from` reaches `to`.
        let via = reachable(g, e.from, &dep, Direction::Out, Some(1))
            .into_iter()
            .map(|(m, _)| m)
            .filter(|&m| m != e.to)
            .find(|&m| {
                reachable(g, m, &dep, Direction::Out, None)
                    .iter()
                    .any(|r| r.0 == e.to)
            });
        if let Some(m) = via {
            out.push(Finding {
                code: "redundant_edge",
                node: g.nodes[e.from].id.clone(),
                message: format!(
                    "{} depends_on {} is implied via {}",
                    g.nodes[e.from].id, g.nodes[e.to].id, g.nodes[m].id
                ),
            });
        }
    }
    let toks: Vec<BTreeSet<String>> = g.nodes.iter().map(|n| tokens(&text_of(&n.data))).collect();
    for i in 0..g.nodes.len() {
        for j in i + 1..g.nodes.len() {
            if g.nodes[i].ty == g.nodes[j].ty && jaccard(&toks[i], &toks[j]) >= DUPLICATE_THRESHOLD
            {
                out.push(Finding {
                    code: "near_duplicate",
                    node: g.nodes[i].id.clone(),
                    message: format!(
                        "{} and {} read almost the same",
                        g.nodes[i].id, g.nodes[j].id
                    ),
                });
            }
        }
    }
    for i in (0..g.nodes.len()).filter(|&i| binds_nothing(g, i)) {
        let id = &g.nodes[i].id;
        out.push(Finding {
            code: "binds_nothing",
            node: id.clone(),
            message: format!(
                "it has no `constrains` link, and being in a group binds nothing (`ursus link {id} constrains ID`)"
            ),
        });
    }
    out
}

/// Whether node `i` is a policy without a `constrains` link to an existing node. Decisions are left out: many only
/// record a choice that others `depends_on`. So is a policy that another one supersedes.
pub fn binds_nothing(g: &Graph, i: usize) -> bool {
    let linked = |e: &crate::model::Edge| {
        (e.from == i && e.ty == "constrains") || (e.to == i && e.ty == "supersedes")
    };
    g.nodes[i].ty == "policy" && !g.edges.iter().any(linked)
}

/// Features and behaviors that the feature `root` does not contain, so that rules on it miss them. A node inside
/// a reported feature is not reported again. Nothing when `root` is no feature.
pub fn outside_root(g: &Graph, root: &str) -> Vec<Finding> {
    let Some(r) = g.index_of(root).filter(|&r| g.nodes[r].ty == "feature") else {
        return vec![];
    };
    let contains = ["contains".to_string()];
    let mut skip: BTreeSet<usize> = BTreeSet::from([r]);
    skip.extend(
        reachable(g, r, &contains, Direction::Out, None)
            .iter()
            .map(|x| x.0),
    );
    let features = (0..g.nodes.len()).filter(|&i| g.nodes[i].ty == "feature");
    let outside: Vec<usize> = features.filter(|i| !skip.contains(i)).collect();
    for f in outside {
        skip.extend(
            reachable(g, f, &contains, Direction::Out, None)
                .iter()
                .map(|x| x.0),
        );
    }
    let left = g
        .nodes
        .iter()
        .enumerate()
        .filter(|(i, n)| !skip.contains(i) && ["feature", "behavior"].contains(&n.ty.as_str()));
    left.map(|(_, n)| Finding {
        code: "outside_root",
        node: n.id.clone(),
        message: format!("{root} does not contain it, so rules on {root} do not bind it"),
    })
    .collect()
}

/// Heuristics plus stale/missing pins, for the graph in `dir`.
pub fn lint_dir(dir: &Path) -> Result<Vec<Finding>, String> {
    lint_spec(&SpecDir::open(dir)?).map(|(f, _)| f)
}

/// Findings and components of an opened graph, loading it once.
pub fn lint_spec(spec: &SpecDir) -> Result<(Vec<Finding>, Components), String> {
    let g = Graph::from_spec(spec)?;
    let mut out = lint_graph(&g);
    if let Some(root) = spec.root_node() {
        out.extend(outside_root(&g, root));
    }
    let r = crate::check::check_spec(spec, false);
    out.extend(
        r.errors
            .into_iter()
            .chain(r.warnings)
            .filter(|i| i.code.starts_with("pin_"))
            .map(|i| Finding {
                code: "stale_pin",
                node: i.node,
                message: i.message,
            }),
    );
    let c = components(&g);
    Ok((out, c))
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn graph(nodes: Vec<Value>) -> Graph {
        let refs: Vec<Value> = nodes.iter().map(|n| json!({"id": n["id"]})).collect();
        let map: serde_json::Map<String, Value> = nodes
            .into_iter()
            .map(|n| (n["id"].as_str().unwrap().to_owned(), n))
            .collect();
        Graph::from_bundle(&json!({"graph": {"nodes": refs}, "nodes": map})).unwrap()
    }
    fn node(id: &str, title: &str, deps: &[&str]) -> Value {
        json!({"id": id, "type": "feature", "title": title, "links": {"depends_on": deps}})
    }
    fn codes(g: &Graph) -> Vec<(&'static str, String)> {
        lint_graph(g)
            .into_iter()
            .map(|f| (f.code, f.node))
            .collect()
    }

    #[test]
    fn finds_redundant_edges_and_duplicates() {
        let g = graph(vec![
            node("A", "Alpha thing", &["B", "C"]),
            node("B", "Bravo item", &["C"]),
            node("C", "Charlie unit", &[]),
            node("D", "Delta lone", &[]),
            node("E", "Charlie unit", &[]),
        ]);
        let c = codes(&g);
        assert!(c.contains(&("redundant_edge", "A".into())), "{c:?}");
        assert!(c.contains(&("near_duplicate", "C".into())), "{c:?}");
        assert!(c.iter().all(|x| x.0 != "orphan"), "{c:?}");
    }

    #[test]
    fn clean_graph_has_no_findings() {
        let g = graph(vec![
            node("A", "Alpha thing", &["B"]),
            node("B", "Bravo item", &[]),
        ]);
        assert!(lint_graph(&g).is_empty());
    }

    #[test]
    fn a_policy_that_constrains_nothing_is_reported_even_inside_a_group() {
        let n = |id: &str, ty: &str, links: Value| json!({"id": id, "type": ty, "title": id, "links": links});
        let g = graph(vec![
            n("APP", "feature", json!({"contains": ["P-FILED", "D"]})),
            n("P-FILED", "policy", json!({"depends_on": ["APP"]})),
            n(
                "P-LINKED",
                "policy",
                json!({"constrains": ["APP"], "supersedes": ["P-OLD"]}),
            ),
            n("P-OLD", "policy", json!({})),
            n("P-DANGLING", "policy", json!({"constrains": ["GONE"]})),
            n("D", "decision", json!({})),
        ]);
        let found: Vec<String> = codes(&g)
            .into_iter()
            .filter(|c| c.0 == "binds_nothing")
            .map(|c| c.1)
            .collect();
        assert_eq!(found, ["P-FILED", "P-DANGLING"]);
    }

    #[test]
    fn outside_root_names_the_topmost_nodes_that_rules_on_the_root_miss() {
        let n = |id: &str, ty: &str, has: &[&str]| json!({"id": id, "type": ty, "title": id, "links": {"contains": has}});
        let g = graph(vec![
            n("APP", "feature", &["F1", "L"]),
            n("F1", "feature", &["B1"]),
            n("B1", "behavior", &[]),
            n("F2", "feature", &["B2", "F3"]),
            n("B2", "behavior", &[]),
            n("F3", "feature", &[]),
            n("B3", "behavior", &[]),
            n("P", "policy", &[]),
            n("L", "layer", &[]),
        ]);
        let ids = |root: &str| -> Vec<String> {
            outside_root(&g, root).into_iter().map(|f| f.node).collect()
        };
        assert_eq!(ids("APP"), ["F2", "B3"]);
        assert!(ids("L").is_empty() && ids("NOPE").is_empty());
    }

    #[test]
    fn components_report_largest_and_islands() {
        let g = graph(vec![
            node("A", "Alpha thing", &["B"]),
            node("B", "Bravo item", &[]),
            node("C", "Charlie unit", &["D"]),
            node("D", "Delta lone", &["E"]),
            node("E", "Echo end", &[]),
            node("F", "Foxtrot far", &[]),
        ]);
        let c = components(&g);
        assert_eq!(c.count, 3);
        assert_eq!(c.largest, 3);
        assert_eq!(c.islands, vec![vec!["A", "B"], vec!["F"]]);
        let one = components(&graph(vec![node("A", "Alpha thing", &[])]));
        assert_eq!((one.count, one.largest, one.islands.len()), (1, 1, 0));
        assert_eq!(components(&graph(vec![])).count, 0);
    }
}
