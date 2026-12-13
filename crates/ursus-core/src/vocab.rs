//! The specgraph vocabulary, defined once: node types (with the directory their files live in) and edge types,
//! plus the rules that restrict which node types an edge may join. `check`, `edit` and consumers (glossaries,
//! pickers) read it; a test asserts the node schema enum equals [`NODE_TYPES`].

/// One node type: schema name, directory under `nodes/` and a one-line meaning.
#[derive(Clone, Copy, Debug)]
pub struct NodeType {
    pub name: &'static str,
    pub dir: &'static str,
    pub blurb: &'static str,
}

/// One edge type: name and a one-line meaning.
#[derive(Clone, Copy, Debug)]
pub struct EdgeType {
    pub name: &'static str,
    pub blurb: &'static str,
}

const fn nt(name: &'static str, dir: &'static str, blurb: &'static str) -> NodeType {
    NodeType { name, dir, blurb }
}

pub const NODE_TYPES: [NodeType; 14] = [
    nt(
        "feature",
        "features",
        "A user-visible capability; groups behaviors.",
    ),
    nt(
        "layer",
        "layers",
        "A grouping whose decisions and policies propagate to what it contains.",
    ),
    nt(
        "behavior",
        "behaviors",
        "An observable behavior with an expectation and a verification.",
    ),
    nt(
        "decision",
        "decisions",
        "A recorded choice with category and rationale.",
    ),
    nt("domain", "domains", "A domain concept or entity."),
    nt(
        "policy",
        "policies",
        "A rule the system must obey, hard or soft.",
    ),
    nt(
        "foundation",
        "foundations",
        "Scaffolding the rest of the work relies on.",
    ),
    nt("design_token", "design_tokens", "A named design value."),
    nt(
        "ui_contract",
        "ui_contracts",
        "What a user interface must offer.",
    ),
    nt("api_contract", "api_contracts", "What an API must offer."),
    nt(
        "data_model",
        "data_models",
        "Shape of stored or exchanged data.",
    ),
    nt(
        "artifact",
        "artifacts",
        "A source file or generated output, pinned by hash.",
    ),
    nt(
        "equivalence_contract",
        "equivalence_contracts",
        "When two implementations count as equal.",
    ),
    nt(
        "pipeline",
        "pipelines",
        "A repeatable process that produces or verifies artifacts.",
    ),
];

pub const EDGE_TYPES: [EdgeType; 7] = [
    EdgeType {
        name: "contains",
        blurb: "Grouping: the source holds the target.",
    },
    EdgeType {
        name: "depends_on",
        blurb: "The source needs the target to be done first.",
    },
    EdgeType {
        name: "constrains",
        blurb: "The source (decision, policy, token) restricts the target.",
    },
    EdgeType {
        name: "implements",
        blurb: "A behavior or contract realises the domain or API contract it names.",
    },
    EdgeType {
        name: "derived_from",
        blurb: "The source is derived from the target and pins its hash.",
    },
    EdgeType {
        name: "verified_by",
        blurb: "A behavior is verified by a pipeline, equivalence contract or policy.",
    },
    EdgeType {
        name: "supersedes",
        blurb: "A newer decision replaces an older one.",
    },
];

/// Node types a foundation may `depends_on`.
pub const FOUNDATION_DEPENDS_ALLOWED: [&str; 3] = ["decision", "policy", "foundation"];

/// Allowed `(source type, target type)` pairs of `implements` edges (see `docs/edge-types.md`).
pub const IMPLEMENTS_ALLOWED: [(&str, &str); 4] = [
    ("behavior", "domain"),
    ("api_contract", "domain"),
    ("behavior", "api_contract"),
    ("behavior", "ui_contract"),
];

/// Allowed `(source type, target type)` pairs of `verified_by` edges (see `docs/edge-types.md`).
pub const VERIFIED_BY_ALLOWED: [(&str, &str); 5] = [
    ("behavior", "pipeline"),
    ("behavior", "equivalence_contract"),
    ("equivalence_contract", "pipeline"),
    ("behavior", "policy"),
    ("policy", "decision"),
];

/// Edge type names, in vocabulary order.
pub fn edge_names() -> Vec<&'static str> {
    EDGE_TYPES.iter().map(|e| e.name).collect()
}

/// Directory (under `nodes/`) for a node type; unknown types fall back to a naive plural.
pub fn dir_of(ty: &str) -> String {
    NODE_TYPES
        .iter()
        .find(|t| t.name == ty)
        .map_or_else(|| format!("{ty}s"), |t| t.dir.to_owned())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn node_schema_enum_equals_vocabulary() {
        let schema: serde_json::Value =
            serde_json::from_str(include_str!("../schemas/node.schema.json")).unwrap();
        let names: Vec<&str> = schema["properties"]["type"]["enum"]
            .as_array()
            .unwrap()
            .iter()
            .map(|v| v.as_str().unwrap())
            .collect();
        let vocab: Vec<&str> = NODE_TYPES.iter().map(|t| t.name).collect();
        assert_eq!(names, vocab);
    }

    #[test]
    fn dirs_are_plurals() {
        for t in NODE_TYPES {
            assert_eq!(t.dir, plural(t.name));
        }
    }
    fn plural(ty: &str) -> String {
        match ty.strip_suffix('y') {
            Some(stem) => format!("{stem}ies"),
            None => format!("{ty}s"),
        }
    }
}
