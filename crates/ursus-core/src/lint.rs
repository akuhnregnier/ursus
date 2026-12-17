//! Minimalism / vetting heuristics on top of the integrity check. Advisory: nothing here makes a graph invalid.
//!
//! Orphans are an error in [`crate::check`], not a lint finding. [`components`] adds an informational report
//! of the weakly connected components. Codes: `redundant_edge` (a `depends_on` already implied by a longer
//! `depends_on` path), `near_duplicate` (same type, near-identical title or normative text), `stale_pin`
//! (`pin_missing` / `pin_mismatch` from [`crate::check`]).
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
    out
}

/// Heuristics plus stale/missing pins, for the graph in `dir`.
pub fn lint_dir(dir: &Path) -> Result<Vec<Finding>, String> {
    lint_spec(&SpecDir::open(dir)?).map(|(f, _)| f)
}

/// Findings and components of an opened graph, loading it once.
pub fn lint_spec(spec: &SpecDir) -> Result<(Vec<Finding>, Components), String> {
    let g = Graph::from_spec(spec)?;
    let mut out = lint_graph(&g);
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
