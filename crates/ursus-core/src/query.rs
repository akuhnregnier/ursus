//! Graph queries, kept edge-name agnostic: transitive dependency closure (`depends_on` BFS keeping the minimal
//! depth), group subgraph (transitive `contains` closure) and text search. Pinned by `tests/golden/query`.
use crate::constraints::{
    affected_by, binding, effective_constraints, propagated_decisions, Origin,
};
use crate::model::Graph;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::collections::{BTreeMap, BTreeSet, HashMap, VecDeque};

/// Which way to follow edges.
#[derive(Clone, Copy, Debug, Default, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum Direction {
    /// Source to target (e.g. dependencies of a `depends_on` source).
    #[default]
    Out,
    /// Target to source (inverse edges, e.g. dependents).
    In,
    Both,
}

/// Minimal hop count from `start` (0 for `start` itself) over edges whose type is in `types`
/// (empty = all). `None` = unreachable. `max_depth` bounds the search.
pub fn reach_depths(
    g: &Graph,
    start: usize,
    types: &[String],
    dir: Direction,
    max_depth: Option<usize>,
) -> Vec<Option<usize>> {
    let n = g.nodes.len();
    let mut depth = vec![None; n];
    if start >= n {
        return depth;
    }
    let (mut out, mut inc) = (vec![vec![]; n], vec![vec![]; n]);
    for e in g
        .edges
        .iter()
        .filter(|e| types.is_empty() || types.contains(&e.ty))
    {
        out[e.from].push(e.to);
        inc[e.to].push(e.from);
    }
    depth[start] = Some(0);
    let mut q = VecDeque::from([start]);
    while let Some(u) = q.pop_front() {
        let d = depth[u].unwrap();
        if max_depth.is_some_and(|m| d >= m) {
            continue;
        }
        let (a, b): (&[usize], &[usize]) = match dir {
            Direction::Out => (&out[u], &[]),
            Direction::In => (&inc[u], &[]),
            Direction::Both => (&out[u], &inc[u]),
        };
        for &v in a.iter().chain(b) {
            if depth[v].is_none() {
                depth[v] = Some(d + 1);
                q.push_back(v);
            }
        }
    }
    depth
}

/// Nodes reachable from `start` over `types` in direction `dir` (excluding `start`), as
/// `(index, depth)` sorted by depth then id (dependency listing order).
pub fn reachable(
    g: &Graph,
    start: usize,
    types: &[String],
    dir: Direction,
    max_depth: Option<usize>,
) -> Vec<(usize, usize)> {
    let mut v: Vec<(usize, usize)> = reach_depths(g, start, types, dir, max_depth)
        .into_iter()
        .enumerate()
        .filter_map(|(i, d)| d.filter(|_| i != start).map(|d| (i, d)))
        .collect();
    v.sort_by(|a, b| {
        a.1.cmp(&b.1)
            .then_with(|| g.nodes[a.0].id.cmp(&g.nodes[b.0].id))
    });
    v
}

/// Group subgraph: `group` plus its transitive `contains` closure (the group node itself is first). Containment edge type comes from `g.rules.contains`.
pub fn group_subgraph(g: &Graph, group: usize) -> Vec<usize> {
    let c = &g.rules.contains;
    if c.is_empty() {
        return vec![group];
    }
    let mut v: Vec<usize> = reach_depths(g, group, std::slice::from_ref(c), Direction::Out, None)
        .into_iter()
        .enumerate()
        .filter_map(|(i, d)| d.map(|_| i))
        .collect();
    v.sort_unstable();
    v
}

/// A node that [`search`] found, with the terms that it contains.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Match {
    pub node: usize,
    pub terms: Vec<String>,
}

/// The nodes that contain every term, in graph order. When there are none: those that contain some of them, the ones
/// with the most terms first.
pub fn search(g: &Graph, terms: &[String]) -> Vec<Match> {
    let mut found: Vec<Match> = (0..g.nodes.len())
        .map(|node| {
            let has = |t: &&String| search_text(&g.nodes[node], t);
            let terms = terms.iter().filter(has).cloned().collect();
            Match { node, terms }
        })
        .filter(|m| !m.terms.is_empty())
        .collect();
    if found.iter().any(|m| m.terms.len() == terms.len()) {
        found.retain(|m| m.terms.len() == terms.len());
    }
    found.sort_by_key(|m| std::cmp::Reverse(m.terms.len()));
    found
}

/// Search semantics: trimmed, case-insensitive substring over id, title,
/// description, expectation, statement, constraints, verification (every text in it, of structured checks too) and
/// `metadata.{rationale,notes,owner,tags,rejected_alternatives[].{title,reason}}`.
/// An empty query matches nothing.
pub fn search_text(node: &crate::model::Node, query: &str) -> bool {
    let q = query.trim().to_lowercase();
    if q.is_empty() {
        return false;
    }
    fn text(v: &Value) -> String {
        match v {
            Value::String(s) => s.clone(),
            Value::Array(a) => a.iter().map(text).collect::<Vec<_>>().join(" "),
            Value::Object(o) => o.values().map(text).collect::<Vec<_>>().join(" "),
            _ => String::new(),
        }
    }
    let s = |v: Option<&Value>| v.map(text).unwrap_or_default();
    let d = &node.data;
    let mut parts = vec![node.id.clone()];
    for f in [
        "title",
        "description",
        "expectation",
        "statement",
        "constraints",
        "verification",
    ] {
        parts.push(s(d.get(f)));
    }
    if let Some(m) = d.get("metadata").filter(|m| m.is_object()) {
        for f in ["rationale", "notes", "owner", "tags"] {
            parts.push(s(m.get(f)));
        }
        for alt in m
            .get("rejected_alternatives")
            .and_then(|a| a.as_array())
            .into_iter()
            .flatten()
        {
            if alt.is_object() {
                parts.push(format!("{} {}", s(alt.get("title")), s(alt.get("reason"))));
            }
        }
    }
    parts.join(" ").to_lowercase().contains(&q)
}

/// A linked node as listed by [`show`] and [`context`].
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Link {
    pub edge: String,
    pub id: String,
    pub title: String,
}

/// A node with the links out of and into it (each sorted by edge type, then id).
#[derive(Clone, Debug, Serialize)]
pub struct NodeView {
    pub node: Value,
    pub links_out: Vec<Link>,
    pub links_in: Vec<Link>,
}

/// `ursus show`: the node and its neighbours. Panics if `i` is out of range.
pub fn show(g: &Graph, i: usize) -> NodeView {
    let side = |out: bool| {
        let mut v: Vec<Link> = g
            .edges
            .iter()
            .filter(|e| if out { e.from == i } else { e.to == i })
            .map(|e| {
                let n = &g.nodes[if out { e.to } else { e.from }];
                Link {
                    edge: e.ty.clone(),
                    id: n.id.clone(),
                    title: n.label.clone(),
                }
            })
            .collect();
        v.sort_by(|a, b| (&a.edge, &a.id).cmp(&(&b.edge, &b.id)));
        v
    };
    NodeView {
        node: g.nodes[i].data.clone(),
        links_out: side(true),
        links_in: side(false),
    }
}

/// First of `statement`, `expectation`, `description` that is a string, else empty.
pub fn body(n: &crate::model::Node) -> String {
    ["statement", "expectation", "description"]
        .iter()
        .find_map(|k| n.data.get(k).and_then(Value::as_str))
        .unwrap_or("")
        .to_owned()
}

fn strings(node: &Value, field: &str) -> Vec<String> {
    let list = node.get(field).and_then(Value::as_array);
    let texts = list.into_iter().flatten().filter_map(Value::as_str);
    texts.map(str::to_owned).collect()
}

/// One effective constraint of a node. `text` is set for the node's own `constraints[]` strings; otherwise
/// `body` is the constraining node's normative text. `title` is for display only (not serialised).
#[derive(Clone, Debug, Serialize)]
pub struct ConstraintView {
    pub source: String,
    pub text: Option<String>,
    /// `own` (a `constraints[]` string), `direct` (constrainer on the node), `inherited` (via `contains`),
    /// `layer` or `direct+layer`.
    pub origin: &'static str,
    pub inherited: bool,
    pub distance: usize,
    pub via_layers: Vec<String>,
    /// Nearest of `via_layers`.
    pub layer: Option<String>,
    /// Node ids from the source to the node (`[node]` for own text), see `EffectiveConstraint::path`.
    pub path: Vec<String>,
    pub body: Option<String>,
    /// The constraining node's own `constraints[]`, which bind as much as its `body` (empty for own text).
    pub constraints: Vec<String>,
    #[serde(skip)]
    pub title: String,
}

/// The single derivation of a node's effective constraints with origin, layer and source path, as ids and
/// text ready to render (viewers; `context` builds on it). Panics if `i` is out of range.
pub fn constraints_of(g: &Graph, i: usize) -> Vec<ConstraintView> {
    let ids = |v: &[usize]| -> Vec<String> { v.iter().map(|&l| g.nodes[l].id.clone()).collect() };
    effective_constraints(g, i)
        .into_iter()
        .map(|c| ConstraintView {
            source: g.nodes[c.source].id.clone(),
            origin: match (c.text.is_some(), c.origin, c.inherited) {
                (true, _, _) => "own",
                (_, Origin::Layer, _) => "layer",
                (_, Origin::DirectAndLayer, _) => "direct+layer",
                (_, _, true) => "inherited",
                _ => "direct",
            },
            inherited: c.inherited,
            distance: c.distance,
            via_layers: ids(&c.via_layers),
            layer: c.via_layer.map(|l| g.nodes[l].id.clone()),
            path: ids(&c.path),
            body: c.text.is_none().then(|| body(&g.nodes[c.source])),
            constraints: match &c.text {
                Some(_) => vec![],
                None => strings(&g.nodes[c.source].data, "constraints"),
            },
            text: c.text,
            title: g.nodes[c.source].label.clone(),
        })
        .collect()
}

/// A node reached from the subject, `hops` away.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Reached {
    pub id: String,
    pub hops: usize,
    pub title: String,
}

fn reached(g: &Graph, v: impl IntoIterator<Item = (usize, usize)>) -> Vec<Reached> {
    v.into_iter()
        .map(|(j, hops)| Reached {
            id: g.nodes[j].id.clone(),
            hops,
            title: g.nodes[j].label.clone(),
        })
        .collect()
}

/// A node whose text binds the subject.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Rule {
    pub id: String,
    /// `direct`, `inherited`, `layer` or `direct+layer` as in [`ConstraintView`]; `layer-decision` for a
    /// decision that arrives through a layer without constraining anything, `contract` for a rule on something
    /// that the subject implements.
    pub origin: &'static str,
    /// Node ids from the rule to the subject (empty for a `layer-decision`).
    pub path: Vec<String>,
    pub via_layers: Vec<String>,
}

/// What a node says, without what only tools or its authors need (links, verification, rationale, pins).
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Text {
    pub id: String,
    #[serde(rename = "type")]
    pub ty: String,
    pub title: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub severity: Option<String>,
    /// Its `expectation`, `statement` or `description`.
    pub text: String,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    pub constraints: Vec<String>,
    /// Ids of the nodes that replace it.
    #[serde(skip_serializing_if = "Vec::is_empty")]
    pub superseded_by: Vec<String>,
}

/// The [`Text`] of node `i`. Panics if the index is out of range.
pub fn text(g: &Graph, i: usize) -> Text {
    let n = &g.nodes[i];
    let field = |k: &str| n.data.get(k).and_then(Value::as_str).map(str::to_owned);
    let main = ["expectation", "statement", "description"];
    let own = n.data.get("constraints").and_then(Value::as_array);
    let own = own.into_iter().flatten().filter_map(Value::as_str);
    Text {
        id: n.id.clone(),
        ty: n.ty.clone(),
        title: n.label.clone(),
        severity: field("severity"),
        text: main.iter().find_map(|k| field(k)).unwrap_or_default(),
        constraints: own.map(str::to_owned).collect(),
        superseded_by: superseded_by(g, i),
    }
}

/// One requested node of a [`Brief`] and which other nodes matter to it, by id.
#[derive(Clone, Debug, Serialize)]
pub struct Context {
    #[serde(flatten)]
    pub node: Text,
    /// Not asked for, but something asked for depends on it (see [`context`]).
    pub basis: bool,
    pub rules: Vec<Rule>,
    /// Transitive `implements` targets, nearest first.
    pub implements: Vec<Reached>,
    /// Transitive `depends_on` targets, nearest first.
    pub depends_on: Vec<Reached>,
    /// Transitive `contains` ancestors, nearest first.
    pub within: Vec<Reached>,
    /// Direct `contains` members.
    pub contains: Vec<Reached>,
}

/// A group around the requested nodes.
#[derive(Clone, Debug, Serialize)]
pub struct Group {
    #[serde(flatten)]
    pub node: Text,
    /// Direct members of a requested node's parent that are not in the brief: they exist, but are other work.
    pub others: Vec<Reached>,
}

/// Everything needed to implement the requested nodes (`ursus context`), each node's text exactly once.
#[derive(Clone, Debug, Serialize)]
pub struct Brief {
    pub nodes: Vec<Context>,
    /// Rules that bind all of several `nodes` (except a rule itself); each node's `rules` has them as well.
    pub shared: Vec<String>,
    /// What the nodes must satisfy: rules, `implements` targets, and what these implement.
    pub binding: Vec<Text>,
    /// What the nodes build on: direct `depends_on` targets with the contracts they fulfil, and direct
    /// `depends_on` targets of the contracts in `binding` that a node implements.
    pub relied: Vec<Text>,
    pub groups: Vec<Group>,
    /// Nodes that the text above names or that are linked a step further, whose own text is not included.
    pub named: Vec<Reached>,
}

impl Brief {
    /// Splits [`Brief::binding`] into the rules on the nodes and the rest: contracts, and what rules lead to.
    pub fn rules_and_contracts(&self) -> (Vec<&Text>, Vec<&Text>) {
        let is_rule = |t: &&Text| {
            let on = |c: &Context| c.rules.iter().any(|r| r.id == t.id);
            let contract = |c: &Context| c.implements.iter().any(|r| r.id == t.id);
            self.nodes.iter().any(on) && !self.nodes.iter().any(contract)
        };
        self.binding.iter().partition(is_rule)
    }
}

/// One entry of [`checks`].
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Check {
    /// The command, in its directory if it names one, or what to look at (`by_hand`), or the check as compact JSON
    /// when it is more than that.
    pub run: String,
    /// Whether there is nothing to run: somebody has to look.
    pub by_hand: bool,
    /// Whether a requested node has it, not only a rule or contract that binds them.
    pub own: bool,
    /// Nodes whose `verification` has it.
    pub nodes: Vec<String>,
    /// What it must prove for the requested nodes.
    pub asserts: Vec<String>,
}

/// What proves the nodes `asked`: their own `verification`, then that of what binds them, each check once. In both
/// parts commands that begin alike stand together: those can often be run in one call.
/// Panics if an index is out of range.
pub fn checks(g: &Graph, asked: &[usize]) -> Vec<Check> {
    let mut out = own_checks(g, asked);
    let binding = context(g, asked, false).binding;
    for i in binding.iter().filter_map(|b| g.index_of(&b.id)) {
        add_checks(g, i, false, &mut out);
    }
    let (own, rules): (Vec<_>, Vec<_>) = out.into_iter().partition(|c| c.own);
    [alike_together(own, 0), alike_together(rules, 0)].concat()
}

/// The words and signs of a command: `a/b.py::c -k d` is `a/b.py`, `::`, `c`, `-k`, `d`. Says nothing about any tool.
fn tokens(run: &str) -> Vec<&str> {
    let kind = |c: char| match c {
        c if c.is_whitespace() => 0,
        c if c.is_alphanumeric() || "_-./@".contains(c) => 1,
        _ => 2,
    };
    let mut out = vec![];
    let mut start = 0;
    for (i, c) in run.char_indices() {
        let next = i + c.len_utf8();
        if run[next..].chars().next().map(kind) != Some(kind(c)) {
            if kind(c) != 0 {
                out.push(&run[start..next]);
            }
            start = next;
        }
    }
    out
}

/// Checks that share their first `depth` tokens, reordered so that the more two have in common, the closer they are;
/// apart from that in the order they had.
fn alike_together(checks: Vec<Check>, depth: usize) -> Vec<Check> {
    if checks.len() < 3 {
        return checks;
    }
    let mut groups: Vec<(Option<String>, Vec<Check>)> = vec![];
    for c in checks {
        let token = tokens(&c.run).get(depth).map(|t| t.to_string());
        match groups
            .iter_mut()
            .find(|(t, _)| *t == token && token.is_some())
        {
            Some((_, group)) => group.push(c),
            None => groups.push((token, vec![c])),
        }
    }
    let parts = groups.into_iter();
    parts
        .flat_map(|(_, group)| alike_together(group, depth + 1))
        .collect()
}

/// How many of the commands begin with the same two words as at least two others.
pub fn begin_alike(checks: &[Check]) -> usize {
    let commands = checks.iter().filter(|c| !c.by_hand);
    let mut count: HashMap<Vec<&str>, usize> = HashMap::new();
    for c in commands {
        let first: Vec<_> = tokens(&c.run).into_iter().take(2).collect();
        *count.entry(first).or_default() += 1;
    }
    count.into_values().filter(|&n| n > 2).sum()
}

/// The `verification` of the nodes `asked` alone, each check once. Panics if an index is out of range.
pub fn own_checks(g: &Graph, asked: &[usize]) -> Vec<Check> {
    let mut out = vec![];
    asked.iter().for_each(|&i| add_checks(g, i, true, &mut out));
    out
}

fn add_checks(g: &Graph, i: usize, own: bool, out: &mut Vec<Check>) {
    let entries = g.nodes[i].data.get("verification");
    for entry in entries.and_then(Value::as_array).into_iter().flatten() {
        let run = crate::edit::run_of(entry);
        let k = out.iter().position(|c| c.run == run).unwrap_or_else(|| {
            out.push(Check {
                run,
                by_hand: crate::edit::by_hand(entry).is_some(),
                own,
                nodes: vec![],
                asserts: vec![],
            });
            out.len() - 1
        });
        if !out[k].nodes.contains(&g.nodes[i].id) {
            out[k].nodes.push(g.nodes[i].id.clone());
        }
        if own {
            let asserts = entry.get("asserts").and_then(Value::as_array);
            let new = asserts.into_iter().flatten().filter_map(Value::as_str);
            for a in new {
                if !out[k].asserts.iter().any(|b| b == a) {
                    out[k].asserts.push(a.to_owned());
                }
            }
        }
    }
}

/// A rule that is linked to single features and not to the product.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct FeatureRule {
    pub id: String,
    #[serde(rename = "type")]
    pub ty: String,
    pub title: String,
    /// The features that it `constrains` itself.
    pub features: Vec<String>,
    /// How many features the graph has besides the product.
    pub of: usize,
}

impl FeatureRule {
    /// Linked one by one to several features and at least half of all: it may be a rule for the product, which the
    /// next feature will miss.
    pub fn piecemeal(&self) -> bool {
        self.features.len() > 1 && 2 * self.features.len() >= self.of
    }
}

/// The rules that `constrains` single features but not the feature `root`. Replaced ones are left out.
pub fn feature_rules(g: &Graph, root: &str) -> Vec<FeatureRule> {
    let is_part = |i: usize| g.nodes[i].ty == "feature" && g.nodes[i].id != root;
    let of = (0..g.nodes.len()).filter(|&i| is_part(i)).count();
    let mut out = vec![];
    for (i, n) in g.nodes.iter().enumerate() {
        let to = g
            .edges
            .iter()
            .filter(|e| e.from == i && e.ty == "constrains");
        let to: Vec<usize> = to.map(|e| e.to).collect();
        let features: Vec<String> = to
            .iter()
            .filter(|&&t| is_part(t))
            .map(|&t| g.nodes[t].id.clone())
            .collect();
        let everywhere = to.iter().any(|&t| g.nodes[t].id == root);
        if !features.is_empty() && !everywhere && superseded_by(g, i).is_empty() {
            out.push(FeatureRule {
                id: n.id.clone(),
                ty: n.ty.clone(),
                title: n.label.clone(),
                features,
                of,
            });
        }
    }
    out
}

/// A rule in an [`Outline`].
#[derive(Clone, Debug, Serialize)]
pub struct OutlineRule {
    #[serde(flatten)]
    pub rule: Text,
    /// The nodes of the outline that it binds, in their order there.
    pub binds: Vec<String>,
}

#[derive(Clone, Debug, Serialize)]
pub struct OutlineNode {
    pub id: String,
    #[serde(rename = "type")]
    pub ty: String,
    pub title: String,
    /// Links from the requested node to this one along `contains`, on the way it was first found.
    pub depth: usize,
    pub superseded_by: Vec<String>,
}

/// What is in some groups and which rules bind there (`ursus context --outline`).
#[derive(Clone, Debug, Serialize)]
pub struct Outline {
    /// Each group is followed by what it contains.
    pub nodes: Vec<OutlineNode>,
    pub rules: Vec<OutlineRule>,
}

/// Where an outline of the whole graph starts: at `root`, else at every node that no group contains.
pub fn tops(g: &Graph, root: Option<&str>) -> Vec<usize> {
    if let Some(r) = root.and_then(|r| g.index_of(r)) {
        return vec![r];
    }
    let held: Vec<usize> = g
        .edges
        .iter()
        .filter(|e| e.ty == "contains")
        .map(|e| e.to)
        .collect();
    (0..g.nodes.len()).filter(|i| !held.contains(i)).collect()
}

/// The outline of the nodes `asked` and everything they contain. Panics if an index is out of range.
pub fn outline(g: &Graph, asked: &[usize]) -> Outline {
    let mut order: Vec<(usize, usize)> = vec![];
    let mut seen = vec![false; g.nodes.len()];
    let mut stack: Vec<(usize, usize)> = asked.iter().rev().map(|&i| (i, 0)).collect();
    while let Some((i, depth)) = stack.pop() {
        if std::mem::replace(&mut seen[i], true) {
            continue;
        }
        order.push((i, depth));
        let members = reachable(g, i, &["contains".into()], Direction::Out, Some(1));
        stack.extend(members.iter().rev().map(|&(j, _)| (j, depth + 1)));
    }
    let rules = rules_over(g, order.iter().map(|o| o.0));
    let node = |&(i, depth): &(usize, usize)| OutlineNode {
        id: g.nodes[i].id.clone(),
        ty: g.nodes[i].ty.clone(),
        title: g.nodes[i].label.clone(),
        depth,
        superseded_by: superseded_by(g, i),
    };
    Outline {
        nodes: order.iter().map(node).collect(),
        rules,
    }
}

/// The rules that bind any of `nodes`, each with those it binds.
fn rules_over(g: &Graph, nodes: impl Iterator<Item = usize>) -> Vec<OutlineRule> {
    let mut rules: Vec<OutlineRule> = vec![];
    for i in nodes {
        for r in rules_of(g, i) {
            let id = g.nodes[i].id.clone();
            match rules.iter_mut().find(|x| x.rule.id == r.id) {
                Some(known) => known.binds.push(id),
                None => rules.push(OutlineRule {
                    rule: text(g, g.index_of(&r.id).expect("id taken from the graph")),
                    binds: vec![id],
                }),
            }
        }
    }
    rules
}

/// Which rules reach some nodes and which do not (`ursus context --titles`).
#[derive(Clone, Debug, Serialize)]
pub struct Reach {
    pub nodes: Vec<String>,
    /// Rules that bind any of `nodes`.
    pub rules: Vec<ReachRule>,
    /// Rules that bind other nodes of the graph but none of `nodes`, and are neither one of them nor replaced.
    pub elsewhere: Vec<Text>,
    /// Those of both lists that are [`FeatureRule::piecemeal`].
    pub piecemeal: Vec<FeatureRule>,
}

/// A rule with the nodes it binds, and those it does not. Rules that it does not bind are not mentioned: that is usual.
#[derive(Clone, Debug, Serialize)]
pub struct ReachRule {
    pub rule: Text,
    pub binds: Vec<String>,
    pub misses: Vec<String>,
}

/// `root`: the graph's product feature, if it has one. Panics if an index is out of range.
pub fn reach(g: &Graph, asked: &[usize], root: Option<&str>) -> Reach {
    let nodes: Vec<String> = asked.iter().map(|&i| g.nodes[i].id.clone()).collect();
    let rules = rules_over(g, asked.iter().copied());
    let all = rules_over(g, 0..g.nodes.len());
    let others = nodes
        .iter()
        .filter(|id| !all.iter().any(|r| r.rule.id == **id));
    let with_misses = |r: OutlineRule| ReachRule {
        misses: others
            .clone()
            .filter(|id| !r.binds.contains(id))
            .cloned()
            .collect(),
        rule: r.rule,
        binds: r.binds,
    };
    let elsewhere = all.iter().map(|r| &r.rule).filter(|t| {
        !nodes.contains(&t.id)
            && t.superseded_by.is_empty()
            && !rules.iter().any(|r| r.rule.id == t.id)
    });
    let elsewhere: Vec<Text> = elsewhere.cloned().collect();
    let mut piecemeal = root.map_or(vec![], |r| feature_rules(g, r));
    piecemeal.retain(|p| {
        let listed = rules.iter().map(|r| &r.rule).chain(&elsewhere);
        p.piecemeal() && listed.into_iter().any(|t| t.id == p.id)
    });
    Reach {
        elsewhere,
        piecemeal,
        rules: rules.into_iter().map(with_misses).collect(),
        nodes,
    }
}

/// The nodes whose text binds node `i`: its effective constraints, then the decisions its layers bring.
fn rules_of(g: &Graph, i: usize) -> Vec<Rule> {
    let mut rules: Vec<Rule> = constraints_of(g, i)
        .into_iter()
        .filter(|c| c.text.is_none() && c.source != g.nodes[i].id)
        .map(|c| Rule {
            id: c.source,
            origin: c.origin,
            path: c.path,
            via_layers: c.via_layers,
        })
        .collect();
    for d in propagated_decisions(g, i) {
        let id = &g.nodes[d.decision].id;
        if d.decision != i && !rules.iter().any(|r| r.id == *id) {
            let layers = d.via_layers.iter().map(|&l| g.nodes[l].id.clone());
            rules.push(Rule {
                id: id.clone(),
                origin: "layer-decision",
                path: vec![],
                via_layers: layers.collect(),
            });
        }
    }
    rules
}

/// [`rules_of`] node `i` and, with origin `contract`, of the `contracts` it implements: it cannot fulfil a
/// contract and break a rule on it.
fn rules_with_contracts(g: &Graph, i: usize, contracts: &[(usize, usize)]) -> Vec<Rule> {
    let mut rules = rules_of(g, i);
    for &(c, _) in contracts {
        for mut r in rules_of(g, c) {
            let j = g.index_of(&r.id).expect("id taken from the graph");
            let replaced = superseded_by(g, j)
                .iter()
                .any(|s| rules.iter().any(|x| x.id == *s));
            let known =
                j == i || contracts.iter().any(|x| x.0 == j) || rules.iter().any(|x| x.id == r.id);
            if !known && !replaced {
                r.origin = "contract";
                r.path.push(g.nodes[i].id.clone());
                rules.push(r);
            }
        }
    }
    rules
}

/// The rules that bind each of `nodes`, when there are several.
fn shared_rules(nodes: &[Context]) -> Vec<String> {
    let mut out: Vec<String> = vec![];
    for r in nodes.iter().flat_map(|c| &c.rules) {
        let on_each = nodes
            .iter()
            .all(|c| c.node.id == r.id || c.rules.iter().any(|x| x.id == r.id));
        if nodes.len() > 1 && on_each && !out.contains(&r.id) {
            out.push(r.id.clone());
        }
    }
    out
}

/// Ids of the nodes that directly `supersedes` node `i`.
pub fn superseded_by(g: &Graph, i: usize) -> Vec<String> {
    let by = |e: &&crate::model::Edge| e.to == i && e.ty == g.rules.supersedes;
    let found = g.edges.iter().filter(by);
    found.map(|e| g.nodes[e.from].id.clone()).collect()
}

/// The requested nodes, each with its transitive `contains` closure when `subtree` is set, in graph order per
/// requested node and without duplicates.
pub fn select(g: &Graph, ids: &[usize], subtree: bool) -> Vec<usize> {
    let mut out = Vec::new();
    for &i in ids {
        let v = if subtree {
            group_subgraph(g, i)
        } else {
            vec![i]
        };
        for j in v {
            if !out.contains(&j) {
                out.push(j);
            }
        }
    }
    out
}

/// `ursus context`: the brief for implementing the nodes `asked`. With `basis`, everything they transitively
/// depend on is treated like them (full text, own rules and contracts), for code that does not have it yet.
/// Panics if an index is out of range.
pub fn context(g: &Graph, asked: &[usize], basis: bool) -> Brief {
    let at = |id: &str| g.index_of(id).expect("id taken from the graph");
    let follow = |i, edge: &str, dir| reachable(g, i, &[edge.to_owned()], dir, None);
    let members = |i| reachable(g, i, &["contains".into()], Direction::Out, Some(1));
    let mut wanted = asked.to_vec();
    if basis {
        for &i in asked {
            for (j, _) in follow(i, "depends_on", Direction::Out) {
                if !wanted.contains(&j) {
                    wanted.push(j);
                }
            }
        }
    }
    let wanted = wanted.as_slice();
    let nodes: Vec<Context> = wanted
        .iter()
        .map(|&i| {
            let contracts = follow(i, "implements", Direction::Out);
            Context {
                node: text(g, i),
                basis: !asked.contains(&i),
                rules: rules_with_contracts(g, i, &contracts),
                implements: reached(g, contracts),
                depends_on: reached(g, follow(i, "depends_on", Direction::Out)),
                within: reached(g, follow(i, "contains", Direction::In)),
                contains: reached(g, members(i)),
            }
        })
        .collect();

    let push = |v: &mut Vec<usize>, j: usize| {
        if !wanted.contains(&j) && !v.contains(&j) {
            v.push(j);
        }
    };
    let next = |i: usize, edge: &str| -> Vec<usize> {
        let found = reachable(g, i, &[edge.to_owned()], Direction::Out, Some(1));
        found.into_iter().map(|x| x.0).collect()
    };
    let (mut binding, mut relied, mut around) = (vec![], vec![], vec![]);
    for c in &nodes {
        c.rules.iter().for_each(|r| push(&mut binding, at(&r.id)));
        for r in &c.implements {
            push(&mut binding, at(&r.id));
        }
        c.within.iter().for_each(|r| push(&mut around, at(&r.id)));
    }
    let mut k = 0;
    while k < binding.len() {
        // a rule that is itself a contract, with what that means; and a replaced rule whose successor does not
        // reach the node itself, with the successor
        for j in next(binding[k], "implements") {
            push(&mut binding, j);
        }
        for id in superseded_by(g, binding[k]) {
            push(&mut binding, at(&id));
        }
        k += 1;
    }
    for c in &nodes {
        for r in c.depends_on.iter().filter(|r| r.hops == 1) {
            push(&mut relied, at(&r.id));
            for (j, _) in follow(at(&r.id), "implements", Direction::Out) {
                push(&mut relied, j);
            }
        }
        for r in &c.implements {
            for j in next(at(&r.id), "depends_on") {
                push(&mut relied, j);
            }
        }
    }
    relied.retain(|j| !binding.contains(j));
    around.retain(|j| !binding.contains(j) && !relied.contains(j));
    let parents: Vec<&str> = nodes
        .iter()
        .flat_map(|c| &c.within)
        .filter(|r| r.hops == 1)
        .map(|r| r.id.as_str())
        .collect();
    let groups: Vec<Group> = around
        .iter()
        .map(|&j| {
            let mut others = members(j);
            others.retain(|(k, _)| {
                let seen = [wanted, &binding, &relied, &around];
                parents.contains(&g.nodes[j].id.as_str()) && !seen.iter().any(|v| v.contains(k))
            });
            Group {
                node: text(g, j),
                others: reached(g, others),
            }
        })
        .collect();

    // everything one step further that is not above is at least named
    let printed: Vec<usize> = [wanted, &binding, &relied, &around].concat();
    let mut named: Vec<(usize, usize)> = vec![];
    let mut name = |j: usize| {
        if !printed.contains(&j) && !named.iter().any(|x| x.0 == j) {
            named.push((j, 0));
        }
    };
    for &i in &printed {
        named_nodes(g, &printed_fields(&g.nodes[i].data))
            .into_iter()
            .for_each(&mut name);
    }
    for c in &nodes {
        c.depends_on.iter().for_each(|r| name(at(&r.id)));
    }
    for &i in wanted {
        let further = ["verified_by", "derived_from"];
        further.iter().flat_map(|e| next(i, e)).for_each(&mut name);
    }
    for &i in binding.iter().chain(&relied) {
        next(i, "depends_on").into_iter().for_each(&mut name);
    }
    let texts = |v: &[usize]| v.iter().map(|&j| text(g, j)).collect();
    Brief {
        shared: shared_rules(&nodes),
        nodes,
        binding: texts(&binding),
        relied: texts(&relied),
        groups,
        named: reached(g, named),
    }
}

/// A node without the fields that [`Text`] leaves out, so that an id only named there counts as not named.
fn printed_fields(node: &Value) -> Value {
    let mut n = node.clone();
    if let Some(o) = n.as_object_mut() {
        o.retain(|k, _| {
            let shown = [
                "title",
                "expectation",
                "statement",
                "description",
                "constraints",
            ];
            k == "id" || shown.contains(&k.as_str())
        });
    }
    n
}

/// Calls `f` with each id-like word (letters, digits and `-`) in the text fields of `node`, and the field.
/// Its own id, type and links are not text.
fn text_words(node: &Value, mut f: impl FnMut(&str, &str)) {
    fn walk(v: &Value, f: &mut impl FnMut(&str)) {
        match v {
            Value::String(s) => s
                .split(|c: char| !c.is_ascii_alphanumeric() && c != '-')
                .for_each(|w| f(w.trim_matches('-'))),
            Value::Array(a) => a.iter().for_each(|x| walk(x, f)),
            Value::Object(o) => o.values().for_each(|x| walk(x, f)),
            _ => {}
        }
    }
    let skip = ["$schema", "id", "type", "links", "pins"];
    for (k, v) in node.as_object().into_iter().flatten() {
        if !skip.contains(&k.as_str()) {
            walk(v, &mut |w| f(k, w));
        }
    }
}

/// Nodes whose id stands in the text of `node`. Only ids with a `-` count: a plain capitalised word is too
/// often just a word.
fn named_nodes(g: &Graph, node: &Value) -> Vec<usize> {
    let mut out = vec![];
    text_words(node, |_, w| {
        out.extend(w.contains('-').then(|| g.index_of(w)).flatten());
    });
    out
}

/// Where text names `id` (which need not exist any more), as `(node id, field)`: what to reread after a node was
/// removed or renamed.
pub fn mentions(g: &Graph, id: &str) -> Vec<(String, String)> {
    let mut out: Vec<(String, String)> = vec![];
    for n in &g.nodes {
        text_words(&n.data, |field, w| {
            let hit = (n.id.clone(), field.to_owned());
            if w == id && !out.contains(&hit) {
                out.push(hit);
            }
        });
    }
    out
}

/// Nodes whose spec changes when node `X` changes (`ursus affected`).
#[derive(Clone, Debug, Serialize)]
pub struct Affected {
    /// `X` is an effective constraint on these (direct, inherited via `contains`, or layer), nearest first; `hops` = constraint distance.
    pub constrained: Vec<Reached>,
    /// `X` is a decision propagated to these through layers, nearest first; `hops` = layer distance.
    pub decided: Vec<Reached>,
    /// Transitive `implements` sources of `X` (what realises a contract or domain), nearest first.
    pub implementers: Vec<Reached>,
    /// Transitive `depends_on` dependents of `X`, nearest first; `hops` = dependency depth.
    pub dependents: Vec<Reached>,
}

/// What must be revisited after a change to the nodes `ids`: each reached node once per list with its smallest
/// distance, without `ids` themselves. Panics if an index is out of range.
pub fn affected(g: &Graph, ids: &[usize]) -> Affected {
    let merge = |lists: Vec<Vec<(usize, usize)>>| {
        let mut v: Vec<(usize, usize)> = vec![];
        for (j, d) in lists.into_iter().flatten().filter(|x| !ids.contains(&x.0)) {
            match v.iter_mut().find(|x| x.0 == j) {
                Some(x) => x.1 = x.1.min(d),
                None => v.push((j, d)),
            }
        }
        v.sort_by_key(|x| x.1);
        reached(g, v)
    };
    let (constrained, decided) = ids.iter().map(|&i| affected_by(g, i)).unzip();
    let into = |edge: &str| {
        let one = |&i: &usize| reachable(g, i, &[edge.to_owned()], Direction::In, None);
        merge(ids.iter().map(one).collect())
    };
    Affected {
        constrained: merge(constrained),
        decided: merge(decided),
        implementers: into("implements"),
        dependents: into("depends_on"),
    }
}

/// What a set of graph edits reaches (`ursus affected --since`), see [`since`].
#[derive(Clone, Debug, Default, Serialize)]
pub struct Since {
    /// Nodes that are new or whose normative text differs.
    pub changed: Vec<String>,
    /// Nodes that differ, but not in what they say (verification, title, metadata, links).
    pub minor: Vec<String>,
    pub removed: Vec<String>,
    /// Untouched nodes that implement or depend on a changed or removed one, with those nodes.
    pub built_on: Vec<Via>,
    /// Rules that say something else than before, or that bind other nodes than before.
    pub rules: Vec<RuleChange>,
}

/// A node and the changed nodes it is built on.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Via {
    pub id: String,
    pub title: String,
    pub nodes: Vec<String>,
}

/// A rule whose text or reach differs, with nodes that were not edited themselves.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct RuleChange {
    pub id: String,
    pub title: String,
    /// The rule is new, gone or says something else, so `binds` lists all it binds; else only what it did not
    /// bind before.
    pub changed: bool,
    pub binds: Vec<String>,
    /// Nodes it bound before and does not bind any more.
    pub released: Vec<String>,
    /// If `changed`: the rules that say the same as before and bind a node that this one binds now. Two rules on one
    /// node can contradict each other.
    pub meets: Vec<MetRule>,
}

/// A rule by its title.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct MetRule {
    pub id: String,
    pub title: String,
}

/// Compare the graph `old` with `new` and list the nodes the edits reach that were not edited themselves.
pub fn since(old: &Graph, new: &Graph) -> Since {
    // `$schema` and key order never matter; the rest is compared as text to others and as the whole node
    let says = |n: &Value| {
        let part = |k: &str| n.get(k).cloned().unwrap_or(Value::Null);
        let text = ["type", "statement", "expectation", "description"].map(part);
        (text, ["constraints", "severity", "category"].map(part))
    };
    let whole = |n: &Value| {
        let mut n = n.clone();
        n.as_object_mut().map(|o| o.shift_remove("$schema"));
        n
    };
    let mut out = Since::default();
    let mut edited: BTreeSet<&str> = BTreeSet::new();
    let mut sources: Vec<(&Graph, usize)> = vec![];
    for (i, n) in new.nodes.iter().enumerate() {
        let before = old.index_of(&n.id);
        let same = |f: &dyn Fn(&Value, &Value) -> bool| {
            before.is_some_and(|b| f(&old.nodes[b].data, &n.data))
        };
        if same(&|a, b| whole(a) == whole(b)) {
            continue;
        }
        edited.insert(&n.id);
        if same(&|a, b| says(a) == says(b)) {
            out.minor.push(n.id.clone());
            continue;
        }
        out.changed.push(n.id.clone());
        // what was built on the old version matters too
        sources.extend(before.map(|b| (old, b)));
        sources.push((new, i));
    }
    for (i, n) in old.nodes.iter().enumerate() {
        if new.index_of(&n.id).is_none() {
            edited.insert(&n.id);
            out.removed.push(n.id.clone());
            sources.push((old, i));
        }
    }
    for (g, i) in sources {
        let (a, by) = (affected(g, &[i]), &g.nodes[i].id);
        let reached = a.implementers.into_iter().chain(a.dependents);
        for r in reached.filter(|r| !edited.contains(r.id.as_str())) {
            match out.built_on.iter_mut().find(|v| v.id == r.id) {
                Some(v) if v.nodes.contains(by) => {}
                Some(v) => v.nodes.push(by.clone()),
                None => out.built_on.push(Via {
                    id: r.id,
                    title: r.title,
                    nodes: vec![by.clone()],
                }),
            }
        }
    }
    // rule -> unedited nodes it binds, in node order; any link can change this, not only the rule's own
    let bound = |g: &Graph| {
        let mut m: HashMap<String, Vec<String>> = HashMap::new();
        for (n, by) in g.nodes.iter().zip(binding(g)) {
            if !edited.contains(n.id.as_str()) {
                for r in by.into_iter().filter(|&r| g.nodes[r].id != n.id) {
                    let list = m.entry(g.nodes[r].id.clone()).or_default();
                    list.push(n.id.clone());
                }
            }
        }
        m
    };
    let (was, now) = (bound(old), bound(new));
    let binding_now = binding(new);
    let meets = |id: &str| -> Vec<MetRule> {
        let Some(rule) = new.index_of(id) else {
            return vec![];
        };
        let shared = binding_now.iter().filter(|by| by.contains(&rule));
        let met: BTreeSet<usize> = shared.flatten().copied().collect();
        met.into_iter()
            .map(|r| &new.nodes[r])
            .filter(|n| !out.changed.contains(&n.id))
            .map(|n| MetRule {
                id: n.id.clone(),
                title: n.label.clone(),
            })
            .collect()
    };
    let mut rules = vec![];
    let gone = old.nodes.iter().filter(|n| new.index_of(&n.id).is_none());
    for n in new.nodes.iter().chain(gone) {
        let changed = out.changed.contains(&n.id) || out.removed.contains(&n.id);
        let of = |m: &HashMap<String, Vec<String>>| m.get(&n.id).cloned().unwrap_or_default();
        let (before, mut binds) = (of(&was), of(&now));
        let mut released = before.clone();
        released.retain(|x| !binds.contains(x));
        if !changed {
            binds.retain(|x| !before.contains(x));
        }
        if !(binds.is_empty() && released.is_empty()) {
            rules.push(RuleChange {
                id: n.id.clone(),
                title: n.label.clone(),
                changed,
                binds,
                released,
                meets: if changed { meets(&n.id) } else { vec![] },
            });
        }
    }
    out.rules = rules;
    out
}

/// Counts for `ursus stats`.
#[derive(Clone, Debug, Serialize, PartialEq, Eq)]
pub struct Stats {
    pub nodes: usize,
    pub edges: usize,
    pub dangling: usize,
    pub node_types: BTreeMap<String, usize>,
    pub edge_types: BTreeMap<String, usize>,
}

pub fn stats(g: &Graph) -> Stats {
    let count = |keys: Vec<&String>| {
        let mut m = BTreeMap::new();
        for k in keys {
            *m.entry(k.clone()).or_insert(0usize) += 1;
        }
        m
    };
    Stats {
        nodes: g.nodes.len(),
        edges: g.edges.len(),
        dangling: g.dangling.len(),
        node_types: count(g.nodes.iter().map(|n| &n.ty).collect()),
        edge_types: count(g.edges.iter().map(|e| &e.ty).collect()),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn build(nodes: &[Value]) -> Graph {
        let refs: Vec<Value> = nodes.iter().map(|n| json!({"id": n["id"]})).collect();
        let map: serde_json::Map<String, Value> = nodes
            .iter()
            .map(|n| (n["id"].as_str().unwrap().to_owned(), n.clone()))
            .collect();
        Graph::from_bundle(&json!({"graph": {"nodes": refs}, "nodes": map})).unwrap()
    }

    fn graph() -> Graph {
        build(&[
            json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B"]}}),
            json!({"id": "B", "type": "behavior", "title": "Beh", "expectation": "does the thing", "links": {"depends_on": ["D"], "constrains": ["Z"]}}),
            json!({"id": "D", "type": "domain", "title": "Dom", "statement": "a domain"}),
        ])
    }

    /// Two behaviors of one feature under a shared policy; `B-1` implements a contract that implements a domain.
    fn unit() -> Graph {
        build(&[
            json!({"id": "F", "type": "feature", "title": "Feat", "description": "scope note", "links": {"contains": ["B-1", "B-2", "B-3", "POL-1"]}}),
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "see DOM-FAR", "links": {"implements": ["API-1"], "depends_on": ["B-3"]}}),
            json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two", "links": {"depends_on": ["POL-1"]}}),
            json!({"id": "B-3", "type": "behavior", "title": "Three", "expectation": "three", "constraints": ["rely on me"], "verification": [{"command": "run three", "asserts": ["Third comes last"]}]}),
            json!({"id": "B-4", "type": "behavior", "title": "Four", "expectation": "four", "links": {"depends_on": ["F"]}}),
            json!({"id": "POL-1", "type": "policy", "title": "Pol", "statement": "be nice", "constraints": ["really"], "verification": ["run pol"], "links": {"constrains": ["F"]}}),
            json!({"id": "API-1", "type": "api_contract", "title": "Api", "statement": "api", "links": {"implements": ["DOM-1"]}}),
            json!({"id": "DOM-1", "type": "domain", "title": "Dom", "statement": "dom"}),
            json!({"id": "DOM-FAR", "type": "domain", "title": "Far", "statement": "far"}),
        ])
    }

    fn at(g: &Graph, ids: &[&str]) -> Vec<usize> {
        ids.iter().map(|i| g.index_of(i).unwrap()).collect()
    }
    fn names(v: &[Reached]) -> Vec<&str> {
        v.iter().map(|r| r.id.as_str()).collect()
    }
    fn ids(v: &[Text]) -> Vec<&str> {
        v.iter().map(|n| n.id.as_str()).collect()
    }

    #[test]
    fn show_lists_sorted_links_both_ways() {
        let g = graph();
        let v = show(&g, g.index_of("B").unwrap());
        assert_eq!(v.links_out.len(), 1);
        assert_eq!(v.links_out[0].id, "D");
        assert_eq!(v.links_in[0].edge, "contains");
        assert_eq!(v.links_in[0].title, "Feat");
    }

    #[test]
    fn context_carries_everything_that_binds_a_node() {
        let g = unit();
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(c.nodes[0].rules.len(), 1);
        assert_eq!(
            (c.nodes[0].rules[0].id.as_str(), c.nodes[0].rules[0].origin),
            ("POL-1", "inherited")
        );
        assert_eq!(names(&c.nodes[0].implements), ["API-1", "DOM-1"]);
        assert_eq!(names(&c.nodes[0].depends_on), ["B-3"]);
        assert_eq!(ids(&c.binding), ["POL-1", "API-1", "DOM-1"]);
        assert_eq!(ids(&c.relied), ["B-3"]);
        assert_eq!(c.binding[0].constraints, ["really"]);
        assert_eq!(c.relied[0].constraints, ["rely on me"]);
        assert_eq!(c.groups[0].node.text, "scope note");
        assert_eq!(names(&c.groups[0].others), ["B-2"]);
        assert_eq!(names(&c.named), ["DOM-FAR"]);
    }

    #[test]
    fn context_of_several_nodes_prints_each_node_once() {
        let g = unit();
        let c = context(&g, &at(&g, &["B-1", "B-2", "B-3"]), false);
        assert_eq!(c.nodes.len(), 3);
        assert!(c.groups[0].others.is_empty());
        // POL-1 binds and is a dependency of B-2: once, as a rule
        assert_eq!(ids(&c.binding), ["POL-1", "API-1", "DOM-1"]);
        assert!(c.relied.is_empty());
        // the policy sits in the feature it constrains: it is no rule for itself
        assert!(context(&g, &at(&g, &["POL-1"]), false).nodes[0]
            .rules
            .is_empty());
    }

    #[test]
    fn context_names_a_sibling_the_text_relies_on() {
        let mut nodes: Vec<Value> = unit().nodes.iter().map(|n| n.data.clone()).collect();
        nodes[1]["expectation"] = json!("after B-2, see DOM-FAR");
        let g = build(&nodes);
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(names(&c.named), ["B-2", "DOM-FAR"]);
        assert_eq!(names(&c.groups[0].others), ["B-2"]);
    }

    #[test]
    fn context_with_basis_gives_dependencies_in_full_with_their_contracts() {
        let g = build(&[
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one", "links": {"depends_on": ["B-2"]}}),
            json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two", "verification": [{"command": "run two"}], "links": {"depends_on": ["B-3"], "implements": ["DOM-1"]}}),
            json!({"id": "B-3", "type": "behavior", "title": "Three", "expectation": "three"}),
            json!({"id": "DOM-1", "type": "domain", "title": "Dom", "statement": "dom"}),
        ]);
        let c = context(&g, &at(&g, &["B-1"]), true);
        let got: Vec<_> = c
            .nodes
            .iter()
            .map(|n| (n.node.id.as_str(), n.basis))
            .collect();
        assert_eq!(got, [("B-1", false), ("B-2", true), ("B-3", true)]);
        assert_eq!(ids(&c.binding), ["DOM-1"]);
        // without it: the direct dependency with the contract it fulfils, and the farther one by name
        let short = context(&g, &at(&g, &["B-1"]), false);
        assert!(short.binding.is_empty());
        assert_eq!(ids(&short.relied), ["B-2", "DOM-1"]);
        assert_eq!(names(&short.named), ["B-3"]);
    }

    #[test]
    fn context_leaves_out_a_replaced_rule_or_marks_it() {
        let nodes = |links: Value| {
            build(&[
                json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B-1", "B-2"]}}),
                json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one"}),
                json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two"}),
                json!({"id": "DEC-1", "type": "decision", "title": "Old", "statement": "old", "links": {"constrains": ["F"]}}),
                json!({"id": "DEC-2", "type": "decision", "title": "New", "statement": "new", "links": links}),
            ])
        };
        let g = nodes(json!({"constrains": ["F"], "supersedes": ["DEC-1"]}));
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(ids(&c.binding), ["DEC-2"]);
        // the successor binds only B-2: the old rule still reaches B-1, marked, with the successor's text
        let g = nodes(json!({"constrains": ["B-2"], "supersedes": ["DEC-1"]}));
        let c = context(&g, &at(&g, &["B-1"]), false);
        assert_eq!(ids(&c.binding), ["DEC-1", "DEC-2"]);
        assert_eq!(c.binding[0].superseded_by, ["DEC-2"]);
    }

    #[test]
    fn select_expands_groups_only_on_request() {
        let g = unit();
        let f = at(&g, &["B-2", "F"]);
        assert_eq!(select(&g, &f, false), f);
        assert_eq!(
            select(&g, &f, true),
            at(&g, &["B-2", "F", "B-1", "B-3", "POL-1"])
        );
        assert_eq!(
            names(&context(&g, &f, false).nodes[1].contains),
            ["B-1", "B-2", "B-3", "POL-1"]
        );
    }

    /// APP holds F1 (with B-1, B-2 and the rule P-1), F2 (with B-2) and B-3; two layers bring P-L to B-1 and B-3.
    fn product() -> Graph {
        let rule = |id: &str, to: Value| json!({"id": id, "type": "policy", "title": id, "statement": format!("{id} says"), "severity": "hard", "constraints": ["own"], "verification": ["run"], "links": {"constrains": to}});
        build(&[
            json!({"id": "APP", "type": "feature", "title": "App", "links": {"contains": ["F1", "F2", "B-3"]}}),
            json!({"id": "F1", "type": "feature", "title": "One", "links": {"contains": ["B-1", "B-2", "P-1"]}}),
            json!({"id": "F2", "type": "feature", "title": "Two", "links": {"contains": ["B-2"]}}),
            json!({"id": "B-1", "type": "behavior", "title": "B1", "expectation": "secret text", "links": {"depends_on": ["L1"]}}),
            json!({"id": "B-2", "type": "behavior", "title": "B2", "expectation": "b"}),
            json!({"id": "B-3", "type": "behavior", "title": "B3", "expectation": "b", "links": {"depends_on": ["L2"]}}),
            json!({"id": "L1", "type": "layer", "title": "L1", "links": {"contains": ["P-L"]}}),
            json!({"id": "L2", "type": "layer", "title": "L2", "links": {"contains": ["P-L"]}}),
            rule("P-1", json!(["APP"])),
            rule("P-2", json!(["F1"])),
            rule("P-L", json!(["L1", "L2"])),
        ])
    }

    #[test]
    fn context_names_the_rules_that_bind_every_node() {
        let g = product();
        let shared =
            |ids: &[&str], subtree| context(&g, &select(&g, &at(&g, ids), subtree), false).shared;
        // P-1 is itself in the subtree and doesn't bind itself
        assert_eq!(shared(&["APP"], true), ["P-1"]);
        assert_eq!(shared(&["B-1", "B-2"], false), ["P-1", "P-2"]);
        // P-L reaches both, through different layers
        assert_eq!(shared(&["B-1", "B-3"], false), ["P-1", "P-L"]);
        assert!(
            shared(&["B-1"], false).is_empty(),
            "one node shares nothing"
        );
        let b = context(&g, &at(&g, &["B-1", "B-2"]), false);
        assert!(b.nodes[1].rules.iter().any(|r| r.id == "P-1"));
    }

    #[test]
    fn context_follows_contracts_to_their_rules_and_data() {
        let n = |id: &str, ty: &str, text: &str, links: Value| json!({"id": id, "type": ty, "title": id, "statement": text, "links": links});
        let g = build(&[
            n(
                "B-1",
                "behavior",
                "one",
                json!({"implements": ["UI-1"], "depends_on": ["B-2"], "verified_by": ["PIPE"]}),
            ),
            n(
                "B-2",
                "behavior",
                "two",
                json!({"implements": ["API-2"], "depends_on": ["B-9"]}),
            ),
            n("UI-1", "ui_contract", "ui", json!({"depends_on": ["DM-1"]})),
            n(
                "API-2",
                "api_contract",
                "api",
                json!({"depends_on": ["DM-2"]}),
            ),
            n("DM-1", "data_model", "data", json!({})),
            n("DM-2", "data_model", "data", json!({})),
            n(
                "DT-1",
                "design_token",
                "colour",
                json!({"constrains": ["UI-1"], "depends_on": ["FND-1"]}),
            ),
            n("OLD", "decision", "old", json!({"constrains": ["UI-1"]})),
            n(
                "NEW",
                "decision",
                "new",
                json!({"constrains": ["B-1"], "supersedes": ["OLD"]}),
            ),
            n("FND-1", "foundation", "base", json!({})),
            n("PIPE", "pipeline", "pipe", json!({})),
            n("B-9", "behavior", "far", json!({})),
            n("FAR", "domain", "unrelated", json!({})),
        ]);
        let c = context(&g, &at(&g, &["B-1"]), false);
        // OLD binds the contract only, and its successor binds the behavior
        let rules: Vec<_> = c.nodes[0]
            .rules
            .iter()
            .map(|r| (r.id.as_str(), r.origin))
            .collect();
        assert_eq!(rules, [("NEW", "direct"), ("DT-1", "contract")]);
        assert_eq!(ids(&c.binding), ["NEW", "DT-1", "UI-1"]);
        assert_eq!(ids(&c.relied), ["B-2", "API-2", "DM-1"]);
        assert_eq!(names(&c.named), ["B-9", "PIPE", "FND-1", "DM-2"]);
    }

    #[test]
    fn context_names_an_id_that_only_an_unprinted_field_mentions_nowhere() {
        let g = build(&[
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one", "verification": [{"command": "run", "asserts": ["as B-2 says"]}], "metadata": {"rationale": "B-3 wants it"}}),
            json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two"}),
            json!({"id": "B-3", "type": "behavior", "title": "Three", "expectation": "three"}),
        ]);
        assert!(context(&g, &at(&g, &["B-1"]), false).named.is_empty());
    }

    #[test]
    fn checks_say_what_to_look_at_when_there_is_nothing_to_run() {
        let g = build(&[
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one", "verification": [
                {"kind": "observation", "description": "the logo is blue", "asserts": ["blue"]},
                {"kind": "manual", "steps": ["open the page", "press Go"], "expected": "it goes", "description": "slow"},
                {"kind": "manual", "steps": ["just look"]},
                {"command": "run", "description": "not by hand", "kind": "command"}]}),
        ]);
        let c = checks(&g, &at(&g, &["B-1"]));
        let got: Vec<_> = c.iter().map(|c| (c.by_hand, c.run.as_str())).collect();
        let json = r#"{"command":"run","description":"not by hand"}"#;
        assert_eq!(
            got,
            [
                (true, "the logo is blue"),
                (
                    true,
                    "open the page; press Go. Expected: it goes. Note: slow"
                ),
                (true, "just look"),
                (false, json)
            ]
        );
        assert_eq!(c[0].asserts, ["blue"]);
    }

    #[test]
    fn checks_lists_each_check_once_with_what_the_asked_nodes_need() {
        let run = |c: &str, a: &str| json!({"command": c, "asserts": [a]});
        let g = build(&[
            json!({"id": "B-1", "type": "behavior", "title": "One", "expectation": "one", "verification": [run("test one", "it works"), {"kind": "http", "method": "GET", "url": "/x", "expectStatus": 200}]}),
            json!({"id": "P-1", "type": "policy", "title": "Pol", "statement": "p", "verification": [run("test one", "of others"), "test all", {"kind": "command", "command": "a || b", "cwd": "back end"}], "links": {"constrains": ["B-1"]}}),
            json!({"id": "P-2", "type": "policy", "title": "Other", "statement": "p", "verification": ["never"]}),
        ]);
        let c = checks(&g, &at(&g, &["B-1"]));
        let got: Vec<_> = c.iter().map(|c| c.run.as_str()).collect();
        let http = r#"{"kind":"http","method":"GET","url":"/x","expectStatus":200}"#;
        assert_eq!(
            got,
            ["test one", http, "test all", "(cd 'back end' && a || b)"]
        );
        let own: Vec<_> = c.iter().map(|c| c.own).collect();
        assert_eq!(own, [true, true, false, false]);
        let alone = own_checks(&g, &at(&g, &["B-1"]));
        let nodes: Vec<_> = alone.iter().flat_map(|c| &c.nodes).collect();
        assert_eq!(nodes, ["B-1", "B-1"]);
        assert_eq!(c[0].nodes, ["B-1", "P-1"]);
        assert_eq!(c[0].asserts, ["it works"]);
        // two nodes that share a check and what it must prove
        let twin = json!({"id": "B-2", "type": "behavior", "title": "Two", "expectation": "two", "verification": [run("test one", "it works"), run("test one", "twice")]});
        let g = build(&[g.nodes[0].data.clone(), twin]);
        assert_eq!(own_checks(&g, &[0, 1])[0].asserts, ["it works", "twice"]);
    }

    #[test]
    fn checks_that_begin_alike_stand_together() {
        let node = |id: &str, runs: &[&str]| json!({"id": id, "type": "behavior", "title": id, "expectation": "x", "verification": runs.iter().map(|r| json!({"command": r})).collect::<Vec<_>>()});
        let g = build(&[
            node("B-1", &["run t/a.x -k one", "make docs", "run t/b.x"]),
            node(
                "B-2",
                &["run t/a.x::two", "run t/a.x -k three", "run t/ab.x"],
            ),
        ]);
        let all = checks(&g, &at(&g, &["B-1", "B-2"]));
        let got: Vec<_> = all.iter().map(|c| c.run.as_str()).collect();
        let want = [
            "run t/a.x -k one",
            "run t/a.x -k three",
            "run t/a.x::two",
            "run t/b.x",
            "run t/ab.x",
            "make docs",
        ];
        assert_eq!(got, want);
        assert_eq!(begin_alike(&all), 3);
        assert_eq!(begin_alike(&all[1..]), 0);
        assert_eq!(
            tokens("(cd 'ä b' && x)  y"),
            ["(", "cd", "'", "ä", "b", "'", "&&", "x", ")", "y"]
        );
    }

    #[test]
    fn reach_tells_the_rules_that_bind_from_those_that_do_not() {
        let g = product();
        let of = |ids: &[&str]| {
            let r = reach(&g, &at(&g, ids), None);
            let binds = |r: &ReachRule| {
                format!(
                    "{}: {} - {}",
                    r.rule.id,
                    r.binds.join(" "),
                    r.misses.join(" ")
                )
            };
            let rules: Vec<_> = r.rules.iter().map(binds).collect();
            let elsewhere: Vec<_> = r.elsewhere.iter().map(|t| t.id.clone()).collect();
            (rules, elsewhere)
        };
        let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
        assert_eq!(
            of(&["B-1", "B-3"]),
            (
                s(&["P-1: B-1 B-3 - ", "P-2: B-1 - B-3", "P-L: B-1 B-3 - "]),
                vec![]
            )
        );
        assert_eq!(of(&["F2"]), (s(&["P-1: F2 - "]), s(&["P-2", "P-L"])));
        // rules seldom bind each other, so that is no gap; where one does, it is said
        assert_eq!(of(&["B-1", "P-L"]).0[2], "P-L: B-1 - ");
        assert_eq!(of(&["P-1"]).0, ["P-2: P-1 - "]);
        // a rule that is itself asked for is none that is missing
        assert_eq!(of(&["F2", "P-L"]).1, ["P-2"]);
        // neither is one that another replaces
        let mut nodes: Vec<Value> = g.nodes.iter().map(|n| n.data.clone()).collect();
        nodes.push(json!({"id": "P-3", "type": "policy", "title": "New", "statement": "s", "severity": "hard", "verification": ["run"], "links": {"constrains": ["B-2"], "supersedes": ["P-2"]}}));
        let g = build(&nodes);
        let left = reach(&g, &at(&g, &["F2"]), None).elsewhere;
        assert_eq!(
            left.iter().map(|t| &t.id).collect::<Vec<_>>(),
            ["P-L", "P-3"]
        );
    }

    #[test]
    fn a_rule_linked_to_feature_after_feature_is_told_from_one_for_the_product() {
        let n = |id: &str, ty: &str, links: Value| json!({"id": id, "type": ty, "title": id, "statement": "s", "links": links});
        let g = build(&[
            n(
                "APP",
                "feature",
                json!({"contains": ["F1", "F2", "F3", "F4"]}),
            ),
            n("F1", "feature", json!({"contains": ["B"]})),
            n("F2", "feature", json!({})),
            n("F3", "feature", json!({})),
            n("F4", "feature", json!({})),
            n("B", "behavior", json!({})),
            n("P-TWO", "policy", json!({"constrains": ["F1", "F2", "B"]})),
            n("P-ONE", "policy", json!({"constrains": ["F3"]})),
            n(
                "P-ALL",
                "policy",
                json!({"constrains": ["APP", "F1", "F2"], "supersedes": ["P-OLD"]}),
            ),
            n("P-OLD", "policy", json!({"constrains": ["F1", "F2"]})),
            n("P-B", "policy", json!({"constrains": ["B"]})),
        ]);
        let found = feature_rules(&g, "APP");
        let seen: Vec<_> = found
            .iter()
            .map(|r| (&r.id[..], r.features.join(" "), r.of, r.piecemeal()))
            .collect();
        assert_eq!(
            seen,
            [
                ("P-TWO", "F1 F2".to_string(), 4, true),
                ("P-ONE", "F3".to_string(), 4, false)
            ]
        );
        let fewer = FeatureRule {
            of: 5,
            ..found[0].clone()
        };
        assert!(!fewer.piecemeal(), "two of five is no pattern");
        // said of the rules that the look lists, whether they bind the node or not
        let said = |id: &str, root: Option<&str>| -> Vec<String> {
            let r = reach(&g, &at(&g, &[id]), root).piecemeal;
            r.into_iter().map(|p| p.id).collect()
        };
        assert_eq!(said("F1", Some("APP")), ["P-TWO"]);
        assert_eq!(said("F4", Some("APP")), ["P-TWO"]);
        assert!(said("P-TWO", Some("APP")).is_empty());
        assert!(said("F4", None).is_empty());
    }

    #[test]
    fn since_names_the_rules_that_a_changed_rule_meets() {
        let mut nodes: Vec<Value> = product().nodes.iter().map(|n| n.data.clone()).collect();
        // binds nothing that P-2 binds
        nodes.push(json!({"id": "P-B3", "type": "policy", "title": "Apart", "statement": "s", "links": {"constrains": ["B-3"]}}));
        let old = build(&nodes);
        let meets = |nodes: &[Value]| -> Vec<(String, Vec<String>)> {
            let r = since(&old, &build(nodes)).rules.into_iter();
            r.map(|r| (r.id, r.meets.into_iter().map(|m| m.id).collect()))
                .collect()
        };
        let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
        let set = |nodes: &mut Vec<Value>, id: &str| {
            nodes.iter_mut().find(|n| n["id"] == id).unwrap()["statement"] = json!("new");
        };
        // P-1 binds the product, so it meets every rule in it; P-2 meets the one it shares nodes with
        set(&mut nodes, "P-2");
        assert_eq!(meets(&nodes), [("P-2".into(), s(&["P-1", "P-L"]))]);
        set(&mut nodes, "P-1");
        assert_eq!(
            meets(&nodes),
            [
                ("P-1".into(), s(&["P-L", "P-B3"])),
                ("P-2".into(), s(&["P-L"]))
            ],
            "two changed rules were just written by the same hand"
        );
        // a removed rule meets nothing
        nodes.retain(|n| n["id"] != "P-1");
        assert_eq!(meets(&nodes)[1], ("P-1".into(), vec![]));
    }

    #[test]
    fn outline_of_the_whole_graph_starts_at_the_root_or_at_what_no_group_holds() {
        let g = product();
        assert_eq!(tops(&g, Some("F1")), at(&g, &["F1"]));
        assert_eq!(tops(&g, None), at(&g, &["APP", "L1", "L2", "P-2"]));
    }

    #[test]
    fn outline_follows_the_groups_and_says_what_each_rule_binds() {
        let g = product();
        let o = outline(&g, &at(&g, &["APP"]));
        let nodes: Vec<_> = o.nodes.iter().map(|n| (n.id.as_str(), n.depth)).collect();
        assert_eq!(
            nodes,
            [
                ("APP", 0),
                ("B-3", 1),
                ("F1", 1),
                ("B-1", 2),
                ("B-2", 2),
                ("P-1", 2),
                ("F2", 1)
            ]
        );
        let rule = |id: &str| o.rules.iter().find(|r| r.rule.id == id).unwrap();
        assert_eq!(rule("P-1").binds, ["APP", "B-3", "F1", "B-1", "B-2", "F2"]);
        assert_eq!(rule("P-2").binds, ["F1", "B-1", "B-2", "P-1"]);
        assert_eq!(rule("P-L").binds, ["B-3", "B-1"]);
        assert_eq!(
            (
                rule("P-2").rule.text.as_str(),
                &rule("P-2").rule.constraints[..]
            ),
            ("P-2 says", &["own".to_string()][..])
        );
        // a part that a rule from outside binds has that rule too
        let part = outline(&g, &at(&g, &["F2"]));
        assert_eq!(part.nodes.len(), 2);
        assert_eq!(part.rules.len(), 2);
        // P-2 is a rule of F1, and B-2 is in both
        let p2 = part.rules.iter().find(|r| r.rule.id == "P-2").unwrap();
        assert_eq!(p2.binds, ["B-2"]);
    }

    #[test]
    fn context_lists_decisions_that_arrive_through_a_layer_once() {
        let g = build(&[
            json!({"id": "L", "type": "layer", "title": "Lay", "description": "l", "links": {"contains": ["DEC-1", "DEC-2"]}}),
            json!({"id": "DEC-1", "type": "decision", "title": "One", "statement": "one", "category": "stack"}),
            json!({"id": "DEC-2", "type": "decision", "title": "Two", "statement": "two", "category": "pattern", "links": {"constrains": ["L"]}}),
            json!({"id": "B-1", "type": "behavior", "title": "Beh", "expectation": "b", "links": {"depends_on": ["L"]}}),
        ]);
        let c = context(&g, &at(&g, &["B-1"]), false);
        let rules: Vec<_> = c.nodes[0]
            .rules
            .iter()
            .map(|r| (r.id.as_str(), r.origin))
            .collect();
        assert_eq!(rules, [("DEC-2", "layer"), ("DEC-1", "layer-decision")]);
        assert_eq!(ids(&c.binding), ["DEC-2", "DEC-1"]);
        assert_eq!(ids(&c.relied), ["L"]);
    }

    #[test]
    fn search_reads_structured_checks() {
        let g = unit();
        let hits = |q: &str| -> Vec<&str> {
            let found = g.nodes.iter().filter(|n| search_text(n, q));
            found.map(|n| n.id.as_str()).collect()
        };
        assert_eq!(hits("run three"), ["B-3"]);
        assert_eq!(hits("third comes"), ["B-3"]);
        assert_eq!(hits("really"), ["POL-1"], "own constraints");
    }

    #[test]
    fn mentions_finds_whole_ids_in_text_only() {
        let g = unit();
        let at = |id| mentions(&g, id);
        assert_eq!(
            at("DOM-FAR"),
            [("B-1".to_owned(), "expectation".to_owned())]
        );
        assert!(at("DOM").is_empty(), "part of an id");
        assert!(at("API-1").is_empty(), "a link is not text");
    }

    #[test]
    fn affected_follows_implements() {
        let g = unit();
        let a = affected(&g, &at(&g, &["DOM-1"]));
        assert_eq!(names(&a.implementers), ["API-1", "B-1"]);
        assert_eq!(a.implementers[1].hops, 2);
    }

    #[test]
    fn affected_merges_several_nodes() {
        let g = unit();
        let a = affected(&g, &at(&g, &["DOM-1", "API-1", "B-3"]));
        assert_eq!(names(&a.implementers), ["B-1"]);
        assert_eq!(a.implementers[0].hops, 1, "the nearest of both");
        assert_eq!(names(&a.dependents), ["B-1"]);
    }

    #[test]
    fn since_lists_reached_nodes_that_were_not_edited() {
        let old = unit();
        let mut nodes: Vec<Value> = old.nodes.iter().map(|n| n.data.clone()).collect();
        let set = |nodes: &mut Vec<Value>, id: &str, k: &str, v: Value| {
            nodes.iter_mut().find(|n| n["id"] == id).unwrap()[k] = v;
        };
        let seen = |v: &[Via]| -> Vec<(String, Vec<String>)> {
            v.iter().map(|x| (x.id.clone(), x.nodes.clone())).collect()
        };
        let rules = |r: &Since| -> Vec<(String, bool, Vec<String>, Vec<String>)> {
            let of =
                |x: &RuleChange| (x.id.clone(), x.changed, x.binds.clone(), x.released.clone());
            r.rules.iter().map(of).collect()
        };
        let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
        // verification and title bind nobody else
        set(&mut nodes, "DOM-1", "title", json!("Domain"));
        set(&mut nodes, "B-3", "verification", json!(["other"]));
        let r = since(&old, &build(&nodes));
        assert_eq!(
            (r.minor, r.changed),
            (s(&["B-3", "DOM-1"]), Vec::<String>::new())
        );
        assert!(r.built_on.is_empty() && r.rules.is_empty());
        // B-1 is edited itself, so only API-1 is left to look at; the policy binds all of F
        set(&mut nodes, "DOM-1", "statement", json!("changed"));
        set(&mut nodes, "B-1", "expectation", json!("changed"));
        set(&mut nodes, "POL-1", "constraints", json!(["harder"]));
        let r = since(&old, &build(&nodes));
        assert_eq!(r.changed, ["B-1", "POL-1", "DOM-1"]);
        assert_eq!(
            seen(&r.built_on),
            [
                ("B-2".into(), s(&["POL-1"])),
                ("API-1".into(), s(&["DOM-1"]))
            ]
        );
        assert_eq!(
            rules(&r),
            [("POL-1".into(), true, s(&["F", "B-2"]), s(&[]))]
        );
        // a removed node reaches what built on it before
        nodes.retain(|n| n["id"] != "POL-1");
        let r = since(&old, &build(&nodes));
        assert_eq!(r.removed, ["POL-1"]);
        assert_eq!(
            rules(&r),
            [("POL-1".into(), true, s(&[]), s(&["F", "B-2"]))]
        );
    }

    #[test]
    fn since_lists_only_the_nodes_whose_rules_differ_when_no_text_changed() {
        let old = unit();
        let edited = |id: &str, links: Value| {
            let mut nodes: Vec<Value> = old.nodes.iter().map(|n| n.data.clone()).collect();
            nodes.iter_mut().find(|n| n["id"] == id).unwrap()["links"] = links;
            since(&old, &build(&nodes))
        };
        let s = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<_>>();
        let rule = |r: &Since| {
            assert_eq!((r.rules.len(), r.rules[0].id.as_str()), (1, "POL-1"));
            assert!(!r.rules[0].changed && r.changed.is_empty() && r.built_on.is_empty());
            (r.rules[0].binds.clone(), r.rules[0].released.clone())
        };
        // a further target: the nodes it bound already are not listed again
        let r = edited("POL-1", json!({"constrains": ["F", "B-4"]}));
        assert_eq!(r.minor, ["POL-1"]);
        assert_eq!(rule(&r), (s(&["B-4"]), s(&[])));
        // a rule taken off most nodes
        let r = edited("POL-1", json!({"constrains": ["B-3"]}));
        assert_eq!(rule(&r), (s(&[]), s(&["F", "B-1", "B-2"])));
        // a node that joins a group gets the rules of the group, though neither the rule nor the node was edited
        let r = edited(
            "F",
            json!({"contains": ["B-1", "B-2", "B-3", "B-4", "POL-1"]}),
        );
        assert_eq!(rule(&r), (s(&["B-4"]), s(&[])));
    }

    #[test]
    fn constraints_of_reports_origin_source_and_path() {
        let nodes = [
            json!({"id": "F", "type": "feature", "title": "Feat", "links": {"contains": ["B"]}}),
            json!({"id": "P", "type": "policy", "title": "Pol", "statement": "be nice", "constraints": ["really"], "links": {"constrains": ["F"]}}),
            json!({"id": "B", "type": "behavior", "title": "Beh", "constraints": ["own rule"]}),
        ];
        let g = build(&nodes);
        let v = constraints_of(&g, g.index_of("B").unwrap());
        assert_eq!(v.len(), 2);
        assert_eq!(
            (v[0].origin, v[0].text.as_deref()),
            ("own", Some("own rule"))
        );
        assert_eq!((v[1].origin, v[1].source.as_str()), ("inherited", "P"));
        assert_eq!(v[1].path, ["P", "F", "B"]);
        assert!(v[1].inherited && v[1].layer.is_none());
        assert_eq!(v[1].constraints, ["really"]);
    }

    #[test]
    fn stats_counts_by_type() {
        let s = stats(&graph());
        assert_eq!((s.nodes, s.edges, s.dangling), (3, 2, 1));
        assert_eq!(s.node_types["behavior"], 1);
        assert_eq!(s.edge_types["contains"], 1);
    }
}
