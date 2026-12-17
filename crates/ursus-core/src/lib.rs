//! Spec-graph core: model, loader, JSON Schemas, integrity checks, constraint propagation, queries and
//! file edits. Pure logic, no UI. See the repository CLAUDE.md for the map.
pub mod check;
pub mod constraints;
pub mod edit;
pub mod lint;
pub mod model;
pub mod query;
pub mod schema;
pub mod specdir;
pub mod sync;
pub mod validate;
pub mod vocab;

pub use constraints::{
    constrained_by_mask, constraint_edges, effective_constraints, has_constraints_mask,
    propagated_decisions, ConstraintRules, EffectiveConstraint, Origin, PropagatedDecision,
};
pub use model::{Edge, Graph, Node};
pub use query::{constraints_of, reachable, search_text, Direction};
pub use specdir::SpecDir;
