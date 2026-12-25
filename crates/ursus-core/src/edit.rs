//! Consistent writes to a specgraph directory: node file and `graph.json` entry (`expectedType`, and `sha256`
//! when the index uses it) always change together. Files are written as 2-space JSON with a trailing newline.
use crate::check::sha256_hex;
use crate::schema::{self, Kind};
use crate::specdir::{find_graph_dir, safe_rel, SpecDir};
use crate::vocab;
use serde_json::{json, Map, Value};
use std::path::{Path, PathBuf};

/// One pin that [`Dir::pin`] added (`old` None) or changed.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct PinChange {
    pub node: String,
    pub source: String,
    pub old: Option<String>,
    pub new: String,
}

/// What [`Dir::remove`] took away and left behind.
#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct Removed {
    /// The deleted file, relative to `graph.json`.
    pub path: String,
    /// Links into the node that went with it, as `(source, edge)`.
    pub unlinked: Vec<(String, String)>,
    /// Former `contains` members that no group contains any more.
    pub ungrouped: Vec<String>,
}

/// An opened specgraph directory for editing: a [`SpecDir`] whose index is mutated in memory.
#[derive(Clone)]
pub struct Dir {
    spec: SpecDir,
}

/// Canonical file text.
pub fn pretty(v: &Value) -> String {
    let mut s = serde_json::to_string_pretty(v).expect("JSON value serialises");
    s.push('\n');
    s
}

impl Dir {
    pub fn open(dir: &Path) -> Result<Dir, String> {
        let spec = SpecDir::open(dir)?;
        if !spec.index.get("nodes").is_some_and(Value::is_array) {
            return Err("graph.json: nodes must be an array".into());
        }
        Ok(Dir { spec })
    }

    /// Start a graph: `dir` itself when it is named `specgraph`, else `dir/specgraph`, with `node` as its first
    /// node and `root` (a graph needs one). Refuses when there is a graph already; an invalid node leaves nothing behind.
    /// Returns the graph dir.
    pub fn init(dir: &Path, node: Map<String, Value>) -> Result<PathBuf, String> {
        if let Ok(old) = find_graph_dir(dir) {
            return Err(format!("{} already holds a graph", old.display()));
        }
        let root = if dir.file_name().is_some_and(|n| n == "specgraph") {
            dir.to_path_buf()
        } else {
            dir.join("specgraph")
        };
        let existed = root.is_dir();
        std::fs::create_dir_all(&root).map_err(|e| format!("{}: {e}", root.display()))?;
        let mut d = Dir {
            spec: SpecDir::empty(root.clone()),
        };
        // the product: rules on it bind whatever it contains
        d.put_root(node.get("id").cloned().unwrap_or_default());
        if let Err(e) = d.new_node(node, None) {
            if !existed {
                let _ = std::fs::remove_dir(&root); // only succeeds while it is empty
            }
            return Err(e);
        }
        Ok(root)
    }

    fn entries(&self) -> &Vec<Value> {
        self.spec.index["nodes"]
            .as_array()
            .expect("checked in open")
    }
    fn entry_mut(&mut self, id: &str) -> Option<&mut Value> {
        self.spec.index["nodes"]
            .as_array_mut()?
            .iter_mut()
            .find(|e| e.get("id").and_then(Value::as_str) == Some(id))
    }
    /// Ids in index order.
    pub fn ids(&self) -> Vec<String> {
        self.entries()
            .iter()
            .filter_map(|e| e.get("id")?.as_str().map(str::to_owned))
            .collect()
    }
    pub fn contains(&self, id: &str) -> bool {
        self.entries()
            .iter()
            .any(|e| e.get("id").and_then(Value::as_str) == Some(id))
    }
    fn rel_path(&self, id: &str) -> Result<String, String> {
        let rel = self
            .entries()
            .iter()
            .find(|e| e.get("id").and_then(Value::as_str) == Some(id))
            .ok_or_else(|| format!("no node {id}"))?
            .get("path")
            .and_then(Value::as_str)
            .map(str::to_owned)
            .ok_or_else(|| format!("index entry {id} has no path"))?;
        safe_rel(&rel).ok_or_else(|| format!("Path escapes graph directory: {rel}"))?;
        Ok(rel)
    }
    /// Real path of a node file; refuses paths escaping the graph dir, also through symlinks.
    fn node_path(&self, id: &str) -> Result<PathBuf, String> {
        self.spec.resolve(&self.rel_path(id)?)
    }
    pub fn read_node(&self, id: &str) -> Result<Value, String> {
        let p = self.node_path(id)?;
        let text = std::fs::read_to_string(&p).map_err(|e| format!("{}: {e}", p.display()))?;
        serde_json::from_str(&text).map_err(|e| format!("{}: {e}", p.display()))
    }
    /// Hash that pins on `id` refer to: `artifact.sha256` for artifact nodes, else the node file hash.
    pub fn pin_hash(&self, id: &str) -> Result<String, String> {
        let node = self.read_node(id)?;
        if node.get("type").and_then(Value::as_str) == Some("artifact") {
            if let Some(h) = node.pointer("/artifact/sha256").and_then(Value::as_str) {
                return Ok(h.to_owned());
            }
        }
        Ok(sha256_hex(
            &std::fs::read(self.node_path(id)?).map_err(|e| e.to_string())?,
        ))
    }
    /// Write the node file; refresh the index `sha256` if the entry carries one. Returns whether the bytes changed.
    fn write_node(&mut self, id: &str, node: &Value) -> Result<bool, String> {
        self.write_node_at(id, node, true)
    }
    fn write_node_at(&mut self, id: &str, node: &Value, write: bool) -> Result<bool, String> {
        let p = self.node_path(id)?;
        let text = pretty(node);
        let changed = std::fs::read_to_string(&p).map_or(true, |old| old != text);
        if changed && write {
            std::fs::create_dir_all(p.parent().unwrap_or(&self.spec.root))
                .map_err(|e| e.to_string())?;
            std::fs::write(&p, &text).map_err(|e| format!("{}: {e}", p.display()))?;
        }
        if let Some(e) = self.entry_mut(id).filter(|e| e.get("sha256").is_some()) {
            e["sha256"] = json!(sha256_hex(text.as_bytes()));
        }
        Ok(changed)
    }
    pub fn save_index(&self) -> Result<(), String> {
        let p = self.spec.root.join("graph.json");
        std::fs::write(&p, pretty(&self.spec.index)).map_err(|e| format!("{}: {e}", p.display()))
    }

    /// Create a node (validated against the node schema before anything is written) and index it; with
    /// `parent`, also add `parent contains id`. A link may name a node that is still to come (see [`Dir::missing`]);
    /// its type is then checked when that node is created. Returns the new file's path relative to `graph.json`.
    pub fn new_node(
        &mut self,
        mut node: Map<String, Value>,
        parent: Option<&str>,
    ) -> Result<String, String> {
        let id = node
            .get("id")
            .and_then(Value::as_str)
            .ok_or("missing id")?
            .to_owned();
        let ty = node
            .get("type")
            .and_then(Value::as_str)
            .ok_or("missing type")?
            .to_owned();
        if self.contains(&id) {
            return Err(format!("node {id} already exists"));
        }
        if let Some(p) = parent {
            if !self.contains(p) {
                return Err(format!("no parent node {p}"));
            }
        }
        for (edge, list) in node
            .get("links")
            .and_then(Value::as_object)
            .into_iter()
            .flatten()
        {
            for to in list
                .as_array()
                .into_iter()
                .flatten()
                .filter_map(Value::as_str)
            {
                self.check_edge(&id, edge, to)?;
                if self.contains(to) {
                    self.check_link_types((&id, &ty), edge, (to, &self.type_of(to)?))?;
                }
            }
        }
        // links that were written before this node
        for (from, edge) in self.links_into(&id)? {
            self.check_link_types((&from, &self.type_of(&from)?), &edge, (&id, &ty))
                .map_err(|why| format!("{from} already links to {id}: {why}"))?;
        }
        node.shift_insert(0, "$schema".into(), json!(Kind::Node.id()));
        let node = Value::Object(node);
        schema::validate(Kind::Node, &node)
            .map_err(|e| format!("not a valid {ty} node:\n  {}", e.join("\n  ")))?;
        let rel = format!("{}/{id}.json", self.dir_for(&ty));
        let mut entry = json!({"id": id, "path": rel, "expectedType": ty});
        if self.entries().iter().any(|e| e.get("sha256").is_some()) {
            entry["sha256"] = json!("");
        }
        self.spec.index["nodes"]
            .as_array_mut()
            .expect("array")
            .push(entry);
        self.write_node(&id, &node)?;
        if let Some(p) = parent {
            self.link(p, "contains", &id)?;
        }
        self.save_index()?;
        Ok(rel)
    }

    /// Change what node `id` says; the links stay. The result is validated before anything is written. Returns
    /// whether it differs from before.
    pub fn edit_node(&mut self, id: &str, change: &NodeEdit) -> Result<bool, String> {
        let old = self.read_node(id)?;
        let mut node = old.clone();
        change.apply(node.as_object_mut().ok_or("node is not an object")?)?;
        if node == old {
            return Ok(false);
        }
        schema::validate(Kind::Node, &node)
            .map_err(|e| format!("not a valid node:\n  {}", e.join("\n  ")))?;
        self.write_node(id, &node)?;
        self.save_index()?;
        Ok(true)
    }

    /// Where a new node of type `ty` goes: the folder that holds most nodes of that type (the first of equals),
    /// else the usual one.
    fn dir_for(&self, ty: &str) -> String {
        let mut dirs: Vec<(String, usize)> = vec![];
        for id in self.ids() {
            let same = |n: &Value| n.get("type").and_then(Value::as_str) == Some(ty);
            let (Ok(rel), true) = (
                self.rel_path(&id),
                self.read_node(&id).is_ok_and(|n| same(&n)),
            ) else {
                continue;
            };
            let dir = rel.rsplit_once('/').map_or(".", |x| x.0).to_owned();
            match dirs.iter_mut().find(|d| d.0 == dir) {
                Some(d) => d.1 += 1,
                None => dirs.push((dir, 1)),
            }
        }
        let most = dirs.iter().map(|d| d.1).max();
        let found = dirs.into_iter().find(|d| Some(d.1) == most);
        found.map_or_else(|| format!("nodes/{}", vocab::dir_of(ty)), |d| d.0)
    }

    /// Targets of the links of `id` that are not in the graph (yet), as `(edge, target)`.
    pub fn missing(&self, id: &str) -> Result<Vec<(String, String)>, String> {
        let node = self.read_node(id)?;
        let mut found = Vec::new();
        for (edge, list) in node["links"].as_object().into_iter().flatten() {
            let targets = list.as_array().into_iter().flatten();
            for to in targets.filter_map(Value::as_str) {
                if !self.contains(to) {
                    found.push((edge.clone(), to.to_owned()));
                }
            }
        }
        Ok(found)
    }

    fn type_of(&self, id: &str) -> Result<String, String> {
        let node = self.read_node(id)?;
        Ok(node["type"].as_str().unwrap_or_default().to_owned())
    }

    /// Whether `edge` is a known edge type and not a link of a node to itself; neither node need exist.
    fn check_edge(&self, from: &str, edge: &str, to: &str) -> Result<(), String> {
        let names = vocab::edge_names();
        if !names.contains(&edge) {
            return Err(format!(
                "unknown edge type {edge} (one of {})",
                names.join(", ")
            ));
        }
        if from == to {
            return Err("self links are not allowed".into());
        }
        Ok(())
    }

    /// Whether the types of the two nodes allow the link, as [`crate::check`] sees it. Not asked for [`Dir::unlink`]:
    /// a wrong link can always be taken back.
    fn check_link_types(
        &self,
        from: (&str, &str),
        edge: &str,
        (to, ty): (&str, &str),
    ) -> Result<(), String> {
        let Some((_, why)) = vocab::forbidden_link(from, edge, (to, ty)) else {
            return Ok(());
        };
        let pairs = vocab::EDGE_TYPES.iter().find(|e| e.name == edge);
        let pairs = pairs.map_or(&[][..], |e| e.allowed);
        let allowed: Vec<String> = pairs.iter().map(|(a, b)| format!("{a} -> {b}")).collect();
        let mut msg = why;
        if !allowed.is_empty() {
            msg += &format!(" (allowed: {})", allowed.join(", "));
        }
        if edge == "implements" && ["decision", "policy", "design_token"].contains(&ty) {
            msg += &format!("; a {ty} binds a node by `{to} constrains {}`, or through a group that contains it", from.0);
        }
        Err(msg)
    }

    /// Add `from -edge-> to`. Returns false when the link already existed.
    pub fn link(&mut self, from: &str, edge: &str, to: &str) -> Result<bool, String> {
        self.check_edge(from, edge, to)?;
        if !self.contains(to) {
            return Err(format!("no node {to}"));
        }
        let mut node = self.read_node(from)?;
        self.check_link_types((from, &self.type_of(from)?), edge, (to, &self.type_of(to)?))?;
        let obj = node.as_object_mut().ok_or("node file is not an object")?;
        let links = obj.entry("links").or_insert_with(|| json!({}));
        let list = links
            .as_object_mut()
            .ok_or("links is not an object")?
            .entry(edge)
            .or_insert_with(|| json!([]))
            .as_array_mut()
            .ok_or("link list is not an array")?;
        if list.iter().any(|v| v.as_str() == Some(to)) {
            return Ok(false);
        }
        list.push(json!(to));
        self.write_node(from, &node)?;
        self.save_index()?;
        Ok(true)
    }

    /// Remove `from -edge-> to`, also when `to` does not exist. Returns false when there was no such link.
    pub fn unlink(&mut self, from: &str, edge: &str, to: &str) -> Result<bool, String> {
        self.check_edge(from, edge, to)?;
        if !self.contains(to) && !self.missing(from)?.iter().any(|m| m.0 == edge && m.1 == to) {
            return Err(format!("no node {to}"));
        }
        let mut node = self.read_node(from)?;
        let Some(links) = node.get_mut("links").and_then(Value::as_object_mut) else {
            return Ok(false);
        };
        let Some(list) = links.get_mut(edge).and_then(Value::as_array_mut) else {
            return Ok(false);
        };
        let before = list.len();
        list.retain(|v| v.as_str() != Some(to));
        if list.len() == before {
            return Ok(false);
        }
        if list.is_empty() {
            links.shift_remove(edge);
        }
        if links.is_empty() {
            node.as_object_mut().expect("object").shift_remove("links");
        }
        self.write_node(from, &node)?;
        self.save_index()?;
        Ok(true)
    }

    /// Links into `id` from other nodes, as `(source, edge)` in index order.
    fn links_into(&self, id: &str) -> Result<Vec<(String, String)>, String> {
        let mut found = Vec::new();
        for from in self.ids().into_iter().filter(|i| i != id) {
            let node = self.read_node(&from)?;
            for (edge, list) in node["links"].as_object().into_iter().flatten() {
                let mut targets = list.as_array().into_iter().flatten();
                if targets.any(|t| t.as_str() == Some(id)) {
                    found.push((from.clone(), edge.clone()));
                }
            }
        }
        Ok(found)
    }

    fn is_root(&self, id: &str) -> bool {
        self.spec.root_node() == Some(id)
    }

    /// Make the feature `id` the graph's root. Returns false when it already was.
    pub fn set_root(&mut self, id: &str) -> Result<bool, String> {
        let node = self.read_node(id)?;
        let ty = node.get("type").and_then(Value::as_str).unwrap_or("");
        if ty != "feature" {
            return Err(format!(
                "{id} is a {ty}; the root is the feature that stands for the product"
            ));
        }
        if self.is_root(id) {
            return Ok(false);
        }
        self.put_root(json!(id));
        self.save_index()?;
        Ok(true)
    }

    /// `root` in the index, in front of the nodes when it is new.
    fn put_root(&mut self, id: Value) {
        if let Some(index) = self.spec.index.as_object_mut() {
            if let Some(old) = index.get_mut("root") {
                *old = id;
                return;
            }
            let at = index.keys().position(|k| k == "nodes");
            index.shift_insert(at.unwrap_or(index.len()), "root".into(), id);
        }
    }

    /// Delete a node: file, index entry and the `contains` links to it. Any other link to it is a statement of
    /// the linking node, so it refuses while there are some, unless `unlink` says to drop those (and pins on the
    /// node) too. Refuses for the graph's root and its last node. Nothing is written when it refuses.
    pub fn remove(&mut self, id: &str, unlink: bool) -> Result<Removed, String> {
        let path = self.rel_path(id)?;
        let node = self.read_node(id)?;
        if self.is_root(id) {
            return Err(format!(
                "{id} is the root of the graph; name another one first: `ursus root ID`"
            ));
        }
        if self.entries().len() == 1 {
            return Err(format!("{id} is the only node; a graph needs one"));
        }
        let unlinked = self.links_into(id)?;
        let held: Vec<String> = unlinked
            .iter()
            .filter(|(_, edge)| edge != "contains")
            .map(|(from, edge)| format!("{from} {edge} {id}"))
            .collect();
        if !held.is_empty() && !unlink {
            return Err(format!(
                "{id} is still used; change these nodes first, or pass --unlink to drop the links:\n  {}",
                held.join("\n  ")
            ));
        }
        for (from, edge) in &unlinked {
            self.unlink(from, edge, id)?;
            self.edit_pins(from, |pins| pins.retain(|p| p["id"] != json!(id)))?;
        }
        let file = self.node_path(id)?;
        self.spec.index["nodes"]
            .as_array_mut()
            .expect("checked in open")
            .retain(|e| e.get("id").and_then(Value::as_str) != Some(id));
        self.save_index()?;
        std::fs::remove_file(&file).map_err(|e| format!("{}: {e}", file.display()))?;
        let mut ungrouped = Vec::new();
        let members = node.pointer("/links/contains").and_then(Value::as_array);
        for m in members.into_iter().flatten().filter_map(Value::as_str) {
            if self.contains(m) && !self.links_into(m)?.iter().any(|(_, e)| e == "contains") {
                ungrouped.push(m.to_owned());
            }
        }
        Ok(Removed {
            path,
            unlinked,
            ungrouped,
        })
    }

    /// Give a node another id: in its file (which moves along when it is named after the id), the index, every
    /// link and pin, and the graph's root. Text that names the old id is left alone, see
    /// [`crate::query::mentions`]. Returns the ids of the other nodes that changed.
    pub fn rename(&mut self, old: &str, new: &str) -> Result<Vec<String>, String> {
        let old_rel = self.rel_path(old)?;
        if self.contains(new) {
            return Err(format!("node {new} already exists"));
        }
        let mut node = self.read_node(old)?;
        node["id"] = json!(new);
        schema::validate(Kind::Node, &node)
            .map_err(|e| format!("not a valid node as {new}:\n  {}", e.join("\n  ")))?;
        let new_rel = match old_rel.strip_suffix(&format!("{old}.json")) {
            Some(dir) if dir.is_empty() || dir.ends_with('/') => format!("{dir}{new}.json"),
            _ => old_rel.clone(),
        };
        let old_file = self.node_path(old)?;
        if new_rel != old_rel && self.spec.resolve(&new_rel)?.exists() {
            return Err(format!("{new_rel} already exists"));
        }
        let users = self.links_into(old)?;
        let root = self.is_root(old);
        let entry = self.entry_mut(old).expect("rel_path found it");
        entry["id"] = json!(new);
        entry["path"] = json!(new_rel);
        if root {
            self.put_root(json!(new));
        }
        self.write_node(new, &node)?;
        let mut changed: Vec<String> = Vec::new();
        for (from, edge) in users {
            let mut n = self.read_node(&from)?;
            for t in n["links"][&edge].as_array_mut().into_iter().flatten() {
                if t.as_str() == Some(old) {
                    *t = json!(new);
                }
            }
            self.write_node(&from, &n)?;
            self.edit_pins(&from, |pins| {
                for p in pins.iter_mut().filter(|p| p["id"] == json!(old)) {
                    p["id"] = json!(new);
                }
            })?;
            if !changed.contains(&from) {
                changed.push(from);
            }
        }
        self.save_index()?;
        if new_rel != old_rel {
            std::fs::remove_file(&old_file).map_err(|e| format!("{}: {e}", old_file.display()))?;
        }
        Ok(changed)
    }

    /// Change the `pins` of a node, if it has any; an emptied list goes away.
    fn edit_pins(&mut self, id: &str, f: impl FnOnce(&mut Vec<Value>)) -> Result<(), String> {
        let mut node = self.read_node(id)?;
        let Some(pins) = node.get_mut("pins").and_then(Value::as_array_mut) else {
            return Ok(());
        };
        f(pins);
        if pins.is_empty() {
            node.as_object_mut().expect("has pins").shift_remove("pins");
        }
        self.write_node(id, &node)?;
        Ok(())
    }

    /// Rewrite every node file and `graph.json` canonically and refresh the index hashes. Returns the changed
    /// paths (relative to `graph.json`). Pins are not touched: run [`Dir::pin`] afterwards.
    pub fn fmt(&mut self) -> Result<Vec<String>, String> {
        self.fmt_run(true)
    }

    /// Dry run of [`Dir::fmt`]: the paths it would change; nothing is written.
    pub fn fmt_plan(&self) -> Result<Vec<String>, String> {
        self.clone().fmt_run(false)
    }

    fn fmt_run(&mut self, write: bool) -> Result<Vec<String>, String> {
        let mut changed = Vec::new();
        for id in self.ids() {
            let node = self.read_node(&id)?;
            if self.write_node_at(&id, &node, write)? {
                changed.push(self.rel_path(&id)?);
            }
        }
        let before = std::fs::read_to_string(self.spec.root.join("graph.json")).unwrap_or_default();
        if before != pretty(&self.spec.index) {
            changed.push("graph.json".into());
        }
        if write {
            self.save_index()?;
        }
        Ok(changed)
    }

    /// Set the `pins` of `only` (default: every node with `derived_from` links) to the current source hashes.
    /// Repeats until stable, since a re-pinned node changes its own hash. Returns a [`PinChange`]
    /// per pin that was added or changed.
    pub fn pin(&mut self, only: Option<&str>) -> Result<Vec<PinChange>, String> {
        let ids = match only {
            Some(id) if !self.contains(id) => return Err(format!("no node {id}")),
            Some(id) => vec![id.to_owned()],
            None => self.ids(),
        };
        let mut log: Vec<PinChange> = Vec::new();
        for _ in 0..=ids.len() {
            let mut moved = false;
            for id in &ids {
                let mut node = self.read_node(id)?;
                let sources: Vec<String> = node
                    .pointer("/links/derived_from")
                    .and_then(Value::as_array)
                    .into_iter()
                    .flatten()
                    .filter_map(|v| v.as_str().map(str::to_owned))
                    .collect();
                if sources.is_empty() {
                    continue;
                }
                let mut touched = false;
                for src in sources.iter().filter(|s| self.contains(s)) {
                    let new = self.pin_hash(src)?;
                    let pins = node
                        .as_object_mut()
                        .ok_or("node file is not an object")?
                        .entry("pins")
                        .or_insert_with(|| json!([]))
                        .as_array_mut()
                        .ok_or("pins is not an array")?;
                    let old = match pins.iter_mut().find(|p| p["id"] == json!(src)) {
                        Some(p) => {
                            let old = p["sha256"].as_str().map(str::to_owned);
                            if old.as_deref().is_some_and(|o| o.eq_ignore_ascii_case(&new)) {
                                continue;
                            }
                            p["sha256"] = json!(new);
                            old
                        }
                        None => {
                            pins.push(json!({"id": src, "sha256": new}));
                            None
                        }
                    };
                    log.push(PinChange {
                        node: id.clone(),
                        source: src.clone(),
                        old,
                        new,
                    });
                    touched = true;
                }
                if touched {
                    moved |= self.write_node(id, &node)?;
                }
            }
            if !moved {
                break;
            }
        }
        self.save_index()?;
        Ok(log)
    }
}

/// A check to add: what to run, and what it must prove.
#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct NewCheck {
    pub command: String,
    pub asserts: Vec<String>,
}

/// An assert to drop.
#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct DropAssert {
    pub text: String,
    /// The command of the check it belongs to. Only looked at when `text` alone doesn't name one assert.
    pub command: Option<String>,
}

/// The field that holds the text of a node of type `ty`; each type has exactly one.
pub fn text_field(ty: &str) -> &'static str {
    match ty {
        "feature" | "layer" => "description",
        "behavior" => "expectation",
        _ => "statement",
    }
}

/// A change to what a node says. Applied in the order of the fields; a text that has to name one place and
/// names none or several is an error, unless one entry to drop is exactly that text. A `- ` in front, as `show`
/// prints it, stands for the start of a constraint or assert.
#[derive(Default)]
pub struct NodeEdit {
    /// Drop the constraint that contains this text.
    pub drop_constraints: Vec<String>,
    /// Drop the check whose command (or other text) contains this text.
    pub drop_verification: Vec<String>,
    /// Drop the entry of `asserts` that contains this text.
    pub drop_asserts: Vec<DropAssert>,
    /// `(old, new)`: `old` stands exactly once in the title, text, constraints, checks and metadata.
    pub replace: Vec<(String, String)>,
    pub title: Option<String>,
    /// The `expectation`, `statement` or `description`, whichever the node has.
    pub text: Option<String>,
    pub category: Option<String>,
    pub severity: Option<String>,
    pub rationale: Option<String>,
    pub constraints: Vec<String>,
    /// Further checks. One whose command the node already has only gets the `asserts` it does not have.
    pub verification: Vec<NewCheck>,
    /// More that the node's only check (after the drops) must prove.
    pub asserts: Vec<String>,
}

impl DropAssert {
    fn apply(&self, checks: &mut [Value]) -> Result<(), String> {
        let (c, k) = self.find(checks)?;
        let list = checks[c]["asserts"].as_array_mut();
        list.expect("find only looks at lists").remove(k);
        Ok(())
    }

    /// The check and the place in its `asserts`.
    fn find(&self, checks: &[Value]) -> Result<(usize, usize), String> {
        let asserts = |c: &Value| c.get("asserts").and_then(Value::as_array).cloned();
        let all: Vec<(usize, usize, Value)> = checks
            .iter()
            .enumerate()
            .flat_map(|(c, check)| {
                let list = asserts(check).unwrap_or_default().into_iter().enumerate();
                list.map(move |(k, v)| (c, k, v))
            })
            .collect();
        let named = |among: &[&(usize, usize, Value)]| -> Result<(usize, usize), String> {
            let entries: Vec<&Value> = among.iter().map(|x| &x.2).collect();
            let (c, k, v) = among[pick(&entries, &self.text, "assert")?];
            // the same property under another check is another entry
            let mut holders: Vec<usize> = among.iter().filter(|x| x.2 == *v).map(|x| x.0).collect();
            holders.dedup();
            if holders.len() > 1 {
                let runs = holders
                    .iter()
                    .map(|&c| format!("\n  {}", run_of(&checks[c])));
                return Err(format!(
                    "{} checks have the assert: {}\n  put --verification COMMAND before the --drop-assert, with the one it belongs to:{}",
                    holders.len(),
                    self.text,
                    runs.collect::<String>()
                ));
            }
            Ok((*c, *k))
        };
        named(&all.iter().collect::<Vec<_>>()).or_else(|e| {
            let of = |x: &&(usize, usize, Value)| {
                let command = &checks[x.0];
                let command = command.get("command").unwrap_or(command).as_str();
                self.command.is_some() && command == self.command.as_deref()
            };
            named(&all.iter().filter(of).collect::<Vec<_>>()).map_err(|_| e)
        })
    }
}

impl NodeEdit {
    fn apply(&self, n: &mut Map<String, Value>) -> Result<(), String> {
        for t in &self.drop_constraints {
            drop_one(n.get_mut("constraints"), t, "constraint")?;
        }
        for t in &self.drop_verification {
            drop_one(n.get_mut("verification"), t, "verification")?;
        }
        for t in &self.drop_asserts {
            let checks = n.get_mut("verification").and_then(Value::as_array_mut);
            t.apply(checks.map_or(&mut [], |c| &mut c[..]))?;
        }
        if let Some(checks) = n.get_mut("verification").and_then(Value::as_array_mut) {
            for c in checks.iter_mut().filter_map(Value::as_object_mut) {
                if c.get("asserts") == Some(&json!([])) {
                    c.shift_remove("asserts");
                }
            }
        }
        if n.get("constraints") == Some(&json!([])) {
            n.shift_remove("constraints");
        }
        for (old, new) in &self.replace {
            if old.is_empty() {
                return Err("nothing to replace: the old text is empty".into());
            }
            let mut texts = vec![];
            for (k, v) in n.iter_mut() {
                if EDITABLE.contains(&k.as_str()) {
                    strings(v, &mut texts);
                }
            }
            let found = texts.iter().map(|s| s.matches(old).count()).sum();
            // `show` and `context` print a constraint or assert as `- text`
            if let (0, Some(start)) = (found, old.strip_prefix("- ")) {
                let mut entries = vec![];
                for (k, v) in n.iter_mut() {
                    match (k.as_str(), v) {
                        ("constraints", v) => strings(v, &mut entries),
                        ("verification", Value::Array(checks)) => checks
                            .iter_mut()
                            .filter_map(|c| c.get_mut("asserts"))
                            .for_each(|a| strings(a, &mut entries)),
                        _ => {}
                    }
                }
                entries.retain(|e| e.starts_with(start));
                only_one(entries.len(), old, "text")?;
                let rest = entries[0][start.len()..].to_owned();
                *entries[0] = new.strip_prefix("- ").unwrap_or(new).to_owned() + &rest;
                continue;
            }
            only_one(found, old, "text").map_err(|e| match old.contains("\n- ") {
                true if found == 0 => format!("{e}\n  a passage lies within the text or within one constraint, not across: one --replace for each"),
                _ => e,
            })?;
            for s in texts {
                *s = s.replace(old, new);
            }
        }
        if let Some(text) = &self.text {
            let key = ["expectation", "statement", "description"];
            let key = key.into_iter().find(|k| n.contains_key(*k));
            n[key.ok_or("the node has no text")?] = json!(text);
        }
        for (k, v) in [
            ("title", &self.title),
            ("category", &self.category),
            ("severity", &self.severity),
        ] {
            if let Some(v) = v {
                n.insert(k.into(), json!(v));
            }
        }
        if let Some(r) = &self.rationale {
            let meta = n.entry("metadata").or_insert_with(|| json!({}));
            meta["rationale"] = json!(r);
        }
        if !self.constraints.is_empty() {
            if !n.contains_key("constraints") {
                let at = n.keys().position(|k| k == "verification" || k == "links");
                n.shift_insert(at.unwrap_or(n.len()), "constraints".into(), json!([]));
            }
            let list = n["constraints"].as_array_mut();
            add_new(list.ok_or("constraints is not a list")?, &self.constraints);
        }
        for check in &self.verification {
            let command = &check.command;
            let list = n.entry("verification").or_insert_with(|| json!([]));
            let list = list.as_array_mut().ok_or("verification is not a list")?;
            let same = |c: &Value| c == command || c.get("command") == Some(&json!(command));
            let k = list.iter().position(same).unwrap_or_else(|| {
                list.push(json!({"command": command}));
                list.len() - 1
            });
            add_asserts(&mut list[k], &check.asserts)?;
        }
        let checks = n.get_mut("verification").and_then(Value::as_array_mut);
        if checks.as_ref().is_some_and(|c| c.is_empty()) {
            return Err("that would drop the last check. To replace it, name the new one in the same call: --drop-verification TEXT --verification COMMAND".into());
        }
        if !self.asserts.is_empty() {
            match checks.map(|c| &mut c[..]) {
                Some([one]) => add_asserts(one, &self.asserts)?,
                Some(all) => {
                    let runs: Vec<String> =
                        all.iter().map(|c| format!("\n  {}", run_of(c))).collect();
                    return Err(format!(
                        "the node has {} checks: put --verification COMMAND before the asserts, with the one they belong to:{}",
                        all.len(),
                        runs.concat()
                    ));
                }
                None => return Err("the node has no check that asserts could belong to".into()),
            }
        }
        Ok(())
    }
}

/// Append the entries that `list` does not have.
fn add_new(list: &mut Vec<Value>, more: &[String]) {
    for m in more {
        if !list.iter().any(|v| v == m) {
            list.push(json!(m));
        }
    }
}

/// Add what `check` must prove; a check that is a plain string becomes a command.
fn add_asserts(check: &mut Value, asserts: &[String]) -> Result<(), String> {
    if asserts.is_empty() {
        return Ok(());
    }
    if let Value::String(command) = check {
        *check = json!({"command": command});
    }
    let o = check.as_object_mut().ok_or("a check is not an object")?;
    let known = o.entry("asserts").or_insert_with(|| json!([]));
    add_new(
        known.as_array_mut().ok_or("asserts is not a list")?,
        asserts,
    );
    Ok(())
}

/// What to look at for a check that a person or agent does by hand: the description of an observation, or the steps
/// of a manual check with the result to expect.
pub(crate) fn by_hand(check: &Value) -> Option<String> {
    let text = |k: &str| check.get(k).and_then(Value::as_str);
    match text("kind")? {
        "observation" => text("description").map(str::to_owned),
        "manual" => {
            let steps = check.get("steps")?.as_array()?.iter();
            let steps: Vec<&str> = steps.filter_map(Value::as_str).collect();
            let more = [("Expected", "expected"), ("Note", "description")];
            let more = more.map(|(name, k)| text(k).map(|t| format!(". {name}: {t}")));
            Some(steps.join("; ") + &more.into_iter().flatten().collect::<String>())
        }
        _ => None,
    }
}

/// What a check runs: the command, or what to look at by hand, or the check as compact JSON (without `asserts`)
/// when it is more than that.
pub(crate) fn run_of(check: &Value) -> String {
    let Value::Object(o) = check else {
        return check
            .as_str()
            .map_or_else(|| check.to_string(), str::to_owned);
    };
    if let Some(text) = by_hand(check) {
        return text;
    }
    let mut rest = o.clone();
    rest.shift_remove("asserts");
    if rest.get("kind") == Some(&json!("command")) {
        rest.shift_remove("kind");
    }
    let text = |k: &str| rest.get(k).and_then(Value::as_str);
    match (text("command"), text("cwd"), rest.len()) {
        (Some(c), None, 1) => c.to_owned(),
        (Some(c), Some(dir), 2) => {
            let plain = |c: char| c.is_ascii_alphanumeric() || "/._-".contains(c);
            let dir = match dir.chars().all(plain) {
                true => dir.to_owned(),
                false => format!("'{}'", dir.replace('\'', r"'\''")),
            };
            format!("(cd {dir} && {c})")
        }
        _ => Value::Object(rest).to_string(),
    }
}

const EDITABLE: [&str; 7] = [
    "title",
    "description",
    "expectation",
    "statement",
    "constraints",
    "verification",
    "metadata",
];

/// Whether a constraint, a check (except its `asserts`) or an assert contains `t`.
fn has(v: &Value, t: &str) -> bool {
    match v {
        Value::String(s) => s.contains(t),
        Value::Object(o) => o.iter().any(|(k, v)| k != "asserts" && has(v, t)),
        Value::Array(a) => a.iter().any(|v| has(v, t)),
        _ => false,
    }
}

fn only_one(found: usize, t: &str, what: &str) -> Result<(), String> {
    match found {
        1 => Ok(()),
        0 => Err(format!("no {what} contains: {t}")),
        n => Err(format!("{what} found {n} times, give more of it: {t}")),
    }
}

/// Which of `entries` the text `t` names: the one that is exactly `t`, else the only one that contains it, else
/// the only one that starts with what follows `- `. Equal entries count as one.
fn pick(entries: &[&Value], t: &str, what: &str) -> Result<usize, String> {
    let find = |hit: &dyn Fn(&Value) -> bool| -> Vec<usize> {
        let mut out: Vec<usize> = vec![];
        for (k, v) in entries.iter().enumerate().filter(|(_, v)| hit(v)) {
            if !out.iter().any(|&o| entries[o] == *v) {
                out.push(k);
            }
        }
        out
    };
    let exact = find(&|v| v == t || v.get("command").is_some_and(|c| c == t));
    if let [one] = exact[..] {
        return Ok(one);
    }
    let mut found = find(&|v| has(v, t));
    if let (true, Some(start)) = (found.is_empty(), t.strip_prefix("- ")) {
        found = find(&|v| v.as_str().is_some_and(|s| s.starts_with(start)));
    }
    only_one(found.len(), t, what)?;
    Ok(found[0])
}

/// Remove the one entry of `list` that `t` names.
fn drop_one(list: Option<&mut Value>, t: &str, what: &str) -> Result<(), String> {
    let mut none = vec![];
    let list = list.and_then(Value::as_array_mut).unwrap_or(&mut none);
    let k = pick(&list.iter().collect::<Vec<_>>(), t, what)?;
    list.remove(k);
    Ok(())
}

/// All texts in `v`, except the kind of a check.
fn strings<'a>(v: &'a mut Value, out: &mut Vec<&'a mut String>) {
    match v {
        Value::String(s) => out.push(s),
        Value::Array(a) => a.iter_mut().for_each(|v| strings(v, out)),
        Value::Object(o) => {
            let texts = o.iter_mut().filter(|(k, _)| *k != "kind");
            texts.for_each(|(_, v)| strings(v, out));
        }
        _ => {}
    }
}

/// Build a node object in the conventional key order. Callers fill in the optional fields they have.
#[derive(Default)]
pub struct NodeSpec {
    pub id: String,
    pub ty: String,
    pub title: String,
    /// The `expectation`, `statement` or `description`, by type ([`text_field`]).
    pub text: Option<String>,
    pub category: Option<String>,
    pub severity: Option<String>,
    pub verification: Vec<NewCheck>,
    pub rationale: Option<String>,
    pub constraints: Vec<String>,
    /// Links of the node, as `(edge, target)`.
    pub links: Vec<(String, String)>,
}

impl NodeSpec {
    /// Each verification becomes a check: `{"command": ...}` for a behavior or when it has asserts, else the
    /// plain string.
    pub fn into_map(self) -> Map<String, Value> {
        let mut m = Map::new();
        m.insert("id".into(), json!(self.id));
        m.insert("type".into(), json!(self.ty));
        m.insert("title".into(), json!(self.title));
        for (k, v) in [
            (text_field(&self.ty), self.text),
            ("category", self.category),
            ("severity", self.severity),
        ] {
            if let Some(v) = v {
                m.insert(k.into(), json!(v));
            }
        }
        if !self.constraints.is_empty() {
            m.insert("constraints".into(), json!(self.constraints));
        }
        if !self.verification.is_empty() {
            let checks = self.verification.iter().map(|v| {
                let mut check = json!(v.command);
                if self.ty == "behavior" {
                    check = json!({"command": v.command});
                }
                add_asserts(&mut check, &v.asserts).expect("made above");
                check
            });
            let checks: Vec<Value> = checks.collect();
            m.insert("verification".into(), json!(checks));
        }
        if let Some(r) = self.rationale {
            m.insert("metadata".into(), json!({"rationale": r}));
        }
        if !self.links.is_empty() {
            let mut links = Map::new();
            for (edge, to) in self.links {
                let list = links.entry(edge).or_insert_with(|| json!([]));
                let list = list.as_array_mut().expect("made above");
                if !list.contains(&json!(to)) {
                    list.push(json!(to));
                }
            }
            m.insert("links".into(), Value::Object(links));
        }
        m
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn tmp(name: &str) -> PathBuf {
        let d = std::env::temp_dir().join(format!("ursus-edit-{name}-{}", std::process::id()));
        let _ = std::fs::remove_dir_all(&d);
        std::fs::create_dir_all(&d).unwrap();
        std::fs::write(
            d.join("graph.json"),
            pretty(&json!({"specgraphVersion": "1.0.0", "nodes": []})),
        )
        .unwrap();
        d
    }

    fn feature(id: &str) -> Map<String, Value> {
        NodeSpec {
            id: id.into(),
            ty: "feature".into(),
            title: format!("Feature {id}"),
            text: Some("A feature".into()),
            ..Default::default()
        }
        .into_map()
    }

    #[test]
    fn new_link_unlink_keep_the_graph_valid() {
        let d = tmp("flow");
        // an empty node list is schema-invalid (minItems 1), so seed the first node by hand
        let mut dir = Dir::open(&d).unwrap();
        dir.new_node(feature("A"), None).unwrap();
        dir.new_node(feature("B"), Some("A")).unwrap();
        assert!(dir.link("B", "depends_on", "A").unwrap());
        assert!(!dir.link("B", "depends_on", "A").unwrap());
        assert!(dir.link("A", "depends_on", "A").is_err());
        let r = crate::validate::validate_dir(&d, true).unwrap();
        assert!(r.errors.is_empty(), "{:?}", r.errors);
        assert!(dir.unlink("B", "depends_on", "A").unwrap());
        assert!(!dir.unlink("B", "depends_on", "A").unwrap());
        assert!(dir.read_node("B").unwrap().get("links").is_none());
        assert!(dir.new_node(feature("A"), None).is_err());
        std::fs::remove_dir_all(d).unwrap();
    }

    #[test]
    fn a_new_node_joins_the_folder_its_type_already_has() {
        let spec = tmp("folder");
        let mut d = Dir::open(&spec).unwrap();
        d.new_node(feature("F-1"), None).unwrap();
        assert_eq!(
            d.new_node(decision("DEC-1"), Some("F-1")).unwrap(),
            "nodes/decisions/DEC-1.json"
        );
        std::fs::create_dir_all(spec.join("nodes/adr")).unwrap();
        std::fs::rename(
            spec.join("nodes/decisions/DEC-1.json"),
            spec.join("nodes/adr/DEC-1.json"),
        )
        .unwrap();
        d.entry_mut("DEC-1").unwrap()["path"] = json!("nodes/adr/DEC-1.json");
        d.save_index().unwrap();
        assert_eq!(
            d.new_node(decision("DEC-2"), Some("F-1")).unwrap(),
            "nodes/adr/DEC-2.json"
        );
        assert_eq!(
            d.new_node(feature("F-2"), None).unwrap(),
            "nodes/features/F-2.json"
        );
    }

    #[test]
    fn invalid_node_is_not_written() {
        let d = tmp("invalid");
        let mut dir = Dir::open(&d).unwrap();
        let mut bad = feature("X");
        bad.shift_remove("description");
        assert!(dir.new_node(bad, None).is_err());
        assert!(dir.ids().is_empty());
        std::fs::remove_dir_all(d).unwrap();
    }

    #[test]
    fn an_assert_of_several_checks_is_dropped_from_the_named_one() {
        let d = tmp("drop-assert");
        let mut dir = Dir::open(&d).unwrap();
        let node = json!({"id": "D-1", "type": "domain", "title": "One", "statement": "It simply works.",
            "verification": [{"command": "run a", "asserts": ["works", "is fast"]}, {"command": "run b", "asserts": ["works", "is fast too"]}]});
        dir.new_node(node.as_object().unwrap().clone(), None)
            .unwrap();
        let mut drop = |text: &str, command: Option<&str>| {
            let e = NodeEdit {
                drop_asserts: vec![DropAssert {
                    text: text.into(),
                    command: command.map(str::to_owned),
                }],
                ..Default::default()
            };
            let r = dir.edit_node("D-1", &e);
            r.map(|_| dir.read_node("D-1").unwrap()["verification"].clone())
        };
        let why = drop("works", None).unwrap_err();
        for part in [
            "2 checks",
            "--verification COMMAND before",
            "run a",
            "run b",
        ] {
            assert!(why.contains(part), "{why}");
        }
        // a command that no check has names none of them
        assert_eq!(drop("works", Some("run")).unwrap_err(), why);
        // a part of the text that is not unique in the node can be so in the check
        assert!(drop("fast", None).is_err());
        let left = drop("fast", Some("run b")).unwrap();
        assert_eq!(left[1]["asserts"], json!(["works"]));
        let left = drop("works", Some("run b")).unwrap();
        assert_eq!(
            left,
            json!([{"command": "run a", "asserts": ["works", "is fast"]}, {"command": "run b"}])
        );
        // text that names one assert needs no command, and another check before it doesn't matter
        let left = drop("is fast", Some("run b")).unwrap();
        assert_eq!(left[0]["asserts"], json!(["works"]));
        std::fs::remove_dir_all(d).unwrap();
    }

    fn drops(texts: &[&str]) -> Vec<DropAssert> {
        let one = |t: &&str| DropAssert {
            text: t.to_string(),
            command: None,
        };
        texts.iter().map(one).collect()
    }

    #[test]
    fn edit_changes_only_what_it_names_and_writes_nothing_invalid() {
        let d = tmp("edit");
        let mut dir = Dir::open(&d).unwrap();
        let node = json!({"id": "D-1", "type": "domain", "title": "One", "statement": "It simply works.", "constraints": ["fast", "safe and fast"],
            "verification": [{"kind": "command", "command": "run a", "asserts": ["works", "is fast"]}, "run b"]});
        dir.new_node(node.as_object().unwrap().clone(), None)
            .unwrap();
        let mut edit = |e: NodeEdit| {
            dir.edit_node("D-1", &e)
                .map(|c| (c, dir.read_node("D-1").unwrap()))
        };
        let s = |v: &[&str]| -> Vec<String> { v.iter().map(|x| x.to_string()).collect() };
        let check = |command: &str, asserts: &[&str]| NewCheck {
            command: command.into(),
            asserts: s(asserts),
        };

        // ambiguous, missing, invalid: refused, and all of the edit with it
        for bad in [
            NodeEdit {
                title: Some("New".into()),
                drop_constraints: s(&["fas"]),
                ..Default::default()
            },
            NodeEdit {
                title: Some("New".into()),
                drop_asserts: drops(&["slow"]),
                ..Default::default()
            },
            NodeEdit {
                title: Some("New".into()),
                replace: vec![("fast".into(), "x".into())],
                ..Default::default()
            },
            NodeEdit {
                title: Some("New".into()),
                asserts: s(&["p"]), // of which of the two checks?
                ..Default::default()
            },
            NodeEdit {
                title: Some(String::new()),
                ..Default::default()
            },
            NodeEdit {
                drop_verification: s(&["run a", "run b"]),
                ..Default::default()
            },
        ] {
            assert!(edit(bad).is_err());
        }
        let (changed, n) = edit(NodeEdit::default()).unwrap();
        assert!(!changed);
        assert_eq!(
            (&n["title"], &n["constraints"][0]),
            (&json!("One"), &json!("fast"))
        );

        let (changed, n) = edit(NodeEdit {
            drop_constraints: s(&["safe and"]),
            drop_asserts: drops(&["is fast"]),
            replace: vec![("works.".into(), "works well.".into())],
            constraints: s(&["small"]),
            verification: vec![check("run b", &["is small", "is small"])],
            ..Default::default()
        })
        .unwrap();
        assert!(changed);
        assert_eq!(n["statement"], "It simply works well.");
        assert_eq!(n["constraints"], json!(["fast", "small"]));
        assert_eq!(
            n["verification"],
            json!([{"kind": "command", "command": "run a", "asserts": ["works"]}, {"command": "run b", "asserts": ["is small"]}])
        );
        // the last constraint and assert take their list with them; a dropped and re-added check is replaced
        let (_, n) = edit(NodeEdit {
            drop_constraints: s(&["fast", "small"]),
            drop_asserts: drops(&["works"]),
            drop_verification: s(&["run b"]),
            verification: vec![check("run c", &[])],
            text: Some("Anew and better.".into()),
            rationale: Some("because of that".into()),
            ..Default::default()
        })
        .unwrap();
        assert!(n.get("constraints").is_none());
        assert_eq!(n["statement"], "Anew and better.");
        assert_eq!(n["metadata"]["rationale"], "because of that");
        assert_eq!(
            n["verification"],
            json!([{"kind": "command", "command": "run a"}, {"command": "run c"}])
        );
        std::fs::remove_dir_all(d).unwrap();
    }

    #[test]
    fn edit_replaces_text_of_a_check_by_hand_and_nothing_across_texts() {
        let d = tmp("edit-hand");
        let mut dir = Dir::open(&d).unwrap();
        let node = json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "It simply works.", "constraints": ["fast"],
            "verification": [{"kind": "observation", "description": "the logo is blue"}, {"kind": "manual", "steps": ["open it", "press Go"]}]});
        dir.new_node(node.as_object().unwrap().clone(), None)
            .unwrap();
        let mut swap = |a: &str, b: &str| {
            let replace = vec![(a.into(), b.into())];
            let edit = NodeEdit {
                replace,
                ..Default::default()
            };
            dir.edit_node("B-1", &edit)
                .map(|_| dir.read_node("B-1").unwrap())
        };
        swap("logo is blue", "logo is red").unwrap();
        let n = swap("press Go", "press Stop").unwrap();
        assert_eq!(
            n["verification"],
            json!([{"kind": "observation", "description": "the logo is red"}, {"kind": "manual", "steps": ["open it", "press Stop"]}])
        );
        let err = swap("It simply works.\n- fast", "Slow.").unwrap_err();
        assert!(err.contains("one --replace for each"), "{err}");
        let err = swap("nowhere", "x").unwrap_err();
        assert!(!err.contains("one --replace for each"), "{err}");
        assert_eq!(dir.read_node("B-1").unwrap(), n);
        std::fs::remove_dir_all(d).unwrap();
    }

    #[test]
    fn edit_takes_what_the_other_commands_print_and_adds_nothing_twice() {
        let d = tmp("edit-names");
        let mut dir = Dir::open(&d).unwrap();
        let node = json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "It simply works.", "constraints": ["fast as light", "breakfast"],
            "verification": [{"command": "cd x && run a", "asserts": ["works", "works", "slow is refused"]}]});
        dir.new_node(node.as_object().unwrap().clone(), None)
            .unwrap();
        let mut edit = |e: NodeEdit| {
            dir.edit_node("B-1", &e)
                .map(|c| (c, dir.read_node("B-1").unwrap()))
        };
        let s = |v: &[&str]| -> Vec<String> { v.iter().map(|x| x.to_string()).collect() };
        let check = |command: &str, asserts: &[&str]| NewCheck {
            command: command.into(),
            asserts: s(asserts),
        };
        let swap = |a: &str, b: &str| NodeEdit {
            replace: vec![(a.into(), b.into())],
            ..Default::default()
        };

        // a bullet is the start of a constraint or assert, nothing else
        let (_, n) = edit(swap("- fast as", "- quick as")).unwrap();
        assert_eq!(n["constraints"], json!(["quick as light", "breakfast"]));
        let (_, n) = edit(swap("- slow is", "too slow is")).unwrap();
        assert_eq!(n["verification"][0]["asserts"][2], "too slow is refused");
        for no in ["- light", "- It simply", "- as light"] {
            assert!(edit(swap(no, "x")).is_err(), "{no}");
        }

        // asserts without a command belong to the only check; what is there is not added again
        let (_, n) = edit(NodeEdit {
            constraints: s(&["breakfast", "small"]),
            drop_constraints: s(&["- quick as light"]),
            drop_asserts: drops(&["- too slow", "works"]),
            asserts: s(&["works", "new"]),
            ..Default::default()
        })
        .unwrap();
        assert_eq!(n["constraints"], json!(["breakfast", "small"]));
        assert_eq!(
            n["verification"],
            json!([{"command": "cd x && run a", "asserts": ["works", "new"]}])
        );
        let same = NodeEdit {
            verification: vec![check("cd x && run a", &["new"])],
            ..Default::default()
        };
        assert!(!edit(same).unwrap().0);

        // the last check can only be replaced
        let mut drop = NodeEdit {
            drop_verification: s(&["run a"]),
            ..Default::default()
        };
        let why = edit(drop).unwrap_err();
        assert!(
            why.contains("--drop-verification TEXT --verification COMMAND"),
            "{why}"
        );
        drop = NodeEdit {
            drop_verification: s(&["run a"]),
            verification: vec![
                check("run a", &["works"]),
                check("cd x && run a", &["works"]),
            ],
            ..Default::default()
        };
        let (_, n) = edit(drop).unwrap();
        assert_eq!(n["verification"].as_array().unwrap().len(), 2);
        // two checks: which one has to be said
        for ambiguous in [
            NodeEdit {
                asserts: s(&["more"]),
                ..Default::default()
            },
            NodeEdit {
                drop_asserts: drops(&["works"]),
                ..Default::default()
            },
        ] {
            let why = edit(ambiguous).unwrap_err();
            assert!(why.contains("checks"), "{why}");
        }
        // a command that is part of another is named by itself
        let (_, n) = edit(NodeEdit {
            drop_verification: s(&["run a"]),
            ..Default::default()
        })
        .unwrap();
        assert_eq!(n["verification"][0]["command"], "cd x && run a");
        std::fs::remove_dir_all(d).unwrap();
    }

    fn decision(id: &str) -> Map<String, Value> {
        NodeSpec {
            id: id.into(),
            ty: "decision".into(),
            title: format!("Decision {id}"),
            text: Some("We use X.".into()),
            category: Some("stack".into()),
            verification: vec![NewCheck {
                command: "grep -q X Cargo.toml".into(),
                asserts: vec![],
            }],
            rationale: Some("Because it is the simplest choice.".into()),
            ..Default::default()
        }
        .into_map()
    }

    #[test]
    fn index_hashes_follow_edits_and_pins_repair_staleness() {
        let d = tmp("hash");
        let mut dir = Dir::open(&d).unwrap();
        dir.new_node(decision("D1"), None).unwrap();
        dir.entry_mut("D1").unwrap()["sha256"] = json!(""); // the index now carries hashes
        assert_eq!(dir.fmt().unwrap(), ["graph.json"]);
        dir.new_node(decision("D2"), None).unwrap();
        dir.link("D2", "derived_from", "D1").unwrap();
        let strict = || crate::validate::validate_dir(&d, true).unwrap();
        assert_eq!(strict().errors[0].code, "pin_missing");
        assert_eq!(dir.pin(None).unwrap().len(), 1);
        assert!(strict().is_ok(), "{:?}", strict().errors);
        assert!(dir.pin(None).unwrap().is_empty());
        // editing D1 changes its hash: D2's pin is stale until re-pinned; the index hash followed the edit
        dir.new_node(decision("D3"), None).unwrap();
        dir.link("D1", "depends_on", "D3").unwrap();
        assert_eq!(strict().errors[0].code, "pin_mismatch");
        assert_eq!(dir.pin(Some("D2")).unwrap().len(), 1);
        assert!(strict().is_ok(), "{:?}", strict().errors);
        assert!(dir.fmt().unwrap().is_empty());
        std::fs::remove_dir_all(d).unwrap();
    }

    #[test]
    fn fmt_plan_reports_without_writing_and_escaping_paths_are_refused() {
        let d = tmp("plan");
        let mut dir = Dir::open(&d).unwrap();
        dir.new_node(feature("F1"), None).unwrap();
        let f = d.join("nodes/features/F1.json");
        let ugly = std::fs::read_to_string(&f).unwrap().replace("  ", "      ");
        std::fs::write(&f, &ugly).unwrap();
        let dir = Dir::open(&d).unwrap();
        let plan = dir.fmt_plan().unwrap();
        assert_eq!(plan, ["nodes/features/F1.json"]);
        assert_eq!(std::fs::read_to_string(&f).unwrap(), ugly);
        assert_eq!(Dir::open(&d).unwrap().fmt().unwrap(), plan);
        assert!(Dir::open(&d).unwrap().fmt_plan().unwrap().is_empty());

        let outside = d.join("../ursus-outside.json");
        std::fs::write(&outside, "{\"id\":\"X\"}").unwrap();
        let idx = std::fs::read_to_string(d.join("graph.json"))
            .unwrap()
            .replace("nodes/features/F1.json", "../ursus-outside.json");
        std::fs::write(d.join("graph.json"), idx).unwrap();
        let err = Dir::open(&d).unwrap().fmt().unwrap_err();
        assert!(err.contains("escapes"), "{err}");
        assert_eq!(std::fs::read_to_string(&outside).unwrap(), "{\"id\":\"X\"}");
        std::fs::remove_file(outside).ok();
    }
}
