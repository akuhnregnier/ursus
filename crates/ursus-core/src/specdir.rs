//! Read a specgraph directory (`graph.json` index + node files) into the flattened bundle the loader takes.
//! Strict loader checks: ids unique and non-empty, `path`
//! required, paths must stay inside the graph dir, node file id must equal the index id.
use crate::schema::Kind;
use serde_json::{json, Map, Value};
use std::collections::HashMap;
use std::path::{Component, Path, PathBuf};
use std::sync::{Arc, Mutex};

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

/// The graph that work in `start` belongs to: the first graph dir found in `start` or one of its parents, up to
/// and including the root of the git repository around it (without one, up to the filesystem root).
pub fn discover(start: &Path) -> Result<PathBuf, String> {
    let start = start
        .canonicalize()
        .map_err(|e| format!("{}: {e}", start.display()))?;
    for dir in start.ancestors() {
        if let Ok(found) = find_graph_dir(dir) {
            return Ok(found);
        }
        if dir.join(".git").exists() {
            break;
        }
    }
    Err(format!(
        "no specgraph (graph.json or specgraph/graph.json) in {} or its parents up to the repository root; `ursus init` starts one",
        start.display()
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

type ReadCache = Arc<Mutex<HashMap<String, Option<Arc<Vec<u8>>>>>>;

/// An opened specgraph directory: resolved root plus the parsed `graph.json`, read once. The one seam the
/// loader, the checkers and the editor ([`crate::edit::Dir`] wraps it) take. Node files are read on demand
/// through [`SpecDir::read`], which refuses paths escaping the root (lexically and through symlinks) and
/// caches each file, so several passes over one `SpecDir` read every node once. Clones share the cache;
/// `open` again to see changed files.
#[derive(Clone, Debug)]
pub struct SpecDir {
    pub(crate) root: PathBuf,
    pub(crate) index: Value,
    cache: ReadCache,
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
        Ok(SpecDir {
            root,
            index,
            cache: ReadCache::default(),
        })
    }
    /// A graph without nodes at `root`, in memory only.
    pub(crate) fn empty(root: PathBuf) -> SpecDir {
        SpecDir {
            root,
            index: json!({"$schema": Kind::Graph.id(), "specgraphVersion": "1.0.0", "nodes": []}),
            cache: ReadCache::default(),
        }
    }
    /// The id that the index names as the graph's `root` node.
    pub fn root_node(&self) -> Option<&str> {
        self.index.get("root").and_then(Value::as_str)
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
        let mut cache = self.cache.lock().unwrap_or_else(|e| e.into_inner());
        let hit = cache.entry(rel.to_owned()).or_insert_with(|| {
            let p = self.resolve(rel).ok()?;
            std::fs::read(p).ok().map(Arc::new)
        });
        hit.as_deref().cloned()
    }

    /// Path of `rel` under the root, checked on real paths: it must stay inside the canonical root even when
    /// a file or directory on the way is a symlink. A not yet existing file is checked through its parent.
    pub fn resolve(&self, rel: &str) -> Result<PathBuf, String> {
        let escapes = || format!("Path escapes graph directory: {rel}");
        let p = self.root.join(safe_rel(rel).ok_or_else(escapes)?);
        let root = self.root.canonicalize().map_err(|e| e.to_string())?;
        // a dangling symlink must not pass as "not yet existing"
        if p.canonicalize().is_err() && p.symlink_metadata().is_ok() {
            return Err(escapes());
        }
        // canonical form of the nearest existing ancestor plus the not yet existing rest
        let mut rest = PathBuf::new();
        let mut cur = p.as_path();
        let real = loop {
            if let Ok(r) = cur.canonicalize() {
                break r.join(rest);
            }
            let (Some(name), Some(parent)) = (cur.file_name(), cur.parent()) else {
                return Err(escapes());
            };
            rest = Path::new(name).join(rest);
            cur = parent;
        };
        if real.starts_with(&root) {
            Ok(p)
        } else {
            Err(escapes())
        }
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
            self.resolve(rel)?;
            let bytes = self
                .read(rel)
                .ok_or_else(|| format!("{}: unreadable", self.root.join(rel).display()))?;
            let node: Value = serde_json::from_slice(&bytes).map_err(|e| format!("{rel}: {e}"))?;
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

#[cfg(all(test, unix))]
mod tests {
    use super::*;

    #[test]
    fn symlinks_cannot_escape_the_graph_dir() {
        let tmp = std::env::temp_dir().join(format!("ursus-symlink-{}", std::process::id()));
        let (graph, outside) = (tmp.join("g"), tmp.join("outside"));
        std::fs::create_dir_all(graph.join("nodes")).unwrap();
        std::fs::create_dir_all(&outside).unwrap();
        std::fs::write(outside.join("n.json"), r#"{"id":"A"}"#).unwrap();
        std::fs::write(graph.join("nodes/ok.json"), r#"{"id":"B"}"#).unwrap();
        std::os::unix::fs::symlink(outside.join("n.json"), graph.join("nodes/a.json")).unwrap();
        std::os::unix::fs::symlink(&outside, graph.join("linked")).unwrap();
        std::fs::write(
            graph.join("graph.json"),
            r#"{"nodes":[{"id":"A","path":"nodes/a.json"},{"id":"B","path":"nodes/ok.json"}]}"#,
        )
        .unwrap();
        let spec = SpecDir::open(&graph).unwrap();
        assert!(spec.read("nodes/ok.json").is_some());
        assert!(spec.read("nodes/a.json").is_none());
        assert!(spec.read("linked/n.json").is_none());
        assert!(spec.resolve("linked/new.json").is_err());
        assert!(spec.bundle().unwrap_err().contains("escapes"));
        std::fs::remove_dir_all(&tmp).unwrap();
    }
}
