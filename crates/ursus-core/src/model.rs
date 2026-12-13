//! The loaded graph: nodes, typed edges (from each node's `links`), dangling link targets.
use serde_json::Value;
use std::collections::{BTreeSet, HashMap, HashSet};

/// A node: `data` keeps the original JSON untouched.
#[derive(Clone, Debug, PartialEq)]
pub struct Node {
    pub id: String,
    /// `title`, falling back to the id.
    pub label: String,
    pub ty: String,
    pub data: Value,
}

/// A typed, directed edge between node indices.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Edge {
    pub from: usize,
    pub to: usize,
    pub ty: String,
}

#[derive(Clone, Debug, Default)]
pub struct Graph {
    pub nodes: Vec<Node>,
    pub edges: Vec<Edge>,
    /// Links whose target id is not a node: `(source id, edge type, target id)`.
    pub dangling: Vec<(String, String, String)>,
    index: HashMap<String, usize>,
    /// Constraint semantics (the specgraph defaults).
    pub rules: crate::constraints::ConstraintRules,
}

fn str_of<'a>(v: &'a Value, field: &str) -> Option<&'a str> {
    v.get(field).and_then(Value::as_str)
}

impl Graph {
    /// Load a flattened bundle `{ "graph": {nodes:[{id}]}, "nodes": { ID: node } }`
    /// (see [`crate::specdir::bundle_from_dir`]). Edges come from each node's `links`.
    pub fn from_bundle(input: &Value) -> Result<Graph, String> {
        let (Some(g), Some(Value::Object(map))) = (input.get("graph"), input.get("nodes")) else {
            return Err("unrecognised graph input: expected {graph, nodes}".into());
        };
        let list = g
            .get("nodes")
            .and_then(Value::as_array)
            .ok_or("graph.nodes missing")?;
        let mut nodes: Vec<Node> = Vec::new();
        let mut index: HashMap<String, usize> = HashMap::new();
        for entry in list {
            let id = str_of(entry, "id").ok_or("graph.nodes entry without id")?;
            let raw = map
                .get(id)
                .ok_or_else(|| format!("node {id} missing from bundle"))?;
            if let Some(own) = str_of(raw, "id").filter(|o| *o != id) {
                return Err(format!("graph ref id {id} does not match node id {own}"));
            }
            if index.insert(id.to_owned(), nodes.len()).is_some() {
                return Err(format!("duplicate node id {id}"));
            }
            nodes.push(Node {
                id: id.to_owned(),
                label: str_of(raw, "title").unwrap_or(id).to_owned(),
                ty: str_of(raw, "type").unwrap_or("node").to_owned(),
                data: raw.clone(),
            });
        }
        let (mut edges, mut dangling, mut seen) = (Vec::new(), Vec::new(), HashSet::new());
        for (i, n) in nodes.iter().enumerate() {
            let Some(Value::Object(links)) = n.data.get("links") else {
                continue;
            };
            for (ty, targets) in links {
                for t in targets
                    .as_array()
                    .into_iter()
                    .flatten()
                    .filter_map(Value::as_str)
                {
                    match index.get(t) {
                        // repeated targets count once
                        Some(&j) if seen.insert((i, j, ty.clone())) => edges.push(Edge {
                            from: i,
                            to: j,
                            ty: ty.clone(),
                        }),
                        Some(_) => {}
                        None => dangling.push((n.id.clone(), ty.clone(), t.to_owned())),
                    }
                }
            }
        }
        Ok(Graph {
            nodes,
            edges,
            dangling,
            index,
            rules: Default::default(),
        })
    }

    /// Load a specgraph directory (`graph.json` here or in `specgraph/`).
    pub fn from_dir(dir: &std::path::Path) -> Result<Graph, String> {
        Self::from_spec(&crate::SpecDir::open(dir)?)
    }

    /// Load from an opened [`crate::SpecDir`].
    pub fn from_spec(spec: &crate::SpecDir) -> Result<Graph, String> {
        Self::from_bundle(&spec.bundle()?)
    }

    /// Induced subgraph: keep only the nodes with `keep[i]`, drop edges (and dangling links) touching others.
    /// Node order is preserved, so the result is deterministic; `keep` shorter than the node list keeps
    /// nothing beyond its length. Rules are carried over.
    pub fn induced(&self, keep: &[bool]) -> Graph {
        let kept = |i: usize| keep.get(i).copied().unwrap_or(false);
        let mut remap = vec![usize::MAX; self.nodes.len()];
        let mut nodes = Vec::new();
        for (i, n) in self.nodes.iter().enumerate().filter(|(i, _)| kept(*i)) {
            remap[i] = nodes.len();
            nodes.push(n.clone());
        }
        let edges = self
            .edges
            .iter()
            .filter(|e| kept(e.from) && kept(e.to))
            .map(|e| Edge {
                from: remap[e.from],
                to: remap[e.to],
                ty: e.ty.clone(),
            })
            .collect();
        let mut g = Graph::new(nodes, edges);
        g.dangling = self
            .dangling
            .iter()
            .filter(|(src, _, _)| g.index.contains_key(src))
            .cloned()
            .collect();
        g.rules = self.rules.clone();
        g
    }

    /// Build from explicit nodes and edges (generic loaders); no dangling links, default rules.
    pub fn new(nodes: Vec<Node>, edges: Vec<Edge>) -> Self {
        let index = nodes
            .iter()
            .enumerate()
            .map(|(i, n)| (n.id.clone(), i))
            .collect();
        Graph {
            nodes,
            edges,
            dangling: Vec::new(),
            index,
            rules: Default::default(),
        }
    }

    /// Undirected adjacency lists (deduplicated, self-loops dropped).
    pub fn adjacency(&self) -> Vec<Vec<usize>> {
        let mut adj = vec![BTreeSet::new(); self.nodes.len()];
        for e in self.edges.iter().filter(|e| e.from != e.to) {
            adj[e.from].insert(e.to);
            adj[e.to].insert(e.from);
        }
        adj.into_iter().map(|s| s.into_iter().collect()).collect()
    }

    pub fn index_of(&self, id: &str) -> Option<usize> {
        self.index.get(id).copied()
    }
    pub fn node_types(&self) -> BTreeSet<String> {
        self.nodes.iter().map(|n| n.ty.clone()).collect()
    }
    pub fn edge_types(&self) -> BTreeSet<String> {
        self.edges.iter().map(|e| e.ty.clone()).collect()
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn graph() -> Graph {
        let nodes = ["A", "B", "C", "D"];
        let refs: Vec<Value> = nodes.iter().map(|n| json!({"id": n})).collect();
        let map: serde_json::Map<String, Value> = [
            ("A", json!({"id": "A", "type": "feature", "links": {"contains": ["B", "C"], "depends_on": ["X"]}})),
            ("B", json!({"id": "B", "type": "behavior", "links": {"depends_on": ["C", "D"]}})),
            ("C", json!({"id": "C", "type": "behavior"})),
            ("D", json!({"id": "D", "type": "behavior", "links": {"depends_on": ["Y"]}})),
        ]
        .into_iter()
        .map(|(k, v)| (k.to_owned(), v))
        .collect();
        Graph::from_bundle(&json!({"graph": {"nodes": refs}, "nodes": map})).unwrap()
    }

    #[test]
    fn induced_keeps_selected_nodes_and_their_edges() {
        let g = graph();
        let s = g.induced(&[true, true, true, false]);
        let ids: Vec<_> = s.nodes.iter().map(|n| n.id.as_str()).collect();
        assert_eq!(ids, ["A", "B", "C"]);
        let edges: Vec<_> = s
            .edges
            .iter()
            .map(|e| {
                (
                    s.nodes[e.from].id.as_str(),
                    s.nodes[e.to].id.as_str(),
                    e.ty.as_str(),
                )
            })
            .collect();
        assert_eq!(
            edges,
            [
                ("A", "B", "contains"),
                ("A", "C", "contains"),
                ("B", "C", "depends_on")
            ]
        );
        assert_eq!(s.dangling, [("A".into(), "depends_on".into(), "X".into())]);
        assert_eq!(s.index_of("C"), Some(2));
        assert_eq!(s.index_of("D"), None);
    }

    #[test]
    fn induced_all_is_identity_and_none_is_empty_and_deterministic() {
        let g = graph();
        let all = g.induced(&[true; 4]);
        assert_eq!(all.nodes, g.nodes);
        assert_eq!(all.edges, g.edges);
        assert_eq!(all.dangling, g.dangling);
        assert!(g.induced(&[false; 4]).nodes.is_empty());
        let pick = [false, true, false, true];
        assert_eq!(g.induced(&pick).edges, g.induced(&pick).edges);
        assert_eq!(g.induced(&pick).edges.len(), 1);
        assert_eq!(g.induced(&pick).dangling.len(), 1);
        assert_eq!(g.induced(&[true]).nodes.len(), 1);
    }
}
