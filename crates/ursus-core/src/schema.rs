//! ursus' own JSON Schemas for the four specgraph documents (`schemas/*.schema.json`, `$id`s under
//! `https://ursus.invalid/`, which never resolves: nothing is fetched). Behaviour is pinned by the golden
//! verdicts in `tests/golden/schema.json`.
use jsonschema::error::ValidationErrorKind;
use jsonschema::Validator;
use serde_json::Value;
use std::sync::OnceLock;

/// The four document kinds.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Kind {
    /// `graph.json`
    Graph,
    /// one node file
    Node,
    /// `graph.index.json`
    GraphIndex,
    /// `manifest.lock.json`
    ManifestLock,
}

impl Kind {
    pub const ALL: [Kind; 4] = [
        Kind::Graph,
        Kind::Node,
        Kind::GraphIndex,
        Kind::ManifestLock,
    ];

    pub fn name(self) -> &'static str {
        match self {
            Kind::Graph => "graph",
            Kind::Node => "node",
            Kind::GraphIndex => "graph-index",
            Kind::ManifestLock => "manifest-lock",
        }
    }
    pub fn from_name(s: &str) -> Option<Kind> {
        Kind::ALL.into_iter().find(|k| k.name() == s)
    }
    /// `$id` of the schema; also the value generated files put in `$schema`.
    pub fn id(self) -> String {
        format!("{BASE}{}.schema.json", self.name())
    }
    fn source(self) -> &'static str {
        match self {
            Kind::Graph => include_str!("../schemas/graph.schema.json"),
            Kind::Node => include_str!("../schemas/node.schema.json"),
            Kind::GraphIndex => include_str!("../schemas/graph-index.schema.json"),
            Kind::ManifestLock => include_str!("../schemas/manifest-lock.schema.json"),
        }
    }
}

/// Common prefix of the schema `$id`s.
pub const BASE: &str = "https://ursus.invalid/schemas/";

fn validator(kind: Kind) -> &'static Validator {
    static CELLS: [OnceLock<Validator>; 4] = [
        OnceLock::new(),
        OnceLock::new(),
        OnceLock::new(),
        OnceLock::new(),
    ];
    CELLS[kind as usize].get_or_init(|| {
        let schema: Value =
            serde_json::from_str(kind.source()).expect("bundled schema is valid JSON");
        jsonschema::validator_for(&schema).expect("bundled schema compiles")
    })
}

/// `Ok` when `doc` satisfies the schema, else one message per violation (`path: problem`).
pub fn validate(kind: Kind, doc: &Value) -> Result<(), Vec<String>> {
    let errs: Vec<String> = validator(kind)
        .iter_errors(doc)
        .map(|e| match (e.kind(), doc["type"].as_str()) {
            // a field that only other node types have; the crate's text is "False schema does not allow ..."
            (ValidationErrorKind::FalseSchema, Some(ty)) => {
                format!("{}: a {ty} node has no such field", e.instance_path())
            }
            // the crate's text names two of the options and counts the others
            (ValidationErrorKind::Enum { options }, _) => {
                let all = options.as_array().into_iter().flatten();
                let all: Vec<_> = all.map(Value::to_string).collect();
                let (at, is) = (e.instance_path(), e.instance());
                format!("{at}: {is} is not one of {}", all.join(", "))
            }
            _ => format!("{}: {e}", e.instance_path()),
        })
        .collect();
    if errs.is_empty() {
        Ok(())
    } else {
        Err(errs)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    /// `$schema`, when present, must be exactly the ursus id of the document kind; any other id (including
    /// the former `sgui` ones) is rejected.
    #[test]
    fn only_the_ursus_schema_id_is_accepted() {
        let doc = |id: &str| json!({"$schema": id, "id": "F", "type": "feature", "title": "A feature", "description": "d"});
        assert!(validate(Kind::Node, &doc(&Kind::Node.id())).is_ok());
        assert!(Kind::Node.id().starts_with(BASE));
        for bad in [
            "https://sgui.invalid/schemas/node.schema.json",
            "https://ursus.invalid/schemas/graph.schema.json",
        ] {
            let errs = validate(Kind::Node, &doc(bad)).unwrap_err();
            assert!(errs[0].starts_with("/$schema"), "{errs:?}");
        }
    }

    #[test]
    fn a_wrong_value_is_answered_with_all_that_are_right() {
        let doc = json!({"id": "D-1", "type": "decision", "title": "A decision", "statement": "s", "category": "product", "verification": ["look"], "metadata": {"rationale": "because it is so"}});
        let says =
            r#"/category: "product" is not one of "architecture", "stack", "pattern", "interface""#;
        assert_eq!(validate(Kind::Node, &doc).unwrap_err(), [says]);
    }
}
