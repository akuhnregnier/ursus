//! The specgraph vocabulary, defined once: node types (with the directory their files live in) and edge types,
//! plus the rules that restrict which node types an edge may join. `check`, `edit` and consumers (glossaries,
//! pickers) read it; a test asserts the node schema enum equals [`NODE_TYPES`].

/// One node type: schema name, directory under `nodes/` and a one-line meaning (`description`) and a usage note.
#[derive(Clone, Copy, Debug)]
pub struct NodeType {
    pub name: &'static str,
    pub dir: &'static str,
    pub description: &'static str,
    pub usage: &'static str,
}

/// One edge type: name, a one-line meaning, a usage note and the allowed `(source type, target type)` pairs
/// (empty: unrestricted).
#[derive(Clone, Copy, Debug)]
pub struct EdgeType {
    pub name: &'static str,
    pub description: &'static str,
    pub usage: &'static str,
    pub allowed: &'static [(&'static str, &'static str)],
}

const fn nt(
    name: &'static str,
    dir: &'static str,
    description: &'static str,
    usage: &'static str,
) -> NodeType {
    NodeType {
        name,
        dir,
        description,
        usage,
    }
}

pub const NODE_TYPES: [NodeType; 14] = [
    nt(
        "feature",
        "features",
        "A user-visible capability; groups behaviors.",
        "Use it to group behaviors; link children with `contains`.",
    ),
    nt(
        "layer",
        "layers",
        "A grouping whose decisions and policies propagate to what it contains.",
        "Use it for cross-cutting decisions and policies; a node that depends on the layer inherits them.",
    ),
    nt(
        "behavior",
        "behaviors",
        "An observable behavior with an expectation and a verification.",
        "Write the expectation and how it is verified; link `implements` and `verified_by`.",
    ),
    nt(
        "decision",
        "decisions",
        "A recorded choice with category and rationale.",
        "Give a category and rationale; supersede it with a newer decision rather than editing history.",
    ),
    nt(
        "domain",
        "domains",
        "A domain concept or entity.",
        "State the concept; behaviors and API contracts `implement` it.",
    ),
    nt(
        "policy",
        "policies",
        "A rule the system must obey, hard or soft.",
        "Give a severity; attach it with `constrains`, and verify it with a decision or pipeline.",
    ),
    nt(
        "foundation",
        "foundations",
        "Scaffolding the rest of the work relies on.",
        "Depend on decisions, policies or other foundations only.",
    ),
    nt(
        "design_token",
        "design_tokens",
        "A named design value.",
        "Constrain UI contracts with it.",
    ),
    nt(
        "ui_contract",
        "ui_contracts",
        "What a user interface must offer.",
        "Behaviors `implement` it.",
    ),
    nt(
        "api_contract",
        "api_contracts",
        "What an API must offer.",
        "Implements a domain; behaviors `implement` it.",
    ),
    nt(
        "data_model",
        "data_models",
        "Shape of stored or exchanged data.",
        "Describe stored or exchanged data.",
    ),
    nt(
        "artifact",
        "artifacts",
        "A source file or generated output, pinned by hash.",
        "Name the file or output; nodes that are `derived_from` it pin its hash.",
    ),
    nt(
        "equivalence_contract",
        "equivalence_contracts",
        "When two implementations count as equal.",
        "Verified by a pipeline; behaviors are `verified_by` it.",
    ),
    nt(
        "pipeline",
        "pipelines",
        "A repeatable process that produces or verifies artifacts.",
        "Behaviors and equivalence contracts are `verified_by` it.",
    ),
];

pub const EDGE_TYPES: [EdgeType; 7] = [
    EdgeType {
        name: "contains",
        description: "Grouping: the source holds the target.",
        usage: "Use it to build the hierarchy; it must stay acyclic and carries constraints downward.",
        allowed: &[],
    },
    EdgeType {
        name: "depends_on",
        description: "The source needs the target to be done first.",
        usage: "Use it for build order; it must stay acyclic. Depending on a layer inherits the layer's decisions.",
        allowed: &[],
    },
    EdgeType {
        name: "constrains",
        description: "The source (decision, policy, token) restricts the target.",
        usage: "Point a decision, policy or token at what it restricts; it propagates down `contains`.",
        allowed: &[],
    },
    EdgeType {
        name: "implements",
        description: "A behavior or contract realises the domain or API contract it names.",
        usage: "Use it to tie a behavior or contract to the specification it realises.",
        allowed: &IMPLEMENTS_ALLOWED,
    },
    EdgeType {
        name: "derived_from",
        description: "The source is derived from the target and pins its hash.",
        usage: "Add a pin with the target's hash; a stale pin is reported.",
        allowed: &[],
    },
    EdgeType {
        name: "verified_by",
        description: "A behavior is verified by a pipeline, equivalence contract or policy.",
        usage: "Use it to name what proves the source holds.",
        allowed: &VERIFIED_BY_ALLOWED,
    },
    EdgeType {
        name: "supersedes",
        description: "A newer decision replaces an older one.",
        usage: "Use it on the newer decision; the older one drops out of propagation.",
        allowed: &[],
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

/// Why a node of type `from.1` must not link to one of type `to.1`, as error code and message; ids are `.0`.
/// The one home of the type rules of links: the checker reports them, the editor refuses them.
pub fn forbidden_link(
    from: (&str, &str),
    edge: &str,
    to: (&str, &str),
) -> Option<(&'static str, String)> {
    let pair = (from.1, to.1);
    let code = match edge {
        "implements" if !IMPLEMENTS_ALLOWED.contains(&pair) => "implements_invalid",
        "verified_by" if !VERIFIED_BY_ALLOWED.contains(&pair) => "verified_by_invalid",
        "depends_on" if pair == ("layer", "feature") => "layer_depends_feature",
        "depends_on" if pair.0 == "foundation" && !FOUNDATION_DEPENDS_ALLOWED.contains(&pair.1) => {
            "foundation_depends_invalid"
        }
        _ => return None,
    };
    let verb = match edge {
        "depends_on" => "depend on",
        e => e,
    };
    Some((
        code,
        format!("{} {} must not {verb} {} {}", from.1, from.0, to.1, to.0),
    ))
}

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

    fn doc(name: &str) -> String {
        std::fs::read_to_string(format!("{}/../../docs/{name}", env!("CARGO_MANIFEST_DIR")))
            .unwrap()
    }

    #[test]
    fn docs_mention_every_type() {
        let (nodes, edges) = (doc("node-types.md"), doc("edge-types.md"));
        for t in NODE_TYPES {
            assert!(
                nodes.contains(&format!("`{}`", t.name)),
                "node-types.md: {}",
                t.name
            );
            assert!(
                !t.description.is_empty() && !t.usage.is_empty(),
                "{}",
                t.name
            );
        }
        for e in EDGE_TYPES {
            assert!(
                edges.contains(&format!("`{}`", e.name)),
                "edge-types.md: {}",
                e.name
            );
            assert!(
                !e.description.is_empty() && !e.usage.is_empty(),
                "{}",
                e.name
            );
            for (a, b) in e.allowed {
                assert!(
                    NODE_TYPES.iter().any(|t| t.name == *a)
                        && NODE_TYPES.iter().any(|t| t.name == *b)
                );
            }
        }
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
