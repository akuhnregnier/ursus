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
        Self::from_bundle(&crate::specdir::bundle_from_dir(dir)?)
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
