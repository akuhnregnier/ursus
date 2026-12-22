//! `ursus`: validate, inspect and edit a specgraph directory. Logic lives in `ursus-core`; this is argument
//! parsing and printing. Exit codes: 0 ok, 1 findings, 2 unreadable / bad usage.
use clap::{Parser, Subcommand};
use std::path::{Path, PathBuf};
use std::process::ExitCode;
use ursus_core::edit::{Dir, NodeSpec};
use ursus_core::query::{self, search_text};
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
    /// A node and its neighbours (links out and in).
    Show {
        id: String,
        #[arg(long)]
        json: bool,
    },
    /// Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`.
    Search { term: Vec<String> },
    /// Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature.
    Init {
        id: String,
        #[arg(long)]
        title: String,
        #[arg(long)]
        description: String,
    },
    /// What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they
    /// implement and depend on. Each node is printed once.
    Context {
        #[arg(required = true)]
        id: Vec<String>,
        /// Take each ID with everything it contains.
        #[arg(long)]
        subtree: bool,
        #[arg(long)]
        json: bool,
    },
    /// What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents.
    Affected {
        id: String,
        #[arg(long)]
        json: bool,
    },
    /// Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer.
    Sync {
        /// Commits to check (a git range); default: the last commit. Ignored with `--staged`.
        range: Option<String>,
        /// Repo-relative path prefix whose change needs a spec change (repeatable).
        #[arg(long, required = true)]
        code: Vec<String>,
        /// Check the staged changes against this commit message file instead of commits (a `commit-msg` hook).
        #[arg(long, value_name = "MSGFILE")]
        staged: Option<PathBuf>,
    },
    /// Create a node (validated against the schema before writing) and index it.
    New {
        /// Node type, e.g. feature, behavior, decision.
        ty: String,
        id: String,
        #[arg(long)]
        title: String,
        #[arg(long)]
        description: Option<String>,
        #[arg(long)]
        expectation: Option<String>,
        #[arg(long)]
        statement: Option<String>,
        #[arg(long)]
        category: Option<String>,
        #[arg(long)]
        severity: Option<String>,
        /// What to run to verify the node (repeatable).
        #[arg(long)]
        verification: Vec<String>,
        /// A property the verification must prove (repeatable; needs exactly one --verification).
        #[arg(long = "assert", value_name = "PROPERTY")]
        asserts: Vec<String>,
        #[arg(long)]
        rationale: Option<String>,
        /// Add `PARENT contains ID`.
        #[arg(long)]
        parent: Option<String>,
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
    /// Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands.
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

fn show(g: &Graph, id: &str, as_json: bool) -> Result<(), String> {
    let v = query::show(g, node_idx(g, id)?);
    if as_json {
        print_json(&v);
    } else {
        let mut d = v.node.clone();
        d.as_object_mut().map(|o| o.shift_remove("$schema"));
        print_json(&d);
        for (title, list) in [("links out", &v.links_out), ("linked from", &v.links_in)] {
            println!("--- {title}:");
            for l in list {
                println!("{}\t{}\t{}", l.edge, l.id, l.title);
            }
        }
        for (src, ty, tgt) in g.dangling.iter().filter(|d| d.0 == id) {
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

fn affected(g: &Graph, id: &str, as_json: bool) -> Result<(), String> {
    let a = query::affected(g, node_idx(g, id)?);
    if as_json {
        print_json(&a);
        return Ok(());
    }
    for (group, v) in [
        ("constrained", &a.constrained),
        ("decided", &a.decided),
        ("implementers", &a.implementers),
        ("dependents", &a.dependents),
    ] {
        for r in v {
            println!("{group}\t{}\t{}\t{}", r.id, r.hops, r.title);
        }
    }
    Ok(())
}

/// Heading and body (without what the heading or the lines below it say) of a node.
fn print_node(level: &str, n: &serde_json::Value) {
    let s = |k: &str| n[k].as_str().unwrap_or("");
    println!("{level} {} [{}]: {}\n", s("id"), s("type"), s("title"));
    let mut d = n.clone();
    if let Some(o) = d.as_object_mut() {
        for k in ["$schema", "id", "type", "title", "links"] {
            o.shift_remove(k);
        }
    }
    print_json(&d);
}

fn context(g: &Graph, ids: &[String], subtree: bool, as_json: bool) -> Result<(), String> {
    let wanted = ids
        .iter()
        .map(|id| node_idx(g, id))
        .collect::<Result<Vec<_>, _>>()?;
    let b = query::context(g, &query::select(g, &wanted, subtree));
    if as_json {
        print_json(&b);
        return Ok(());
    }
    let line = |label: &str, items: Vec<String>| {
        if !items.is_empty() {
            println!("{label}: {}", items.join(", "));
        }
    };
    let hops = |v: &[query::Reached]| -> Vec<String> {
        let far = |r: &query::Reached| match r.hops {
            1 => r.id.clone(),
            n => format!("{} ({n} hops)", r.id),
        };
        v.iter().map(far).collect()
    };
    let titled = |v: &[query::Reached]| -> Vec<String> {
        v.iter()
            .map(|r| format!("{} ({})", r.id, r.title))
            .collect()
    };
    for c in &b.nodes {
        print_node("#", &c.node);
        let rule = |r: &query::Rule| match r.via_layers.is_empty() {
            true => format!("{} [{}]", r.id, r.origin),
            false => format!("{} [{} via {}]", r.id, r.origin, r.via_layers.join(" > ")),
        };
        println!();
        line("Rules", c.rules.iter().map(rule).collect());
        line("Implements", hops(&c.implements));
        line("Depends on", hops(&c.depends_on));
        line("Within", hops(&c.within));
        line("Contains", titled(&c.contains));
        println!();
    }
    if !b.referenced.is_empty() {
        println!("# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on\n");
        for n in &b.referenced {
            print_node("##", n);
            println!();
        }
    }
    if !b.groups.is_empty() {
        println!("# Groups these nodes are in\n");
        for x in &b.groups {
            print_node("##", &x.node);
            line("\nAlso contains, not part of this brief", titled(&x.others));
            println!();
        }
    }
    line(
        "Named in the text above but not included",
        titled(&b.mentioned),
    );
    Ok(())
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

/// `ursus sync`: every commit in `range` (or the staged change with a message file) that touches `code` must
/// touch the graph or carry a `Spec:` trailer. Exit 1 lists the offending commits.
fn sync(
    dir: &Path,
    range: Option<String>,
    code: &[String],
    staged: Option<PathBuf>,
) -> Result<u8, String> {
    let gdir = ursus_core::specdir::find_graph_dir(dir)?
        .canonicalize()
        .map_err(|e| e.to_string())?;
    let top = PathBuf::from(git(&gdir, &["rev-parse", "--show-toplevel"])?.trim())
        .canonicalize()
        .map_err(|e| e.to_string())?;
    let prefix = gdir
        .strip_prefix(&top)
        .map_err(|_| "the graph is outside the git repository".to_string())?
        .to_string_lossy()
        .into_owned();
    let lines = |s: String| s.lines().map(str::to_owned).collect::<Vec<_>>();
    // (label, files, message, the graph's index at that point: a node may be gone or renamed since)
    let mut changes: Vec<(String, Vec<String>, String, String)> = Vec::new();
    let index = gdir.join("graph.json");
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

fn run(cli: Cli) -> Result<u8, String> {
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
            description: Some(description),
            ..Default::default()
        };
        let root = Dir::init(&cli.graph.unwrap_or_else(|| ".".into()), spec.into_map()?)?;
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
        Cmd::Show { id, json } => show(&Graph::from_dir(dir)?, &id, json)?,
        Cmd::Search { term } => {
            let g = Graph::from_dir(dir)?;
            let q = term.join(" ");
            g.nodes
                .iter()
                .filter(|n| search_text(n, &q))
                .for_each(|n| println!("{}\t{}", n.id, n.label));
        }
        Cmd::Sync {
            range,
            code,
            staged,
        } => return sync(dir, range, &code, staged),
        Cmd::Context { id, subtree, json } => context(&Graph::from_dir(dir)?, &id, subtree, json)?,
        Cmd::Affected { id, json } => affected(&Graph::from_dir(dir)?, &id, json)?,
        Cmd::New {
            ty,
            id,
            title,
            description,
            expectation,
            statement,
            category,
            severity,
            verification,
            asserts,
            rationale,
            parent,
        } => {
            let spec = NodeSpec {
                id,
                ty,
                title,
                description,
                expectation,
                statement,
                category,
                severity,
                verification,
                asserts,
                rationale,
            };
            let rel = Dir::open(dir)?.new_node(spec.into_map()?, parent.as_deref())?;
            println!("created {rel}");
        }
        Cmd::Link { from, edge, to } => {
            let added = Dir::open(dir)?.link(&from, &edge, &to)?;
            println!("{}", if added { "linked" } else { "already linked" });
        }
        Cmd::Unlink { from, edge, to } => {
            let removed = Dir::open(dir)?.unlink(&from, &edge, &to)?;
            println!("{}", if removed { "unlinked" } else { "no such link" });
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
            let (found, c) = lint::lint_spec(&SpecDir::open(dir)?)?;
            for f in &found {
                println!("[{}] {}: {}", f.code, f.node, f.message);
            }
            println!("{} finding(s)", found.len());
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
    match run(Cli::parse()) {
        Ok(code) => ExitCode::from(code),
        Err(e) => {
            eprintln!("error: {e}");
            ExitCode::from(2)
        }
    }
}
