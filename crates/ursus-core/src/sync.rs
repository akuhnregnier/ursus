//! Spec/code coupling: a change that touches code must also touch the spec graph, or say why not.
//! Pure decision on a list of changed paths and a commit message; `ursus sync` feeds it from git.
//!
//! The escape hatch is a commit trailer: `Spec: none (<reason>)` for changes that alter no behaviour (refactor,
//! CI, dependency bump), or `Spec: ID[, ID...]` when existing nodes already cover the change unedited.

/// `path` is `prefix` or below it (`prefix` without trailing slash; empty = the repo root).
fn under(path: &str, prefix: &str) -> bool {
    let p = prefix.trim_end_matches('/');
    p.is_empty() || path == p || path.strip_prefix(p).is_some_and(|r| r.starts_with('/'))
}

/// The node ids in the text of a `graph.json` (none when it is not one).
pub fn index_ids(text: &str) -> Vec<String> {
    let index: serde_json::Value = serde_json::from_str(text).unwrap_or_default();
    let refs = index["nodes"].as_array().into_iter().flatten();
    refs.filter_map(|r| Some(r["id"].as_str()?.to_owned()))
        .collect()
}

/// Why `files` + `message` break the rule, or `Ok`. `spec_prefix` is the graph directory relative to the repo
/// root (empty when `graph.json` sits at the root, then only `graph.json` and `nodes/` count); `code` are path
/// prefixes whose change needs a spec change; `known` says whether a node id exists.
pub fn check_change(
    files: &[String],
    message: &str,
    spec_prefix: &str,
    code: &[String],
    known: &dyn Fn(&str) -> bool,
) -> Result<(), String> {
    if !files.iter().any(|f| code.iter().any(|c| under(f, c))) {
        return Ok(());
    }
    let in_spec = |f: &String| {
        if spec_prefix.is_empty() {
            f == "graph.json" || under(f, "nodes")
        } else {
            under(f, spec_prefix)
        }
    };
    if files.iter().any(in_spec) {
        return Ok(());
    }
    let trailers: Vec<&str> = message
        .lines()
        .filter_map(|l| l.strip_prefix("Spec:"))
        .map(str::trim)
        .collect();
    let hint = "code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`";
    let Some(t) = trailers.first() else {
        return Err(hint.into());
    };
    if let Some(rest) = t.strip_prefix("none") {
        let reason = rest
            .trim()
            .trim_start_matches('(')
            .trim_end_matches(')')
            .trim();
        return if reason.is_empty() {
            Err("`Spec: none` needs a reason: `Spec: none (<reason>)`".into())
        } else {
            Ok(())
        };
    }
    let ids: Vec<&str> = t.split([',', ' ']).filter(|s| !s.is_empty()).collect();
    if ids.is_empty() {
        return Err(hint.into());
    }
    match ids.iter().find(|id| !known(id)) {
        Some(id) => Err(format!("`Spec:` names {id}, which is not a node")),
        None => Ok(()),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn v(a: &[&str]) -> Vec<String> {
        a.iter().map(|s| s.to_string()).collect()
    }
    fn run(files: &[&str], msg: &str) -> Result<(), String> {
        check_change(&v(files), msg, "specgraph", &v(&["src", "tests/"]), &|id| {
            id == "A-1"
        })
    }

    #[test]
    fn code_only_needs_a_spec_change_or_trailer() {
        assert!(run(&["README.md"], "").is_ok());
        assert!(run(&["src/a.rs"], "x").is_err());
        assert!(
            run(&["srcfoo/a.rs"], "x").is_ok(),
            "prefix is a path, not a string"
        );
        assert!(run(&["src/a.rs", "specgraph/nodes/a.json"], "x").is_ok());
        assert!(run(&["tests/t.rs"], "x").is_err());
    }

    #[test]
    fn trailers() {
        assert!(run(&["src/a.rs"], "x\n\nSpec: none (pin bump)").is_ok());
        assert!(run(&["src/a.rs"], "Spec: none").is_err());
        assert!(run(&["src/a.rs"], "Spec: none ()").is_err());
        assert!(run(&["src/a.rs"], "Spec: A-1").is_ok());
        assert!(run(&["src/a.rs"], "Spec: A-1, B-2").is_err());
        assert!(run(&["src/a.rs"], "Spec:").is_err());
    }

    #[test]
    fn graph_at_the_repo_root() {
        let c = v(&["src"]);
        let k = |_: &str| true;
        assert!(check_change(&v(&["src/a", "nodes/x.json"]), "", "", &c, &k).is_ok());
        assert!(check_change(&v(&["src/a", "graph.json"]), "", "", &c, &k).is_ok());
        assert!(check_change(&v(&["src/a"]), "", "", &c, &k).is_err());
    }
}
