//! Read a specgraph directory (`graph.json` index + node files) into the flattened bundle the loader takes.
//! Strict loader checks: ids unique and non-empty, `path`
//! required, paths must stay inside the graph dir, node file id must equal the index id.
use serde_json::{json, Map, Value};
use std::path::{Component, Path, PathBuf};

/// `dir` is either the directory holding `graph.json` or a repo root holding `specgraph/graph.json`.
pub fn find_graph_dir(dir: &Path) -> Result<PathBuf, String> {
    for cand in [dir.to_path_buf(), dir.join("specgraph")] {
        if cand.join("graph.json").is_file() {
            return Ok(cand);
        }
    }
    Err(format!(
        "{} is not a specgraph: expected graph.json here or in specgraph/",
        dir.display()
    ))
}

fn read_json(p: &Path) -> Result<Value, String> {
    let t = std::fs::read_to_string(p).map_err(|e| format!("{}: {e}", p.display()))?;
    serde_json::from_str(&t).map_err(|e| format!("{}: {e}", p.display()))
}

/// `rel` (an index `path`) as a path that stays inside the graph dir: relative, no `..` component.
pub fn safe_rel(rel: &str) -> Option<&Path> {
    let p = Path::new(rel);
    let ok = !rel.is_empty()
        && !p.is_absolute()
        && p.components()
            .all(|c| matches!(c, Component::Normal(_) | Component::CurDir));
    ok.then_some(p)
}

/// An opened specgraph directory: resolved root plus the parsed `graph.json`, read once. The one seam the
/// loader, the checkers and the editor take; node files are read on demand through [`SpecDir::read`]
/// (which refuses paths escaping the root).
#[derive(Clone, Debug)]
pub struct SpecDir {
    pub(crate) root: PathBuf,
    pub(crate) index: Value,
}

impl SpecDir {
    /// `path` is a directory holding `graph.json` (or `specgraph/graph.json`), or `graph.json` itself.
    pub fn open(path: &Path) -> Result<SpecDir, String> {
        let root = if path.is_dir() {
            find_graph_dir(path)?
        } else {
            path.parent().unwrap_or(Path::new(".")).to_path_buf()
        };
        let index = if path.is_dir() {
            read_json(&root.join("graph.json"))?
        } else {
            read_json(path)?
        };
        Ok(SpecDir { root, index })
    }
    pub fn root(&self) -> &Path {
        &self.root
    }
    /// The parsed `graph.json`.
    pub fn index(&self) -> &Value {
        &self.index
    }
    /// Node file bytes by index path; `None` when missing or when the path escapes the root.
    pub fn read(&self, rel: &str) -> Option<Vec<u8>> {
        std::fs::read(self.root.join(safe_rel(rel)?)).ok()
    }

    /// Flatten into `{graph: <graph.json>, nodes: {ID: node}}` (strict loader checks).
    pub fn bundle(&self) -> Result<Value, String> {
        let refs = self
            .index
            .get("nodes")
            .and_then(Value::as_array)
            .ok_or("Invalid graph index: nodes must be an array")?;
        let mut nodes = Map::new();
        for r in refs {
            let id = r
                .get("id")
                .and_then(Value::as_str)
                .filter(|s| !s.is_empty())
                .ok_or_else(|| format!("Invalid node id in graph index: {r}"))?;
            if nodes.contains_key(id) {
                return Err(format!("Duplicate node id in graph index: {id}"));
            }
            let rel = r
                .get("path")
                .and_then(Value::as_str)
                .filter(|s| !s.is_empty())
                .ok_or_else(|| format!("Invalid path for node {id}"))?;
            let rel_path =
                safe_rel(rel).ok_or_else(|| format!("Path escapes graph directory: {rel}"))?;
            let node = read_json(&self.root.join(rel_path))?;
            if node.get("id").and_then(Value::as_str) != Some(id) {
                return Err(format!(
                    "Node file id mismatch: ref {id} != node {} ({rel})",
                    node["id"]
                ));
            }
            nodes.insert(id.to_owned(), node);
        }
        Ok(json!({"graph": self.index, "nodes": nodes}))
    }
}

/// Flatten into `{graph: <graph.json>, nodes: {ID: node}}`.
pub fn bundle_from_dir(dir: &Path) -> Result<Value, String> {
    SpecDir::open(dir)?.bundle()
}
