//! `ursus`: validate, inspect and edit a specgraph directory. Logic lives in `ursus-core`; this is argument
//! parsing and printing. Exit codes: 0 ok, 1 findings, 2 unreadable / bad usage.
use clap::{ArgMatches, CommandFactory, FromArgMatches, Parser, Subcommand};
use std::path::{Path, PathBuf};
use std::process::ExitCode;
use ursus_core::edit::{Dir, DropAssert, NewCheck, NodeEdit, NodeSpec};
use ursus_core::query;
use ursus_core::{lint, specdir, validate, Graph, SpecDir};

/// `println!` that ends the program quietly when the reader is gone (`ursus ... | head`), with the status a
/// shell reports for SIGPIPE, so that `pipefail` does not read cut-off output as success.
macro_rules! println {
    ($($a:tt)*) => {{
        use std::io::Write;
        if let Err(e) = writeln!(std::io::stdout(), $($a)*) {
            if e.kind() == std::io::ErrorKind::BrokenPipe {
                std::process::exit(141);
            }
            eprintln!("error: stdout: {e}");
            std::process::exit(2);
        }
    }};
}

#[derive(Parser)]
#[command(
    version,
    about = "Validate, inspect and edit a spec graph (graph.json + nodes/)"
)]
struct Cli {
    /// Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current
    /// directory upwards, up to the repository root.
    #[arg(short, long, global = true)]
    graph: Option<PathBuf>,
    #[command(subcommand)]
    cmd: Cmd,
}

/// Kept equal to the node schema by a test.
const NEW_HELP: &str = "\
Required besides --title, by type:
  feature, layer   --text
  decision         --text --category --verification --rationale
  policy           --text --severity --verification
  behavior, domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --text --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry";

/// The flags that [`NEW_HELP`] lists for a node type.
fn required_flags(ty: &str) -> Option<&'static str> {
    let at = NEW_HELP.lines().position(|l| {
        let names = l.split("--").next().unwrap_or(l);
        names.split([',', ' ']).any(|w| w == ty)
    })?;
    let line = NEW_HELP.lines().skip(at).find(|l| l.contains("  --"))?;
    line.find("--").map(|i| &line[i..])
}

/// The fields that hold a node's text, as other names of `--text`.
const TEXT_NAMES: [&str; 3] = ["expectation", "statement", "description"];

/// A text argument, where `-` stands for stdin.
fn text_arg(text: Option<String>) -> Result<Option<String>, String> {
    let text = match text.as_deref() {
        Some("-") => Some(std::io::read_to_string(std::io::stdin()).map_err(|e| e.to_string())?),
        _ => text,
    };
    Ok(text.map(|t| t.trim_end().to_owned()))
}

/// The checks named on the command line, each with the asserts that follow it, and the asserts in front of the
/// first.
fn checks_arg(m: &ArgMatches) -> (Vec<NewCheck>, Vec<String>) {
    let args = |name: &str| -> Vec<(usize, String)> {
        let at = m.indices_of(name).into_iter().flatten();
        let values = m.get_many::<String>(name).into_iter().flatten().cloned();
        at.zip(values).collect()
    };
    let commands = args("verification");
    let mut checks: Vec<NewCheck> = vec![];
    for (_, command) in &commands {
        checks.push(NewCheck {
            command: command.clone(),
            asserts: vec![],
        });
    }
    let mut loose = vec![];
    for (at, assert) in args("asserts") {
        match commands.iter().rposition(|c| c.0 < at) {
            Some(k) => checks[k].asserts.push(assert),
            None => loose.push(assert),
        }
    }
    (checks, loose)
}

/// The asserts to drop, each with the check named before it.
fn drop_asserts_arg(m: &ArgMatches) -> Vec<DropAssert> {
    let args = |name: &str| -> Vec<(usize, String)> {
        let at = m.indices_of(name).into_iter().flatten();
        let values = m.get_many::<String>(name).into_iter().flatten().cloned();
        at.zip(values).collect()
    };
    let commands = args("verification");
    let of = |at: usize| commands.iter().rfind(|c| c.0 < at).map(|c| c.1.clone());
    let drops = args("drop_asserts").into_iter();
    drops
        .map(|(at, text)| DropAssert {
            text,
            command: of(at),
        })
        .collect()
}

fn parse_link(s: &str) -> Result<(String, String), String> {
    let (edge, to) = s.split_once(':').ok_or("expected EDGE:TARGET")?;
    Ok((edge.to_owned(), to.to_owned()))
}

#[derive(Subcommand)]
// parsed once per run, so its size does not matter
#[allow(clippy::large_enum_variant)]
enum Cmd {
    /// JSON Schemas + integrity checks. Exit 0 ok, 1 findings.
    Check {
        /// Missing derived_from pins are errors, not warnings.
        #[arg(long)]
        strict: bool,
    },
    /// What nodes say, and their neighbours (links out and in). `--json` has all fields.
    Show {
        #[arg(required = true)]
        id: Vec<String>,
        #[arg(long)]
        json: bool,
        /// Only the nodes' own checks: what to run and what it must prove.
        #[arg(long, conflicts_with = "json")]
        checks: bool,
    },
    /// Nodes that contain every TERM (case-insensitive substring) in id, title, text, constraints, verification
    /// or metadata; when none has them all, those that contain some. Prints `ID<TAB>title`. Quote a phrase.
    Search {
        #[arg(required = true)]
        term: Vec<String>,
    },
    /// Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature, which becomes the
    /// graph's root: the product, or the part of it that the graph describes.
    Init {
        id: String,
        #[arg(long)]
        title: String,
        #[arg(long, visible_alias = "text")]
        description: String,
    },
    /// What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they
    /// implement and depend on. Each node is printed once.
    Context {
        #[arg(required_unless_present_any = ["outline", "since"], conflicts_with = "since")]
        id: Vec<String>,
        /// Take the nodes that are new or say something else than at this git revision, uncommitted edits included:
        /// `--since HEAD` for those just written.
        #[arg(long, value_name = "REV", conflicts_with = "outline")]
        since: Option<String>,
        /// Take each ID with everything it contains.
        #[arg(long)]
        subtree: bool,
        /// Also print in full everything the nodes depend on: for code that does not have all of it yet.
        #[arg(long)]
        basis: bool,
        /// Only an overview of each ID (without one: of the whole graph) with everything it contains: ids and titles,
        /// and the text of the rules that bind there. For finding the nodes to read in full.
        #[arg(long, conflicts_with = "basis")]
        outline: bool,
        /// Only the checks that prove the nodes: their verification, with what it must prove, and that of every rule
        /// and contract that binds them. Each check once.
        #[arg(long, conflicts_with_all = ["basis", "outline"])]
        checks: bool,
        /// Name the rules by id and title only: for a second look, after you have read their text (the outline has it).
        #[arg(long, conflicts_with_all = ["outline", "json"])]
        rule_titles: bool,
        /// Only titles: the nodes with their links, the rules that bind them, and the rules that bind none of them. For
        /// nodes you just wrote: does every rule that should bind them do so?
        #[arg(long, conflicts_with_all = ["outline", "basis", "checks", "rule_titles"])]
        titles: bool,
        #[arg(long)]
        json: bool,
    },
    /// What to revisit after a change to one or more nodes: nodes they constrain (direct, inherited, layer), decisions they propagate, what implements them, transitive dependents.
    Affected {
        #[arg(required_unless_present = "since", conflicts_with = "since")]
        id: Vec<String>,
        /// Compare the graph with the one at this git revision, and list what the edits reach that was not edited.
        #[arg(long, value_name = "REV")]
        since: Option<String>,
        #[arg(long)]
        json: bool,
    },
    /// Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer.
    Sync {
        /// Commits to check (a git range), before `--code`; default: the last commit. Ignored with `--staged`.
        range: Option<String>,
        /// Paths whose change needs a spec change, relative to the root of the repository.
        #[arg(long, required = true, num_args = 1.., value_name = "PATH")]
        code: Vec<String>,
        /// Check the staged changes against this commit message file instead of commits (a `commit-msg` hook).
        #[arg(long, value_name = "MSGFILE")]
        staged: Option<PathBuf>,
    },
    /// Create a node (validated against the schema before writing) and index it.
    #[command(after_help = NEW_HELP)]
    New {
        /// Node type, e.g. feature, behavior, decision.
        ty: String,
        id: String,
        #[arg(long)]
        title: String,
        /// What the node says: the expectation of a behavior, the description of a feature or layer, the statement of
        /// any other node. `-` reads it from stdin.
        #[arg(long, visible_aliases = TEXT_NAMES, allow_hyphen_values = true)]
        text: Option<String>,
        /// For a decision: architecture, stack, pattern or interface.
        #[arg(long)]
        category: Option<String>,
        /// For a policy: hard or soft.
        #[arg(long)]
        severity: Option<String>,
        /// What to run to verify the node (repeatable).
        #[arg(long, value_name = "COMMAND")]
        verification: Vec<String>,
        /// A property that the --verification before it must prove (repeatable).
        #[arg(long = "assert", value_name = "PROPERTY", allow_hyphen_values = true)]
        asserts: Vec<String>,
        #[arg(long, allow_hyphen_values = true)]
        rationale: Option<String>,
        /// A rule for this node alone (repeatable; not for features and layers).
        #[arg(long = "constraint", value_name = "RULE", allow_hyphen_values = true)]
        constraints: Vec<String>,
        /// Add `PARENT contains ID`.
        #[arg(long)]
        parent: Option<String>,
        /// A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later.
        #[arg(long = "link", value_name = "EDGE:TARGET", value_parser = parse_link)]
        links: Vec<(String, String)>,
    },
    /// Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`.
    #[command(group = clap::ArgGroup::new("change").required(true).multiple(true))]
    Edit {
        id: String,
        #[arg(long, group = "change")]
        title: Option<String>,
        /// The new expectation, statement or description, whichever the node has. `-` reads it from stdin. The
        /// constraints stay as they are.
        #[arg(long, group = "change", visible_aliases = TEXT_NAMES, allow_hyphen_values = true)]
        text: Option<String>,
        /// Replace a passage that stands exactly once in the title, text, constraints, checks (the command, or the
        /// description or steps of one done by hand, and the asserts) and rationale (repeatable). `- TEXT` is a constraint or assert that starts with TEXT.
        #[arg(long, group = "change", num_args = 2, value_names = ["OLD", "NEW"], allow_hyphen_values = true)]
        replace: Vec<String>,
        /// Add a rule for this node alone (repeatable).
        #[arg(
            long = "constraint",
            value_name = "RULE",
            group = "change",
            allow_hyphen_values = true
        )]
        constraints: Vec<String>,
        /// Drop the constraint that contains TEXT (repeatable).
        #[arg(
            long = "drop-constraint",
            value_name = "TEXT",
            group = "change",
            allow_hyphen_values = true
        )]
        drop_constraints: Vec<String>,
        /// Add a check (repeatable). A command that the node already has only gets the --assert entries that are new.
        #[arg(long, value_name = "COMMAND", group = "change")]
        verification: Vec<String>,
        /// A property that the --verification before it must prove, without one: the node's only check (repeatable).
        #[arg(
            long = "assert",
            value_name = "PROPERTY",
            group = "change",
            allow_hyphen_values = true
        )]
        asserts: Vec<String>,
        /// Drop the check whose command is or contains TEXT, with its asserts (repeatable). To change a command and keep the asserts:
        /// --replace. The last check needs a --verification that replaces it.
        #[arg(long, value_name = "TEXT", group = "change")]
        drop_verification: Vec<String>,
        /// Drop the assert that contains TEXT (repeatable). When several checks have it: the --verification before it names the check.
        #[arg(
            long = "drop-assert",
            value_name = "TEXT",
            group = "change",
            allow_hyphen_values = true
        )]
        drop_asserts: Vec<String>,
        #[arg(long, group = "change")]
        category: Option<String>,
        #[arg(long, group = "change")]
        severity: Option<String>,
        #[arg(long, group = "change", allow_hyphen_values = true)]
        rationale: Option<String>,
    },
    /// Add a link: `ursus link FROM depends_on TO`.
    Link {
        from: String,
        edge: String,
        to: String,
    },
    /// Remove a link.
    Unlink {
        from: String,
        edge: String,
        to: String,
    },
    /// Make a feature the graph's root: the product, so that a rule on it binds everything it contains. Names the features and behaviors it does not contain.
    Root { id: String },
    /// Delete a node and its place in groups. Refuses while other nodes link to it.
    Remove {
        id: String,
        /// Drop the links (and pins) of those other nodes too.
        #[arg(long)]
        unlink: bool,
    },
    /// Give a node another id, in its file, the index and every link and pin.
    Rename { old: String, new: String },
    /// Canonical formatting of every file and refreshed index sha256 values. `--check` only reports.
    Fmt {
        #[arg(long)]
        check: bool,
    },
    /// Set derived_from pins to the current source hashes (all nodes, or one).
    Pin { id: Option<String> },
    /// Counts by node type and edge type.
    Stats {
        #[arg(long)]
        json: bool,
    },
    /// Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins, nodes outside the root feature; then the root and unconnected islands.
    Lint {
        /// Exit 1 when there are findings.
        #[arg(long)]
        strict: bool,
    },
}

fn node_idx(g: &Graph, id: &str) -> Result<usize, String> {
    g.index_of(id).ok_or_else(|| format!("no node {id}"))
}

fn print_json(v: &impl serde::Serialize) {
    println!("{}", serde_json::to_string_pretty(v).unwrap());
}

/// A node as an implementer or reviewer reads it.
fn print_text(level: &str, t: &query::Text) {
    let severity = t
        .severity
        .as_ref()
        .map_or(String::new(), |s| format!(", {s}"));
    let by = replaced(&t.superseded_by);
    println!("{level} {} [{}{severity}]: {}{by}\n", t.id, t.ty, t.title);
    if !t.text.is_empty() {
        println!("{}", t.text);
    }
    // marked, so that nobody takes them for the end of the text
    if !t.constraints.is_empty() {
        println!("Constraints:");
    }
    t.constraints.iter().for_each(|c| println!("- {c}"));
}

fn replaced(by: &[String]) -> String {
    match by {
        [] => String::new(),
        by => format!(" (superseded by {})", by.join(", ")),
    }
}

fn show(g: &Graph, ids: &[String], checks: bool, as_json: bool) -> Result<(), String> {
    let nodes = indices(g, ids)?;
    let views: Vec<_> = nodes.iter().map(|&i| query::show(g, i)).collect();
    if as_json {
        match &views[..] {
            [one] => print_json(one),
            all => print_json(&all),
        }
        return Ok(());
    }
    for (k, ((&i, v), id)) in nodes.iter().zip(&views).zip(ids).enumerate() {
        if k > 0 {
            println!();
        }
        if checks {
            let n = &g.nodes[i];
            println!("# {} [{}]: {}\n", n.id, n.ty, n.label);
            print_own_checks(&query::own_checks(g, &[i]), false);
            continue;
        }
        print_text("#", &query::text(g, i));
        for (title, list) in [("links out", &v.links_out), ("linked from", &v.links_in)] {
            println!("--- {title}:");
            for l in list {
                println!("{}\t{}\t{}", l.edge, l.id, l.title);
            }
        }
        for (src, ty, tgt) in g.dangling.iter().filter(|d| &d.0 == id) {
            println!("--- dangling: {src} {ty} -> {tgt}");
        }
    }
    Ok(())
}

/// The text that still names an id that is gone; ids in prose are for the author to judge.
fn print_mentions(dir: &Path, id: &str) -> Result<(), String> {
    for (node, field) in query::mentions(&Graph::from_dir(dir)?, id) {
        println!("text still names {id}: {node} {field}");
    }
    Ok(())
}

/// A note for every node that the graph's root misses, or only for the node `only`.
fn print_outside_root(dir: &Path, only: Option<&str>) -> Result<(), String> {
    let spec = SpecDir::open(dir)?;
    let Some(root) = spec.root_node() else {
        return Ok(());
    };
    for f in lint::outside_root(&Graph::from_spec(&spec)?, root) {
        if only.is_none_or(|id| id == f.node) {
            let parent = if only.is_some() {
                "`--parent`, or "
            } else {
                ""
            };
            let how = format!("{parent}`ursus link GROUP contains {}`", f.node);
            eprintln!("note: {}: {} ({how})", f.node, f.message);
        }
    }
    Ok(())
}

fn indices(g: &Graph, ids: &[String]) -> Result<Vec<usize>, String> {
    ids.iter().map(|id| node_idx(g, id)).collect()
}

fn affected(g: &Graph, ids: &[String], as_json: bool) -> Result<(), String> {
    let a = query::affected(g, &indices(g, ids)?);
    if as_json {
        print_json(&a);
        return Ok(());
    }
    let mut found = false;
    for (group, v) in [
        ("constrained", &a.constrained),
        ("decided", &a.decided),
        ("implementers", &a.implementers),
        ("dependents", &a.dependents),
    ] {
        for r in v {
            println!("{group}\t{}\t{}\t{}", r.id, r.hops, r.title);
            found = true;
        }
    }
    if !found {
        println!("nothing reached");
    }
    Ok(())
}

/// The graph as it was at git revision `rev`; a graph without nodes when there was none.
fn graph_at(dir: &Path, rev: &str) -> Result<Graph, String> {
    let (top, prefix) = graph_in_repo(dir)?;
    git(
        &top,
        &[
            "rev-parse",
            "--verify",
            "--quiet",
            &format!("{rev}^{{commit}}"),
        ],
    )
    .map_err(|_| format!("no commit {rev}"))?;
    let file = |rel: &str| {
        let path = Path::new(&prefix).join(rel);
        git(&top, &["show", &format!("{rev}:{}", path.display())])
    };
    let parse = |rel: &str, text: &str| -> Result<serde_json::Value, String> {
        serde_json::from_str(text).map_err(|e| format!("{rev}:{rel}: {e}"))
    };
    let Ok(index) = file("graph.json") else {
        return Ok(Graph::new(vec![], vec![]));
    };
    let index = parse("graph.json", &index)?;
    let mut nodes = serde_json::Map::new();
    for r in index["nodes"].as_array().into_iter().flatten() {
        if let (Some(id), Some(path)) = (r["id"].as_str(), r["path"].as_str()) {
            nodes.insert(id.to_owned(), parse(path, &file(path)?)?);
        }
    }
    Graph::from_bundle(&serde_json::json!({"graph": index, "nodes": nodes}))
}

/// Up to so many nodes of a rule are named by `affected --since`, more are counted.
const NAMED: usize = 10;

fn affected_since(dir: &Path, rev: &str, as_json: bool) -> Result<(), String> {
    let s = query::since(&graph_at(dir, rev)?, &Graph::from_dir(dir)?);
    if as_json {
        print_json(&s);
        return Ok(());
    }
    for (label, ids) in [
        ("Changed", &s.changed),
        ("Changed, but not in what they say", &s.minor),
        ("Removed", &s.removed),
    ] {
        if !ids.is_empty() {
            println!("{label}: {}", ids.join(", "));
        }
    }
    if s.built_on.is_empty() && s.rules.is_empty() {
        println!("Nothing else is reached.");
    }
    if !s.built_on.is_empty() {
        println!("\nNot edited, but built on a change. Read each one:");
        for v in &s.built_on {
            println!("{}\t{}\tvia {}", v.id, v.title, v.nodes.join(", "));
        }
    }
    // a rule of the whole product binds nearly every node: naming them all would bury the rest. What it may
    // contradict is rather another rule
    let of = s.rules.iter().filter(|r| r.changed);
    let wide: Vec<_> = of.filter(|r| r.binds.len() > NAMED).collect();
    let mut met: Vec<(&query::MetRule, Vec<&str>)> = vec![];
    for r in &wide {
        for m in &r.meets {
            match met.iter_mut().find(|x| x.0 == m) {
                Some(x) => x.1.push(&r.id),
                None => met.push((m, vec![&r.id])),
            }
        }
    }
    let mut cut = false;
    let mut names = |v: &[String]| match v.len() {
        0..=NAMED => v.join(", "),
        n => {
            cut = true;
            format!("{n} nodes")
        }
    };
    let (changed, linked): (Vec<_>, Vec<_>) = s.rules.iter().partition(|r| r.changed);
    for (title, binds, rules) in [
        ("Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:", "binds", changed),
        ("Rules that say the same but bind other nodes than before. Read these nodes against the rule:", "now binds", linked),
    ] {
        if !rules.is_empty() {
            println!("\n{title}");
        }
        for r in rules {
            for (what, nodes) in [(binds, &r.binds), ("no longer binds", &r.released)] {
                if !nodes.is_empty() {
                    println!("{}\t{}\t{what} {}", r.id, r.title, names(nodes));
                }
            }
        }
    }
    if !met.is_empty() {
        println!("\nOther rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?");
    }
    for (m, by) in &met {
        match by.len() == wide.len() {
            true => println!("{}\t{}", m.id, m.title),
            false => println!("{}\t{}\tonly with {}", m.id, m.title, by.join(", ")),
        }
    }
    if cut {
        println!(
            "\n(`--json` names every node; `ursus affected ID` those that the rule ID binds now)"
        );
    }
    if !s.changed.is_empty() {
        println!("\nBefore you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since {rev} --titles`");
    }
    Ok(())
}

fn outline(g: &Graph, nodes: &[usize], as_json: bool) {
    let o = query::outline(g, nodes);
    if as_json {
        return print_json(&o);
    }
    println!("# Nodes\n");
    for n in &o.nodes {
        let by = replaced(&n.superseded_by);
        println!(
            "{}{} [{}]: {}{by}",
            "  ".repeat(n.depth),
            n.id,
            n.ty,
            n.title
        );
    }
    if !o.rules.is_empty() {
        println!("\n# Rules that bind them\n");
    }
    for r in &o.rules {
        print_text("##", &r.rule);
        // a rule does not bind itself
        let others = o.nodes.iter().filter(|n| n.id != r.rule.id).count();
        let binds = match r.binds.len() {
            n if n == others => "all of them".to_owned(),
            0..=10 => r.binds.join(", "),
            n => format!("{n} of them (`ursus affected {}` names them)", r.rule.id),
        };
        println!("\nBinds: {binds}\n");
    }
    println!("This is an overview. Before you change or build a node, read it with `ursus context ID...`: its text and contracts are not above.");
}

/// Each check with what it must prove. The nodes are left out where they are clear.
fn print_own_checks(checks: &[query::Check], nodes: bool) {
    for c in checks {
        print_run(c, nodes);
        c.asserts.iter().for_each(|a| println!("  - {a}"));
    }
    if checks.is_empty() {
        println!("none");
    }
}

/// What to run, with the nodes as a comment that a shell skips. A check by hand is a comment altogether.
fn print_run(c: &query::Check, nodes: bool) {
    let ids = c.nodes.join(", ");
    match (c.by_hand, nodes) {
        (true, true) => println!("# By hand: {}  ({ids})", c.run.replace('\n', " ")),
        (true, false) => println!("# By hand: {}", c.run.replace('\n', " ")),
        (false, true) => println!("{}  # {ids}", c.run),
        (false, false) => println!("{}", c.run),
    }
}

fn checks(g: &Graph, ids: &[usize], as_json: bool) {
    let all = query::checks(g, ids);
    if as_json {
        return print_json(&all);
    }
    let alike = query::begin_alike(&all);
    let (own, rules): (Vec<_>, Vec<_>) = all.into_iter().partition(|c| c.own);
    println!("# Checks of the nodes\n");
    print_own_checks(&own, true);
    if !rules.is_empty() {
        println!("\n# Checks of the rules and contracts that bind them\n");
    }
    rules.iter().for_each(|c| print_run(c, true));
    if alike > 0 {
        println!("\n# {alike} of these commands begin alike. Where the tool takes several files or filters at once, run together what they select, above and below, in as few calls as it allows. Nothing they select may be left out.");
    }
}

/// `context --titles`
fn titles(g: &Graph, nodes: &[usize], root: Option<&str>, as_json: bool) {
    let r = query::reach(g, nodes, root);
    if as_json {
        return print_json(&r);
    }
    println!("# Nodes\n");
    for &i in nodes {
        let (n, v) = (&g.nodes[i], query::show(g, i));
        let groups = v.links_in.iter().filter(|l| l.edge == "contains");
        let mut links: Vec<String> = groups.map(|l| format!("in {}", l.id)).collect();
        let out = v.links_out.iter().filter(|l| l.edge != "contains");
        links.extend(out.map(|l| format!("{} {}", l.edge, l.id)));
        let links = match links.is_empty() {
            true => "no links".into(),
            false => links.join(", "),
        };
        let links = match lint::binds_nothing(g, i) {
            true => format!(
                "{links}; BINDS NOTHING: `ursus link {} constrains ID`",
                n.id
            ),
            false => links,
        };
        println!("{} [{}]: {} ({links})", n.id, n.ty, n.label);
    }
    let name = |t: &query::Text| format!("- {} [{}]: {}", t.id, t.ty, t.title);
    let hint = |t: &query::Text| {
        let found = r.piecemeal.iter().find(|p| p.id == t.id);
        found.map_or(String::new(), |p| {
            let root = root.expect("piecemeal only with a root");
            format!(
                "\n  linked to {} of {} features one by one. Does it hold for the whole product? Then link it once: `ursus link {} constrains {root}`",
                p.features.len(), p.of, p.id
            )
        })
    };
    if !r.rules.is_empty() {
        println!("\n# Rules that bind them (`ursus show ID` has the text)\n");
    }
    for x in &r.rules {
        let binds = match (x.misses.len(), x.binds.len()) {
            (0, _) => "binds all of them".to_owned(),
            (m, b) if m <= b => format!("binds all but {}", x.misses.join(", ")),
            _ => format!("binds only {}", x.binds.join(", ")),
        };
        println!(
            "{}{} ({binds}){}",
            name(&x.rule),
            replaced(&x.rule.superseded_by),
            hint(&x.rule)
        );
    }
    if !r.elsewhere.is_empty() {
        println!("\n# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)\n");
    }
    r.elsewhere
        .iter()
        .for_each(|t| println!("{}{}", name(t), hint(t)));
}

fn context(g: &Graph, nodes: &[usize], basis: bool, rule_titles: bool, as_json: bool) {
    let b = query::context(g, nodes, basis);
    if as_json {
        return print_json(&b);
    }
    let line = |label: &str, items: Vec<String>| {
        if !items.is_empty() {
            println!("{label}: {}", items.join(", "));
        }
    };
    let near = |v: &[query::Reached]| -> Vec<String> {
        let direct = v.iter().filter(|r| r.hops == 1);
        direct.map(|r| r.id.clone()).collect()
    };
    let titled = |v: &[query::Reached]| -> Vec<String> {
        v.iter()
            .map(|r| format!("{} ({})", r.id, r.title))
            .collect()
    };
    let mut in_basis = false;
    for c in &b.nodes {
        if c.basis && !in_basis {
            in_basis = true;
            println!("# Basis: what the nodes above depend on. Build what the code does not have yet, use the rest as it is\n");
        }
        print_text(if c.basis { "##" } else { "#" }, &c.node);
        println!();
        // the rules of a single node are all in the section below
        if b.nodes.len() > 1 {
            let mut rules: Vec<String> = vec![];
            if c.rules.iter().any(|r| b.shared.contains(&r.id)) {
                rules.push("the shared ones".into());
            }
            let own = c.rules.iter().filter(|r| !b.shared.contains(&r.id));
            rules.extend(own.map(|r| r.id.clone()));
            line("Rules", rules);
            line("In", near(&c.within));
        }
        line(
            "Implements",
            c.implements.iter().map(|r| r.id.clone()).collect(),
        );
        line("Depends on", near(&c.depends_on));
        line("Contains", near(&c.contains));
        println!();
    }
    let section = |title: &str, texts: &[&query::Text]| {
        if !texts.is_empty() {
            println!("# {title}\n");
        }
        for t in texts {
            print_text("##", t);
            println!();
        }
    };
    let (rules, contracts) = b.rules_and_contracts();
    if rule_titles {
        section("Binding: contracts", &contracts);
        if !rules.is_empty() {
            println!("# Binding: rules, by title (`ursus show ID` has the text)\n");
            for r in rules {
                println!(
                    "- {} [{}]: {}{}",
                    r.id,
                    r.ty,
                    r.title,
                    replaced(&r.superseded_by)
                );
            }
            println!();
        }
    } else {
        section(
            "Binding: rules and contracts",
            &b.binding.iter().collect::<Vec<_>>(),
        );
    }
    line(
        "Shared rules, which bind every node above",
        b.shared.clone(),
    );
    if !b.shared.is_empty() {
        println!();
    }
    section(
        "Built on: dependencies and their contracts. The graph does not say whether the code has them (if not: --basis)",
        &b.relied.iter().collect::<Vec<_>>(),
    );
    if !b.groups.is_empty() {
        println!("# Groups these nodes are in\n");
        for x in &b.groups {
            print_text("##", &x.node);
            match x.others.len() {
                0..=10 => line("\nOther work in it", titled(&x.others)),
                n => println!(
                    "\nOther work in it: {n} nodes (`ursus context {} --outline`)",
                    x.node.id
                ),
            }
            println!();
        }
    }
    line("Named or linked above but not included", titled(&b.named));
    println!("What to run when the work is done: the same command with `--checks`");
}

fn stats(g: &Graph, as_json: bool) {
    let s = query::stats(g);
    if as_json {
        print_json(&s);
        return;
    }
    println!(
        "nodes {}  edges {}  dangling {}",
        s.nodes, s.edges, s.dangling
    );
    println!("node types:");
    s.node_types
        .iter()
        .for_each(|(k, v)| println!("  {k}\t{v}"));
    println!("edge types:");
    s.edge_types
        .iter()
        .for_each(|(k, v)| println!("  {k}\t{v}"));
}

fn git(root: &Path, args: &[&str]) -> Result<String, String> {
    let o = std::process::Command::new("git")
        .arg("-C")
        .arg(root)
        .args(args)
        .output()
        .map_err(|e| format!("git: {e}"))?;
    if !o.status.success() {
        return Err(format!(
            "git {}: {}",
            args.join(" "),
            String::from_utf8_lossy(&o.stderr).trim()
        ));
    }
    Ok(String::from_utf8_lossy(&o.stdout).into_owned())
}

/// The root of the git repository around the graph, and the graph directory relative to it.
fn graph_in_repo(dir: &Path) -> Result<(PathBuf, String), String> {
    let real = |p: PathBuf| {
        p.canonicalize()
            .map_err(|e| format!("{}: {e}", p.display()))
    };
    let gdir = real(specdir::find_graph_dir(dir)?)?;
    let top = real(PathBuf::from(
        git(&gdir, &["rev-parse", "--show-toplevel"])?.trim(),
    ))?;
    let prefix = gdir
        .strip_prefix(&top)
        .map_err(|_| "the graph is outside the git repository".to_string())?
        .to_string_lossy()
        .into_owned();
    Ok((top, prefix))
}

/// `ursus sync`: every commit in `range` (or the staged change with a message file) that touches `code` must
/// touch the graph or carry a `Spec:` trailer. Exit 1 lists the offending commits.
fn sync(
    dir: &Path,
    range: Option<String>,
    code: &[String],
    staged: Option<PathBuf>,
) -> Result<u8, String> {
    let (top, prefix) = graph_in_repo(dir)?;
    // a misspelled path would match nothing and turn the check off
    for p in code {
        let known = top.join(p).exists()
            || git(&top, &["log", "-1", "--format=%h", "--", p]).is_ok_and(|s| !s.is_empty());
        if !known {
            return Err(format!(
                "--code {p}: no such path in the repository, now or earlier. Paths are relative to {}; a range of commits goes before --code",
                top.display()
            ));
        }
    }
    let lines = |s: String| s.lines().map(str::to_owned).collect::<Vec<_>>();
    // (label, files, message, the graph's index at that point: a node may be gone or renamed since)
    let mut changes: Vec<(String, Vec<String>, String, String)> = Vec::new();
    let index = top.join(&prefix).join("graph.json");
    if let Some(msg) = staged {
        let message: String = std::fs::read_to_string(&msg)
            .map_err(|e| format!("{}: {e}", msg.display()))?
            .lines()
            .filter(|l| !l.starts_with('#'))
            .collect::<Vec<_>>()
            .join("\n");
        changes.push((
            "staged change".into(),
            lines(git(&top, &["diff", "--cached", "--name-only"])?),
            message,
            std::fs::read_to_string(&index).map_err(|e| format!("{}: {e}", index.display()))?,
        ));
    } else {
        let range = range.unwrap_or_else(|| "HEAD^..HEAD".into());
        for c in lines(git(
            &top,
            &["rev-list", "--no-merges", "--reverse", &range],
        )?) {
            let files = lines(git(
                &top,
                &[
                    "diff-tree",
                    "--no-commit-id",
                    "--name-only",
                    "-r",
                    "--root",
                    &c,
                ],
            )?);
            let msg = git(&top, &["show", "-s", "--format=%B", &c])?;
            let subject = msg.lines().next().unwrap_or("").to_owned();
            // no index: the commit is older than the graph, so no id was known
            let path = format!("{c}:{}", Path::new(&prefix).join("graph.json").display());
            let then = git(&top, &["show", &path]).unwrap_or_default();
            changes.push((
                format!("{} {subject}", &c[..c.len().min(8)]),
                files,
                msg,
                then,
            ));
        }
    }
    let mut bad = 0;
    for (label, files, message, index) in &changes {
        let ids = ursus_core::sync::index_ids(index);
        let known = |id: &str| ids.iter().any(|i| i == id);
        if let Err(why) = ursus_core::sync::check_change(files, message, &prefix, code, &known) {
            eprintln!("{label}: {why}");
            bad += 1;
        }
    }
    println!(
        "{}: {} of {} change(s) break the spec/code rule",
        if bad == 0 { "ok" } else { "FAIL" },
        bad,
        changes.len()
    );
    Ok(u8::from(bad > 0))
}

fn run(cli: Cli, args: &ArgMatches) -> Result<u8, String> {
    if let Cmd::Init {
        id,
        title,
        description,
    } = cli.cmd
    {
        let spec = NodeSpec {
            id,
            ty: "feature".into(),
            title,
            text: Some(description),
            ..Default::default()
        };
        let root = Dir::init(&cli.graph.unwrap_or_else(|| ".".into()), spec.into_map())?;
        println!("started {}", root.display());
        return Ok(0);
    }
    let dir = &match cli.graph {
        Some(d) => d,
        None => specdir::discover(Path::new("."))?,
    };
    match cli.cmd {
        Cmd::Init { .. } => unreachable!("handled above"),
        Cmd::Check { strict } => {
            let r = validate::validate_dir(dir, strict)?;
            for (tag, list) in [("ERROR", &r.errors), ("WARN ", &r.warnings)] {
                for i in list {
                    eprintln!("{tag} [{}] {}", i.code, i.message);
                }
            }
            println!(
                "{}: {} error(s), {} warning(s)",
                if r.is_ok() { "ok" } else { "FAIL" },
                r.errors.len(),
                r.warnings.len()
            );
            return Ok(u8::from(!r.is_ok()));
        }
        Cmd::Show { id, json, checks } => show(&Graph::from_dir(dir)?, &id, checks, json)?,
        Cmd::Search { term } => {
            let g = Graph::from_dir(dir)?;
            let found = query::search(&g, &term);
            let some = found.first().is_some_and(|m| m.terms.len() < term.len());
            if found.is_empty() || some {
                let but = if some { "; these contain some:" } else { "" };
                eprintln!("no node contains {}{but}", term.join(" and "));
            }
            for m in &found {
                let n = &g.nodes[m.node];
                let mut line = format!("{}\t{}", n.id, n.label);
                match query::superseded_by(&g, m.node) {
                    by if by.is_empty() => {}
                    by => line += &format!("\t(superseded by {})", by.join(", ")),
                }
                if some {
                    line += &format!("\t(only {})", m.terms.join(", "));
                }
                println!("{line}");
            }
        }
        Cmd::Sync {
            range,
            code,
            staged,
        } => return sync(dir, range, &code, staged),
        Cmd::Context {
            id,
            outline: true,
            json,
            ..
        } => {
            let spec = SpecDir::open(dir)?;
            let g = Graph::from_spec(&spec)?;
            let nodes = match id.is_empty() {
                true => query::tops(&g, spec.root_node()),
                false => indices(&g, &id)?,
            };
            outline(&g, &nodes, json);
        }
        Cmd::Context {
            id,
            since,
            subtree,
            basis,
            checks: with_checks,
            rule_titles,
            titles: only_titles,
            json,
            ..
        } => {
            let spec = SpecDir::open(dir)?;
            let g = Graph::from_spec(&spec)?;
            let id = match &since {
                Some(rev) => query::since(&graph_at(dir, rev)?, &g).changed,
                None => id,
            };
            if let (Some(rev), true) = (&since, id.is_empty()) {
                eprintln!("no node is new or says something else than at {rev}");
            }
            let nodes = query::select(&g, &indices(&g, &id)?, subtree);
            match with_checks {
                true => checks(&g, &nodes, json),
                false if nodes.is_empty() && !json => {}
                false if only_titles => titles(&g, &nodes, spec.root_node(), json),
                false => context(&g, &nodes, basis, rule_titles, json),
            }
        }
        Cmd::Affected { id, since, json } => match since {
            Some(rev) => affected_since(dir, &rev, json)?,
            None => affected(&Graph::from_dir(dir)?, &id, json)?,
        },
        Cmd::New {
            ty,
            id,
            title,
            text,
            category,
            severity,
            rationale,
            constraints,
            parent,
            links,
            ..
        } => {
            let (mut verification, loose) = checks_arg(args);
            match &mut verification[..] {
                _ if loose.is_empty() => {}
                // a new node has no other check that they could be meant for
                [one] => one.asserts.splice(..0, loose).for_each(drop),
                _ => return Err(
                    "an --assert belongs to the --verification COMMAND before it; there is none"
                        .into(),
                ),
            }
            let spec = NodeSpec {
                id,
                ty,
                title,
                text: text_arg(text)?,
                category,
                severity,
                verification,
                rationale,
                constraints,
                links,
            };
            let (id, ty) = (spec.id.clone(), spec.ty.clone());
            let mut graph = Dir::open(dir)?;
            let made = graph.new_node(spec.into_map(), parent.as_deref());
            let rel = made.map_err(|e| match required_flags(&ty) {
                Some(flags) if e.starts_with("not a valid") => {
                    format!("{e}\n  a {ty} is made with --title {flags}")
                }
                _ => e,
            })?;
            println!("created {rel}");
            for (edge, to) in graph.missing(&id)? {
                eprintln!("note: {id} {edge} {to}: there is no node {to} yet. Create it, or `ursus unlink {id} {edge} {to}`; until then `ursus check` fails");
            }
            print_outside_root(dir, Some(&id))?;
        }
        Cmd::Edit {
            id,
            title,
            text,
            replace,
            constraints,
            drop_constraints,
            drop_verification,
            category,
            severity,
            rationale,
            ..
        } => {
            let (verification, asserts) = checks_arg(args);
            let new_text_only =
                text.is_some() && constraints.is_empty() && drop_constraints.is_empty();
            let change = NodeEdit {
                title,
                text: text_arg(text)?,
                replace: replace
                    .chunks(2)
                    .map(|p| (p[0].clone(), p[1].clone()))
                    .collect(),
                constraints,
                drop_constraints,
                verification,
                asserts,
                drop_verification,
                drop_asserts: drop_asserts_arg(args),
                category,
                severity,
                rationale,
            };
            let changed = Dir::open(dir)?.edit_node(&id, &change)?;
            println!("{}", if changed { "edited" } else { "no change" });
            // `show` prints both as one block, so the old rules are easily taken for part of the old text
            if new_text_only {
                let g = Graph::from_dir(dir)?;
                let kept = query::text(&g, node_idx(&g, &id)?).constraints;
                if !kept.is_empty() {
                    eprintln!(
                        "note: {id} keeps its constraints. Do they still hold beside the new text?"
                    );
                    kept.iter().for_each(|c| eprintln!("- {c}"));
                }
            }
        }
        Cmd::Link { from, edge, to } => {
            let added = Dir::open(dir)?.link(&from, &edge, &to)?;
            println!("{}", if added { "linked" } else { "already linked" });
        }
        Cmd::Unlink { from, edge, to } => {
            let removed = Dir::open(dir)?.unlink(&from, &edge, &to)?;
            println!("{}", if removed { "unlinked" } else { "no such link" });
        }
        Cmd::Root { id } => {
            let set = Dir::open(dir)?.set_root(&id)?;
            println!("{id} is {} the root", if set { "now" } else { "already" });
            print_outside_root(dir, None)?;
            let rules = query::feature_rules(&Graph::from_dir(dir)?, &id);
            if !rules.is_empty() {
                eprintln!("note: these rules bind single features. Read each (`ursus show ID`): does it hold for the whole product, features added later included? Then `ursus link RULE constrains {id}` and `ursus unlink` the feature");
            }
            for r in rules {
                eprintln!(
                    "- {} [{}]: {} (on {})",
                    r.id,
                    r.ty,
                    r.title,
                    r.features.join(", ")
                );
            }
        }
        Cmd::Remove { id, unlink } => {
            let r = Dir::open(dir)?.remove(&id, unlink)?;
            println!("removed {}", r.path);
            for (from, edge) in &r.unlinked {
                println!("unlinked {from} {edge} {id}");
            }
            for m in &r.ungrouped {
                println!("in no group any more: {m}");
            }
            print_mentions(dir, &id)?;
        }
        Cmd::Rename { old, new } => {
            let changed = Dir::open(dir)?.rename(&old, &new)?;
            println!("renamed {old} to {new}");
            changed
                .iter()
                .for_each(|n| println!("updated links of {n}"));
            print_mentions(dir, &old)?;
        }
        Cmd::Fmt { check } => {
            if check {
                let changed = Dir::open(dir)?.fmt_plan()?;
                changed.iter().for_each(|p| println!("would change {p}"));
                return Ok(u8::from(!changed.is_empty()));
            }
            let changed = Dir::open(dir)?.fmt()?;
            changed.iter().for_each(|p| println!("formatted {p}"));
            println!("{} file(s) changed", changed.len());
        }
        Cmd::Pin { id } => {
            let log = Dir::open(dir)?.pin(id.as_deref())?;
            for c in &log {
                let old = c.old.as_deref().unwrap_or("(none)");
                println!("{}: pin {} {old} -> {}", c.node, c.source, c.new);
            }
            println!("{} pin(s) set", log.len());
        }
        Cmd::Stats { json } => stats(&Graph::from_dir(dir)?, json),
        Cmd::Lint { strict } => {
            let spec = SpecDir::open(dir)?;
            let (found, c) = lint::lint_spec(&spec)?;
            for f in &found {
                println!("[{}] {}: {}", f.code, f.node, f.message);
            }
            println!("{} finding(s)", found.len());
            println!(
                "root: {}",
                spec.root_node().unwrap_or(
                    "none (`ursus root ID` names the feature that stands for the product; a rule on it binds everything in it)"
                )
            );
            println!("components: {} (largest {} node(s))", c.count, c.largest);
            for island in &c.islands {
                println!("island ({} node(s)): {}", island.len(), island.join(" "));
            }
            return Ok(u8::from(strict && !found.is_empty()));
        }
    }
    Ok(0)
}

fn main() -> ExitCode {
    let matches = Cli::command().get_matches();
    let cli = Cli::from_arg_matches(&matches).unwrap_or_else(|e| e.exit());
    let (_, args) = matches.subcommand().expect("required");
    match run(cli, args) {
        Ok(code) => ExitCode::from(code),
        Err(e) => {
            eprintln!("error: {e}");
            ExitCode::from(2)
        }
    }
}
