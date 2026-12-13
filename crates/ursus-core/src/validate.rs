//! Full validation of a specgraph directory: the JSON Schemas ([`crate::schema`]) on `graph.json`, every node
//! file and the optional `graph.index.json` / `manifest.lock.json`, then the integrity checks
//! ([`crate::check`]). This is what `ursus check` runs.
use crate::check::{self, Issue, Report};
use crate::schema::{self, Kind};
use crate::specdir::SpecDir;
use serde_json::Value;
use std::path::Path;

/// `graph` is `graph.json` itself or a directory holding it (or holding `specgraph/graph.json`).
pub fn validate_dir(graph: &Path, strict: bool) -> Result<Report, String> {
    let spec = SpecDir::open(graph)?;
    let mut report = check::check_spec(&spec, strict);
    let read = |rel: &str| -> Option<Value> { serde_json::from_slice(&spec.read(rel)?).ok() };
    let mut schema_issue = |node: &str, what: &str, errs: Vec<String>| {
        for e in errs {
            report.errors.push(Issue {
                code: "schema",
                node: node.to_owned(),
                target: None,
                message: format!("{what}: {e}"),
            });
        }
    };
    let index = spec.index();
    if let Err(e) = schema::validate(Kind::Graph, index) {
        schema_issue("", "graph.json", e);
    }
    for r in index
        .get("nodes")
        .and_then(Value::as_array)
        .into_iter()
        .flatten()
    {
        let (Some(id), Some(rel)) = (
            r.get("id").and_then(Value::as_str),
            r.get("path").and_then(Value::as_str),
        ) else {
            continue;
        };
        // `read` refuses escaping paths (the checker reports them as missing files).
        if let Some(node) = read(rel) {
            if let Err(e) = schema::validate(Kind::Node, &node) {
                schema_issue(id, rel, e);
            }
        }
    }
    for (file, kind) in [
        ("graph.index.json", Kind::GraphIndex),
        ("manifest.lock.json", Kind::ManifestLock),
    ] {
        if let Some(doc) = read(file) {
            if let Err(e) = schema::validate(kind, &doc) {
                schema_issue("", file, e);
            }
        }
    }
    Ok(report)
}
