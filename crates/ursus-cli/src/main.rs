//! `ursus`: validate, inspect and edit a specgraph directory. Logic lives in `ursus-core`; this is argument
//! parsing and printing. Exit codes: 0 ok, 1 findings, 2 unreadable / bad usage.
use clap::{Parser, Subcommand};
use serde_json::{json, Value};
use std::path::PathBuf;
use std::process::ExitCode;
use ursus_core::edit::{Dir, NodeSpec};
use ursus_core::query::{reachable, search_text, Direction};
use ursus_core::{effective_constraints, lint, propagated_decisions, validate, Graph, Origin};

#[derive(Parser)]
#[command(
    version,
    about = "Validate, inspect and edit a spec graph (graph.json + nodes/)"
)]
struct Cli {
    /// Directory holding graph.json, or a repo root holding specgraph/.
    #[arg(short, long, global = true, default_value = ".")]
    graph: PathBuf,
    #[command(subcommand)]
    cmd: Cmd,
}

#[derive(Subcommand)]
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
    /// What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies.
    Context {
        id: String,
        #[arg(long)]
        json: bool,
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
        /// Verification entry (repeatable; a behavior takes them joined into one string).
        #[arg(long)]
        verification: Vec<String>,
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
    /// Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins.
    Lint {
        /// Exit 1 when there are findings.
        #[arg(long)]
        strict: bool,
    },
}

fn body(n: &ursus_core::Node) -> String {
    ["statement", "expectation", "description"]
        .iter()
        .find_map(|k| n.data.get(k).and_then(Value::as_str))
        .unwrap_or("")
        .to_owned()
}

fn node_idx(g: &Graph, id: &str) -> Result<usize, String> {
    g.index_of(id).ok_or_else(|| format!("no node {id}"))
}

type Links = Vec<(String, String)>;

fn neighbours(g: &Graph, i: usize) -> (Links, Links) {
    let side = |out: bool| {
        let mut v: Vec<(String, String)> = g
            .edges
            .iter()
            .filter(|e| if out { e.from == i } else { e.to == i })
            .map(|e| {
                (
                    e.ty.clone(),
                    g.nodes[if out { e.to } else { e.from }].id.clone(),
                )
            })
            .collect();
        v.sort();
        v
    };
    (side(true), side(false))
}

fn show(g: &Graph, id: &str, as_json: bool) -> Result<(), String> {
    let i = node_idx(g, id)?;
    let (out, inc) = neighbours(g, i);
    let pair = |v: &[(String, String)]| -> Vec<Value> {
        v.iter()
            .map(|(t, n)| json!({"edge": t, "id": n, "title": g.nodes[g.index_of(n).unwrap()].label}))
            .collect()
    };
    if as_json {
        let v = json!({"node": g.nodes[i].data, "links_out": pair(&out), "links_in": pair(&inc)});
        println!("{}", serde_json::to_string_pretty(&v).unwrap());
    } else {
        let mut d = g.nodes[i].data.clone();
        d.as_object_mut().map(|o| o.shift_remove("$schema"));
        println!("{}", serde_json::to_string_pretty(&d).unwrap());
        for (title, list) in [("links out", &out), ("linked from", &inc)] {
            println!("--- {title}:");
            for (t, n) in list {
                println!("{t}\t{n}\t{}", g.nodes[g.index_of(n).unwrap()].label);
            }
        }
        for (src, ty, tgt) in g.dangling.iter().filter(|d| d.0 == id) {
            println!("--- dangling: {src} {ty} -> {tgt}");
        }
    }
    Ok(())
}

fn context(g: &Graph, id: &str, as_json: bool) -> Result<(), String> {
    let i = node_idx(g, id)?;
    let name = |j: usize| format!("{} ({})", g.nodes[j].id, g.nodes[j].label);
    let origin = |o: Origin| match o {
        Origin::Direct => "direct",
        Origin::Layer => "layer",
        Origin::DirectAndLayer => "direct+layer",
    };
    let cons = effective_constraints(g, i);
    let anc = reachable(g, i, &["contains".into()], Direction::In, None);
    let deps = reachable(g, i, &["depends_on".into()], Direction::Out, None);
    let decs = propagated_decisions(g, i);
    if as_json {
        let ids =
            |v: &[usize]| -> Vec<&str> { v.iter().map(|&l| g.nodes[l].id.as_str()).collect() };
        let v = json!({
            "node": g.nodes[i].data,
            "constraints": cons.iter().map(|c| json!({
                "source": g.nodes[c.source].id, "text": c.text, "origin": origin(c.origin),
                "inherited": c.inherited, "distance": c.distance, "via_layers": ids(&c.via_layers),
                "body": if c.text.is_some() { Value::Null } else { json!(body(&g.nodes[c.source])) },
            })).collect::<Vec<_>>(),
            "ancestors": anc.iter().map(|&(j, d)| json!({"id": g.nodes[j].id, "hops": d})).collect::<Vec<_>>(),
            "dependencies": deps.iter().map(|&(j, d)| json!({"id": g.nodes[j].id, "hops": d, "body": body(&g.nodes[j])})).collect::<Vec<_>>(),
            "layer_decisions": decs.iter().map(|d| json!({"id": g.nodes[d.decision].id, "distance": d.distance, "via_layers": ids(&d.via_layers)})).collect::<Vec<_>>(),
        });
        println!("{}", serde_json::to_string_pretty(&v).unwrap());
        return Ok(());
    }
    let n = &g.nodes[i];
    println!("# {} [{}]: {}\n", n.id, n.ty, n.label);
    let mut d = n.data.clone();
    if let Some(o) = d.as_object_mut() {
        for k in ["$schema", "id", "type", "title", "links"] {
            o.shift_remove(k);
        }
    }
    println!("{}\n", serde_json::to_string_pretty(&d).unwrap());
    println!("## Effective constraints ({})", cons.len());
    for c in &cons {
        let via = if c.via_layers.is_empty() {
            String::new()
        } else {
            format!(
                ", via {}",
                c.via_layers
                    .iter()
                    .map(|&l| g.nodes[l].id.clone())
                    .collect::<Vec<_>>()
                    .join(" > ")
            )
        };
        match &c.text {
            Some(t) => println!("- own: {t}"),
            None => println!(
                "- {} [{}{via}]: {}",
                name(c.source),
                origin(c.origin),
                body(&g.nodes[c.source])
            ),
        }
    }
    println!("\n## Contained in ({})", anc.len());
    for &(j, h) in &anc {
        println!("- {} [{h} hop(s)]", name(j));
    }
    println!("\n## Depends on, transitive ({})", deps.len());
    for &(j, h) in &deps {
        println!("- {} [{h} hop(s)]: {}", name(j), body(&g.nodes[j]));
    }
    if !decs.is_empty() {
        println!("\n## Decisions propagated through layers ({})", decs.len());
        for p in &decs {
            println!(
                "- {} [distance {}]: {}",
                name(p.decision),
                p.distance,
                body(&g.nodes[p.decision])
            );
        }
    }
    Ok(())
}

fn stats(g: &Graph, as_json: bool) {
    let count = |keys: Vec<&String>| {
        let mut m = std::collections::BTreeMap::new();
        for k in keys {
            *m.entry(k.clone()).or_insert(0usize) += 1;
        }
        m
    };
    let types = count(g.nodes.iter().map(|n| &n.ty).collect());
    let edges = count(g.edges.iter().map(|e| &e.ty).collect());
    if as_json {
        let v = json!({"nodes": g.nodes.len(), "edges": g.edges.len(), "dangling": g.dangling.len(),
                       "node_types": types, "edge_types": edges});
        println!("{}", serde_json::to_string_pretty(&v).unwrap());
        return;
    }
    println!(
        "nodes {}  edges {}  dangling {}",
        g.nodes.len(),
        g.edges.len(),
        g.dangling.len()
    );
    println!("node types:");
    types.iter().for_each(|(k, v)| println!("  {k}\t{v}"));
    println!("edge types:");
    edges.iter().for_each(|(k, v)| println!("  {k}\t{v}"));
}

fn run(cli: Cli) -> Result<u8, String> {
    let dir = &cli.graph;
    match cli.cmd {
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
        Cmd::Context { id, json } => context(&Graph::from_dir(dir)?, &id, json)?,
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
                rationale,
            };
            let rel = Dir::open(dir)?.new_node(spec.into_map(), parent.as_deref())?;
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
        Cmd::Fmt { check } => {
            if check {
                // Work on a copy so `--check` never touches the graph.
                let tmp = copy_to_temp(dir)?;
                let changed = Dir::open(&tmp)?.fmt()?;
                std::fs::remove_dir_all(&tmp).ok();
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
            let found = lint::lint_dir(dir)?;
            for f in &found {
                println!("[{}] {}: {}", f.code, f.node, f.message);
            }
            println!("{} finding(s)", found.len());
            let c = lint::components(&Graph::from_dir(dir)?);
            println!("components: {} (largest {} node(s))", c.count, c.largest);
            for island in &c.islands {
                println!("island ({} node(s)): {}", island.len(), island.join(" "));
            }
            return Ok(u8::from(strict && !found.is_empty()));
        }
    }
    Ok(0)
}

/// Copy graph.json and nodes/ (what `fmt` can touch) to a fresh temp dir.
fn copy_to_temp(dir: &std::path::Path) -> Result<PathBuf, String> {
    fn copy(from: &std::path::Path, to: &std::path::Path) -> std::io::Result<()> {
        std::fs::create_dir_all(to)?;
        for e in std::fs::read_dir(from)? {
            let e = e?;
            let t = to.join(e.file_name());
            if e.file_type()?.is_dir() {
                copy(&e.path(), &t)?;
            } else {
                std::fs::copy(e.path(), t)?;
            }
        }
        Ok(())
    }
    let src = ursus_core::specdir::find_graph_dir(dir)?;
    let tmp = std::env::temp_dir().join(format!("ursus-fmt-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&tmp);
    copy(&src, &tmp).map_err(|e| e.to_string())?;
    Ok(tmp)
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
