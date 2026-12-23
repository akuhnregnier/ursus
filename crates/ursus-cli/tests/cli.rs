//! End-to-end CLI tests against the golden example graphs and a scratch copy.
use assert_cmd::Command;
use std::path::{Path, PathBuf};

fn golden() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../ursus-core/tests/golden")
}
fn ursus() -> Command {
    Command::cargo_bin("ursus").unwrap()
}
fn out(cmd: &mut Command) -> String {
    String::from_utf8(cmd.output().unwrap().stdout).unwrap()
}
fn copy(from: &Path, to: &Path) {
    std::fs::create_dir_all(to).unwrap();
    for e in std::fs::read_dir(from).unwrap() {
        let e = e.unwrap();
        if e.file_type().unwrap().is_dir() {
            copy(&e.path(), &to.join(e.file_name()));
        } else {
            std::fs::copy(e.path(), to.join(e.file_name())).unwrap();
        }
    }
}

#[test]
fn check_exit_codes() {
    let g = golden();
    ursus()
        .args(["check", "--strict", "-g"])
        .arg(g.join("examples/03-layered-webapp"))
        .assert()
        .code(0);
    ursus()
        .args(["check", "-g"])
        .arg(g.join("graphs/cycle-2"))
        .assert()
        .code(1);
    ursus()
        .args(["check", "-g"])
        .arg(g.join("nope"))
        .assert()
        .code(2);
}

#[test]
fn read_commands_on_the_layered_example() {
    let g = golden().join("examples/03-layered-webapp");
    let stats = out(ursus().args(["stats", "-g"]).arg(&g));
    assert!(
        stats.contains("node types:") && stats.contains("depends_on"),
        "{stats}"
    );
    let first = std::fs::read_to_string(g.join("graph.json")).unwrap();
    let id = first
        .split("\"id\": \"")
        .nth(1)
        .unwrap()
        .split('"')
        .next()
        .unwrap()
        .to_owned();
    assert!(out(ursus().args(["show", &id, "-g"]).arg(&g)).contains(&id));
    assert!(out(ursus().args(["context", &id, "-g"]).arg(&g)).starts_with(&format!("# {id} [")));
    assert!(!out(ursus().args(["search", &id, "-g"]).arg(&g)).is_empty());
    ursus()
        .args(["show", "NOPE", "-g"])
        .arg(&g)
        .assert()
        .code(2);
}

#[test]
fn write_commands_keep_the_graph_strictly_valid() {
    let tmp = tempfile::tempdir().unwrap();
    let d = tmp.path().join("g");
    copy(&golden().join("examples/01-todo"), &d);
    let run = |args: &[&str]| {
        let mut c = ursus();
        c.args(args).arg("-g").arg(&d);
        c
    };
    run(&[
        "new",
        "feature",
        "ZED",
        "--title",
        "Zed feature",
        "--description",
        "Does zed things",
    ])
    .assert()
    .code(0);
    run(&[
        "new",
        "behavior",
        "ZED-01",
        "--title",
        "Zed works",
        "--expectation",
        "Zed does the zed thing.",
        "--verification",
        "just test zed",
        "--parent",
        "ZED",
    ])
    .assert()
    .code(0);
    run(&["new", "behavior", "BAD", "--title", "x"])
        .assert()
        .code(2);
    run(&["link", "ZED-01", "depends_on", "ZED"])
        .assert()
        .code(0);
    run(&["check", "--strict"]).assert().code(0);
    assert!(out(&mut run(&["context", "ZED-01"])).contains("ZED"));
    run(&["unlink", "ZED-01", "depends_on", "ZED"])
        .assert()
        .code(0);
    run(&["fmt", "--check"]).assert().code(0);
    run(&["check", "--strict"]).assert().code(0);
    let lint = out(&mut run(&["lint"]));
    assert!(lint.contains("finding(s)"), "{lint}");
    // ZED and ZED-01 are linked to each other only: a second component.
    assert!(lint.contains("components: 2 (largest "), "{lint}");
    assert!(lint.contains("island (2 node(s)): ZED ZED-01"), "{lint}");
}

#[test]
fn affected_lists_constrained_decided_and_dependents() {
    let g = golden().join("examples/03-layered-webapp");
    let lines = out(ursus().args(["affected", "DEC-DATA-01", "-g"]).arg(&g));
    assert!(lines.contains("constrained\tDATA\t0\t"), "{lines}");
    assert!(lines.contains("constrained\tRECIPES-01\t2\t"), "{lines}");
    assert!(
        !lines.contains("\tDEC-DATA-01\t"),
        "the node itself is excluded"
    );
    let json: serde_json::Value = serde_json::from_str(&out(ursus()
        .args(["affected", "DEC-DATA-01", "--json", "-g"])
        .arg(&g)))
    .unwrap();
    assert!(lines.contains("decided\tRECIPES\t1\t"), "{lines}");
    assert!(lines.contains("dependents\tFND-DB-01\t1\t"), "{lines}");
    let all = golden().join("graphs/valid-all-types");
    let impls = out(ursus().args(["affected", "DOM1", "-g"]).arg(&all));
    assert!(impls.contains("implementers\tB1\t1\t"), "{impls}");
    for k in ["constrained", "decided", "dependents"] {
        assert!(!json[k].as_array().unwrap().is_empty(), "{k}");
    }
    ursus()
        .args(["affected", "NOPE", "-g"])
        .arg(&g)
        .assert()
        .code(2);
    let both = out(ursus()
        .args(["affected", "DEC-DATA-01", "DATA", "-g"])
        .arg(&g));
    assert!(both.contains("constrained\tRECIPES-01\t2\t"), "{both}");
    assert!(!both.contains("\tDATA\t"), "a named node is not reached");
    let leaf = out(ursus()
        .args(["affected", "TODO-05", "-g"])
        .arg(golden().join("examples/01-todo")));
    assert_eq!(leaf, "nothing reached\n");
}

#[test]
fn affected_since_lists_what_the_edits_reach_and_nobody_edited() {
    let (tmp, run) = shop();
    let git = |args: &[&str]| {
        let o = std::process::Command::new("git")
            .arg("-C")
            .arg(tmp.path())
            .args(["-c", "user.name=t", "-c", "user.email=t@t"])
            .args(args)
            .output()
            .unwrap();
        assert!(o.status.success(), "{args:?}");
    };
    git(&["init", "-q"]);
    git(&["commit", "-q", "--allow-empty", "-m", "before the graph"]);
    git(&["add", "-A"]);
    git(&["commit", "-q", "-m", "base"]);
    let since = |rev: &str| run(&["affected", "--since", rev]);
    assert_eq!(
        since("HEAD"),
        (Some(0), "Nothing else is reached.\n".into())
    );
    assert!(since("HEAD^").1.contains("Changed: SHOP, LONE, SHOP-01"));
    let file = tmp.path().join("specgraph/nodes/behaviors/SHOP-01.json");
    let edit = |a: &str, b: &str| {
        let text = std::fs::read_to_string(&file).unwrap();
        assert!(text.contains(a));
        std::fs::write(&file, text.replace(a, b)).unwrap();
    };
    edit("run the test", "run another test");
    let (_, text) = since("HEAD");
    assert!(text.contains("binds no other node: SHOP-01"), "{text}");
    assert!(text.contains("Nothing else is reached."), "{text}");
    edit("listed by name", "listed by price");
    let (code, text) = since("HEAD");
    assert_eq!(code, Some(0));
    assert!(text.starts_with("Changed: SHOP-01\n"), "{text}");
    assert!(text.contains("SHOP-02\tGoods\tvia SHOP-01"), "{text}");
    assert_eq!(since("nope").0, Some(2));
    assert_eq!(run(&["affected"]).0, Some(2));
}

#[test]
fn sync_enforces_code_changes_carry_a_spec_change_or_trailer() {
    let tmp = tempfile::tempdir().unwrap();
    let repo = tmp.path();
    copy(
        &golden().join("examples/03-layered-webapp"),
        &repo.join("specgraph"),
    );
    let git = |args: &[&str]| {
        let o = std::process::Command::new("git")
            .arg("-C")
            .arg(repo)
            .args(["-c", "user.name=t", "-c", "user.email=t@t"])
            .args(args)
            .output()
            .unwrap();
        assert!(
            o.status.success(),
            "{args:?}: {}",
            String::from_utf8_lossy(&o.stderr)
        );
    };
    git(&["init", "-q"]);
    git(&["add", "-A"]);
    git(&["commit", "-q", "-m", "base"]);
    let commit = |file: &str, msg: &str| {
        std::fs::create_dir_all(repo.join("src")).unwrap();
        std::fs::write(repo.join(file), msg).unwrap();
        git(&["add", "-A"]);
        git(&["commit", "-q", "-m", msg]);
    };
    let sync = |extra: &[&str]| {
        ursus()
            .args(["sync", "--code", "src", "-g"])
            .arg(repo)
            .args(extra)
            .output()
            .unwrap()
    };
    commit("src/a.rs", "code only");
    // several paths after one --code; a path that never existed is an error, not a pass
    let codes = |args: &[&str]| {
        let mut c = ursus();
        c.arg("sync").args(args).arg("-g").arg(repo);
        c.output().unwrap()
    };
    let o = codes(&["HEAD^..HEAD", "--code", "specgraph", "src"]);
    assert_eq!(o.status.code(), Some(1));
    let o = codes(&["--code", "src", "scr"]);
    assert_eq!(o.status.code(), Some(2));
    assert!(String::from_utf8_lossy(&o.stderr).contains("--code scr: no such path"));
    let o = codes(&["--code", "src", "HEAD^..HEAD"]);
    assert!(String::from_utf8_lossy(&o.stderr).contains("goes before --code"));
    let o = sync(&[]);
    assert_eq!(o.status.code(), Some(1));
    assert!(String::from_utf8_lossy(&o.stderr).contains("code only"));
    commit("src/b.rs", "pin bump\n\nSpec: none (dependency bump)");
    assert_eq!(sync(&[]).status.code(), Some(0));
    commit("src/c.rs", "covered\n\nSpec: RECIPES-01");
    assert_eq!(sync(&[]).status.code(), Some(0));
    commit("src/d.rs", "bad id\n\nSpec: NOPE-1");
    assert_eq!(sync(&[]).status.code(), Some(1));
    assert_eq!(
        sync(&["HEAD~4..HEAD~3"]).status.code(),
        Some(1),
        "a range is checked commit by commit"
    );
    assert_eq!(sync(&["HEAD~3..HEAD~1"]).status.code(), Some(0));
    // a trailer is judged by the graph of its own commit: the node may go later
    commit("src/f.rs", "covered too\n\nSpec: RECIPES-02");
    ursus()
        .args(["remove", "RECIPES-02", "--unlink", "-g"])
        .arg(repo)
        .assert()
        .code(0);
    git(&["add", "-A"]);
    git(&["commit", "-q", "-m", "drop"]);
    assert_eq!(sync(&["HEAD~2..HEAD"]).status.code(), Some(0));
    commit("src/g.rs", "too late\n\nSpec: RECIPES-02");
    assert_eq!(sync(&[]).status.code(), Some(1));
    // staged mode: message file, staged files
    std::fs::write(repo.join("src/e.rs"), "x").unwrap();
    git(&["add", "-A"]);
    let msg = repo.join("MSG");
    std::fs::write(&msg, "wip\n# comment\n").unwrap();
    assert_eq!(
        sync(&["--staged", msg.to_str().unwrap()]).status.code(),
        Some(1)
    );
    std::fs::write(&msg, "wip\n\nSpec: none (typo)\n").unwrap();
    assert_eq!(
        sync(&["--staged", msg.to_str().unwrap()]).status.code(),
        Some(0)
    );
}

#[test]
fn init_starts_a_strictly_valid_graph_found_from_subdirectories() {
    let tmp = tempfile::tempdir().unwrap();
    let repo = tmp.path();
    let sub = repo.join("packages/web");
    std::fs::create_dir_all(&sub).unwrap();
    std::fs::create_dir(repo.join(".git")).unwrap();
    let run = |dir: &Path, args: &[&str]| {
        let o = ursus().current_dir(dir).args(args).output().unwrap();
        (
            o.status.code(),
            String::from_utf8_lossy(&[o.stdout, o.stderr].concat()).into_owned(),
        )
    };
    let init = ["init", "SHOP", "--title", "Shop", "--description"];
    let (code, text) = run(&sub, &["check"]);
    assert_eq!(code, Some(2));
    assert!(text.contains("ursus init"), "{text}");
    // an invalid first node leaves nothing behind
    assert_eq!(run(repo, &[&init[..], &[""]].concat()).0, Some(2));
    assert!(!repo.join("specgraph").exists());
    assert_eq!(
        run(repo, &[&init[..], &["Sells things."]].concat()).0,
        Some(0)
    );
    assert_eq!(run(&sub, &["check", "--strict"]).0, Some(0));
    assert_eq!(run(&sub, &["fmt", "--check"]).0, Some(0));
    assert!(run(&sub, &["show", "SHOP"]).1.contains("Sells things."));
    let (code, text) = run(repo, &[&init[..], &["Again."]].concat());
    assert_eq!(code, Some(2));
    assert!(text.contains("already holds a graph"), "{text}");
    // a graph above the repository root is not this repository's
    let inner = sub.join("vendored");
    std::fs::create_dir_all(inner.join(".git")).unwrap();
    assert_eq!(run(&inner, &["check"]).0, Some(2));
}

#[test]
fn context_prints_shared_rules_once_and_takes_a_subtree() {
    let g = golden().join("examples/03-layered-webapp");
    let ctx = |args: &[&str]| out(ursus().arg("context").args(args).arg("-g").arg(&g));
    let two = ctx(&["RECIPES-01", "RECIPES-02"]);
    assert_eq!(two.matches("DEC-DATA-01 [decision]:").count(), 1, "{two}");
    assert_eq!(
        two.matches("\"rationale\"").count(),
        two.matches("[decision]:").count()
    );
    let sub = ctx(&["RECIPES", "--subtree"]);
    assert!(sub.contains("# RECIPES-01 [behavior]:"), "{sub}");
    assert!(!ctx(&["RECIPES"]).contains("# RECIPES-01 [behavior]:"));
    let json: serde_json::Value =
        serde_json::from_str(&ctx(&["RECIPES-01", "RECIPES-02", "--json"])).unwrap();
    assert_eq!(json["nodes"].as_array().unwrap().len(), 2);
    assert!(!json["referenced"].as_array().unwrap().is_empty());
}

#[test]
fn context_says_what_the_code_may_not_have_and_prints_the_basis() {
    let (_tmp, run) = shop();
    let (_, text) = run(&["context", "SHOP-02"]);
    assert!(
        text.contains("does not say whether the code has them"),
        "{text}"
    );
    let (_, text) = run(&["context", "SHOP-02", "--basis"]);
    let basis = text.split("# Basis:").nth(1).expect("a basis");
    assert!(basis.contains("## SHOP-01 [behavior]"), "{text}");
    assert!(basis.contains("run the test"), "with verification: {text}");
}

#[test]
fn search_needs_every_term_marks_replaced_nodes_and_says_when_nothing_matches() {
    let g = golden().join("examples/04-decision-heavy");
    let run = |args: &[&str]| {
        let o = ursus().arg("search").args(args).arg("-g").arg(&g).output();
        let o = o.unwrap();
        assert_eq!(o.status.code(), Some(0));
        (
            String::from_utf8(o.stdout).unwrap(),
            String::from_utf8(o.stderr).unwrap(),
        )
    };
    let (text, _) = run(&["DEC-STORE-01"]);
    assert!(text.contains("(superseded by DEC-STORE-02)"), "{text}");
    let one = run(&["dec-store"]).0.lines().count();
    let both = run(&["dec-store", "01"]).0.lines().count();
    assert!(0 < both && both < one);
    let (text, err) = run(&["dec-store", "zzzqqq"]);
    assert_eq!(text, "");
    assert!(
        err.contains("no node contains dec-store and zzzqqq"),
        "{err}"
    );
}

#[cfg(unix)]
#[test]
fn a_closed_reader_ends_the_output_without_a_panic() {
    use std::process::Stdio;
    let mut child = std::process::Command::new(assert_cmd::cargo::cargo_bin("ursus"))
        .args(["context", "RECIPES-01", "-g"])
        .arg(golden().join("examples/03-layered-webapp"))
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .spawn()
        .unwrap();
    drop(child.stdout.take());
    let o = child.wait_with_output().unwrap();
    assert_eq!(o.status.code(), Some(141));
    assert!(
        o.stderr.is_empty(),
        "{}",
        String::from_utf8_lossy(&o.stderr)
    );
}

/// SHOP contains SHOP-01 and SHOP-02 (which depends on and names SHOP-01); LONE is another feature.
fn shop() -> (tempfile::TempDir, impl Fn(&[&str]) -> (Option<i32>, String)) {
    let tmp = tempfile::tempdir().unwrap();
    let dir = tmp.path().to_path_buf();
    let run = move |args: &[&str]| {
        let o = ursus().args(args).arg("-g").arg(&dir).output().unwrap();
        (
            o.status.code(),
            String::from_utf8_lossy(&[o.stdout, o.stderr].concat()).into_owned(),
        )
    };
    let ok = |args: &[&str]| {
        let (code, text) = run(args);
        assert_eq!(code, Some(0), "{args:?}: {text}");
    };
    ok(&[
        "init",
        "SHOP",
        "--title",
        "Shop",
        "--description",
        "Sells things.",
    ]);
    ok(&[
        "new",
        "feature",
        "LONE",
        "--title",
        "Lone",
        "--description",
        "Alone.",
    ]);
    ok(&["link", "LONE", "depends_on", "SHOP"]);
    for (id, text) in [
        ("SHOP-01", "Goods are listed by name."),
        ("SHOP-02", "Search filters the list of SHOP-01 by name."),
    ] {
        ok(&[
            "new",
            "behavior",
            id,
            "--title",
            "Goods",
            "--expectation",
            text,
            "--verification",
            "run the test",
            "--parent",
            "SHOP",
        ]);
    }
    ok(&["link", "SHOP-02", "depends_on", "SHOP-01"]);
    (tmp, run)
}

#[test]
fn remove_refuses_while_the_node_is_used_and_cleans_up() {
    let (tmp, run) = shop();
    let file = tmp.path().join("specgraph/nodes/behaviors/SHOP-01.json");
    let before = std::fs::read_to_string(tmp.path().join("specgraph/graph.json")).unwrap();
    let (code, text) = run(&["remove", "SHOP-01"]);
    assert_eq!(code, Some(2));
    assert!(text.contains("SHOP-02 depends_on SHOP-01"), "{text}");
    assert!(
        !text.contains("SHOP contains"),
        "a group does not hold a node: {text}"
    );
    assert!(file.exists());
    assert_eq!(
        before,
        std::fs::read_to_string(tmp.path().join("specgraph/graph.json")).unwrap()
    );
    let (code, text) = run(&["remove", "SHOP-01", "--unlink"]);
    assert_eq!(code, Some(0), "{text}");
    assert!(
        text.contains("text still names SHOP-01: SHOP-02 expectation"),
        "{text}"
    );
    assert!(!file.exists());
    assert_eq!(run(&["show", "SHOP-01"]).0, Some(2));
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    let (code, text) = run(&["remove", "SHOP", "--unlink"]);
    assert_eq!(code, Some(0), "{text}");
    assert!(text.contains("in no group any more: SHOP-02"), "{text}");
    assert_eq!(run(&["remove", "LONE"]).0, Some(0));
    assert_eq!(
        run(&["remove", "SHOP-02"]).0,
        Some(2),
        "the last node stays"
    );
}

#[test]
fn rename_moves_the_file_and_every_link() {
    let (tmp, run) = shop();
    let nodes = tmp.path().join("specgraph/nodes/behaviors");
    assert_eq!(run(&["rename", "SHOP-01", "SHOP-02"]).0, Some(2));
    // taken by a node of another type, so by another path
    assert_eq!(run(&["rename", "SHOP-01", "SHOP"]).0, Some(2));
    assert_eq!(run(&["rename", "SHOP-01", "lower"]).0, Some(2));
    assert!(nodes.join("SHOP-01.json").exists());
    let (code, text) = run(&["rename", "SHOP-01", "GOODS-LIST"]);
    assert_eq!(code, Some(0), "{text}");
    assert!(text.contains("updated links of SHOP\n"), "{text}");
    assert!(
        text.contains("text still names SHOP-01: SHOP-02 expectation"),
        "{text}"
    );
    assert!(!nodes.join("SHOP-01.json").exists() && nodes.join("GOODS-LIST.json").exists());
    let shown = run(&["show", "GOODS-LIST"]).1;
    assert!(
        shown.contains("contains\tSHOP\t") && shown.contains("depends_on\tSHOP-02\t"),
        "{shown}"
    );
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    assert_eq!(run(&["fmt", "--check"]).0, Some(0));
}

#[test]
fn remove_and_rename_keep_pins_hashes_and_root_in_step() {
    let tmp = tempfile::tempdir().unwrap();
    let d = tmp.path().join("g");
    copy(&golden().join("graphs/pin-valid"), &d);
    // these fixtures are never schema-validated and keep an old verification string; editing validates
    for id in ["B1", "B2"] {
        let f = d.join(format!("nodes/{id}.json"));
        let mut n: serde_json::Value =
            serde_json::from_str(&std::fs::read_to_string(&f).unwrap()).unwrap();
        n["verification"] = serde_json::json!([{"command": "run it"}]);
        std::fs::write(f, n.to_string()).unwrap();
    }
    let index = d.join("graph.json");
    let read = |p: &Path| -> serde_json::Value {
        serde_json::from_str(&std::fs::read_to_string(p).unwrap()).unwrap()
    };
    let mut g = read(&index);
    let ids: Vec<String> = g["nodes"]
        .as_array()
        .unwrap()
        .iter()
        .map(|n| n["id"].as_str().unwrap().to_owned())
        .collect();
    let node = |id: &str| read(&d.join(format!("nodes/{id}.json")));
    let user = ids.iter().find(|i| node(i)["pins"].is_array()).unwrap();
    let source = node(user)["pins"][0]["id"].as_str().unwrap().to_owned();
    g["root"] = serde_json::json!(source);
    std::fs::write(&index, g.to_string()).unwrap();
    let run = |args: &[&str]| {
        ursus()
            .args(args)
            .arg("-g")
            .arg(&d)
            .output()
            .unwrap()
            .status
            .code()
    };
    // (the fixture is made for the pin checks and breaks other rules)
    let stale = || {
        let o = ursus()
            .args(["check", "--strict", "-g"])
            .arg(&d)
            .output()
            .unwrap();
        String::from_utf8_lossy(&o.stderr).contains("pin_mismatch")
    };
    assert_eq!(run(&["fmt"]), Some(0));
    assert_eq!(run(&["pin"]), Some(0));
    assert!(!stale());
    assert_eq!(run(&["rename", &source, "SRC-NEW"]), Some(0));
    assert_eq!(read(&index)["root"], "SRC-NEW");
    assert_eq!(node(user)["pins"][0]["id"], "SRC-NEW");
    // the source file changed, so its pin is stale until someone says otherwise
    assert!(stale());
    assert_eq!(run(&["pin"]), Some(0));
    assert!(!stale());
    assert_eq!(
        run(&["remove", "SRC-NEW", "--unlink"]),
        Some(2),
        "the root stays"
    );
    let mut g = read(&index);
    g.as_object_mut().unwrap().remove("root");
    std::fs::write(&index, g.to_string()).unwrap();
    assert_eq!(run(&["remove", "SRC-NEW", "--unlink"]), Some(0));
    assert!(node(user).get("pins").is_none() && node(user).get("links").is_none());
}

#[test]
fn new_keeps_command_and_asserts_apart() {
    let (tmp, run) = shop();
    let new = |id: &str, more: &[&str]| {
        let mut a = vec![
            "new", "behavior", id, "--title", "Goods", "--parent", "SHOP",
        ];
        a.extend(["--expectation", "Goods can be sorted."]);
        a.extend(more);
        run(&a)
    };
    let checks = |id: &str| {
        let f = tmp
            .path()
            .join(format!("specgraph/nodes/behaviors/{id}.json"));
        let n: serde_json::Value =
            serde_json::from_str(&std::fs::read_to_string(f).unwrap()).unwrap();
        n["verification"].clone()
    };
    assert_eq!(
        new(
            "A-1",
            &[
                "--verification",
                "run a",
                "--assert",
                "by name",
                "--assert",
                "stable"
            ]
        )
        .0,
        Some(0)
    );
    assert_eq!(
        checks("A-1"),
        serde_json::json!([{"command": "run a", "asserts": ["by name", "stable"]}])
    );
    assert_eq!(
        new(
            "A-2",
            &["--verification", "run a", "--verification", "run b"]
        )
        .0,
        Some(0)
    );
    assert_eq!(
        checks("A-2"),
        serde_json::json!([{"command": "run a"}, {"command": "run b"}])
    );
    // which of the two would it belong to?
    let (code, text) = new(
        "A-3",
        &[
            "--verification",
            "run a",
            "--verification",
            "run b",
            "--assert",
            "x",
        ],
    );
    assert_eq!(code, Some(2));
    assert!(text.contains("exactly one verification"), "{text}");
    // a string is reported, not read
    let f = tmp.path().join("specgraph/nodes/behaviors/A-1.json");
    let mut n: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(&f).unwrap()).unwrap();
    n["verification"] = "run a".into();
    std::fs::write(&f, n.to_string()).unwrap();
    let (code, text) = run(&["check"]);
    assert_eq!(code, Some(1));
    assert!(text.contains("A-1") && text.contains("schema"), "{text}");
}

/// The web framework and the database of one layer: same category, nothing to resolve.
#[test]
fn unrelated_decisions_of_one_category_share_a_layer() {
    let (_tmp, run) = shop();
    let ok = |args: &[&str]| {
        let (code, text) = run(args);
        assert_eq!(code, Some(0), "{args:?}: {text}");
        text
    };
    ok(&[
        "new",
        "layer",
        "BASE",
        "--title",
        "Base",
        "--description",
        "Shared basis.",
    ]);
    for id in ["DEC-WEB", "DEC-DB"] {
        ok(&[
            "new",
            "decision",
            id,
            "--title",
            id,
            "--statement",
            "We use it.",
            "--category",
            "stack",
            "--verification",
            "run it",
            "--rationale",
            "Fits the team well.",
            "--parent",
            "BASE",
        ]);
    }
    ok(&["link", "SHOP", "depends_on", "BASE"]);
    ok(&["check", "--strict"]);
    let brief = ok(&["context", "SHOP-02"]);
    assert!(
        brief.contains("DEC-WEB") && brief.contains("DEC-DB"),
        "{brief}"
    );
}
