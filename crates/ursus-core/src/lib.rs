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
pub mod validate;

pub use constraints::{
    effective_constraints, propagated_decisions, EffectiveConstraint, Origin, PropagatedDecision,
};
pub use model::{Edge, Graph, Node};
pub use query::{reachable, search_text, Direction};
