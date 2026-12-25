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
    // `context` takes the same nodes, and `affected` says so
    let context = |more: &[&str]| run(&[&["context", "--since"], more].concat());
    let all = ["context", "SHOP", "LONE", "SHOP-01", "SHOP-02"];
    assert_eq!(context(&["HEAD^"]), run(&all));
    let nothing = "no node is new or says something else than at HEAD\n";
    assert_eq!(context(&["HEAD"]), (Some(0), nothing.into()));
    assert!(!since("HEAD").1.contains("context"));
    for wrong in [&["HEAD", "SHOP"][..], &["HEAD", "--outline"], &["nope"]] {
        assert_eq!(context(wrong).0, Some(2), "{wrong:?}");
    }
    let file = tmp.path().join("specgraph/nodes/behaviors/SHOP-01.json");
    let edit = |a: &str, b: &str| {
        let text = std::fs::read_to_string(&file).unwrap();
        assert!(text.contains(a));
        std::fs::write(&file, text.replace(a, b)).unwrap();
    };
    edit("run the test", "run another test");
    let (_, text) = since("HEAD");
    assert!(text.contains("not in what they say: SHOP-01"), "{text}");
    assert!(text.contains("Nothing else is reached."), "{text}");
    edit("listed by name", "listed by price");
    let (code, text) = since("HEAD");
    assert_eq!(code, Some(0));
    assert!(text.starts_with("Changed: SHOP-01\n"), "{text}");
    assert!(text.contains("SHOP-02\tGoods\tvia SHOP-01"), "{text}");
    let next = "`ursus context --since HEAD --titles`\n";
    assert!(text.ends_with(next), "{text}");
    for flag in ["--rule-titles", "--titles", "--checks", "--json"] {
        let by_id = run(&["context", "SHOP-01", flag]);
        assert_eq!(context(&["HEAD", flag]), by_id);
        assert!(by_id.1.contains("SHOP-01"));
    }
    assert_eq!(since("nope").0, Some(2));
    assert_eq!(run(&["affected"]).0, Some(2));
    // a new rule on a group names few nodes and counts many
    git(&["commit", "-qam", "edited"]);
    let ok = |args: &[&str]| assert_eq!(run(args).0, Some(0), "{args:?}");
    let mut rule = vec!["new", "policy", "POL-1", "--title", "Fair", "--severity"];
    rule.extend([
        "hard",
        "--statement",
        "Be fair.",
        "--verification",
        "run it",
    ]);
    ok(&[&rule[..], &["--link", "constrains:SHOP"]].concat());
    let (_, text) = since("HEAD");
    assert!(
        text.contains("POL-1\tFair\tbinds SHOP, SHOP-01, SHOP-02\n"),
        "{text}"
    );
    let good = |id: &str| {
        let mut a = vec![
            "new", "behavior", id, "--title", "Goods", "--parent", "SHOP",
        ];
        a.extend(["--expectation", "Goods are sold.", "--verification", "run"]);
        ok(&a);
    };
    (10..20).for_each(|i| good(&format!("SHOP-{i}")));
    git(&["add", "-A"]);
    git(&["commit", "-qm", "rule"]);
    // a new rule for so many nodes: what it may contradict is named, not the nodes
    let mut wide = vec!["new", "policy", "POL-2", "--title", "Quick"];
    wide.extend(["--severity", "hard", "--text", "Be quick."]);
    wide.extend(["--verification", "time it", "--link", "constrains:SHOP"]);
    ok(&wide);
    let (_, text) = since("HEAD");
    assert!(text.contains("POL-2\tQuick\tbinds 13 nodes\n"), "{text}");
    assert!(text.contains("\nPOL-1\tFair\n"), "{text}");
    ok(&["remove", "POL-2", "--unlink"]);
    // the same rule on one more node: only that node
    ok(&["link", "POL-1", "constrains", "LONE"]);
    let (_, text) = since("HEAD");
    assert!(text.contains("POL-1\tFair\tnow binds LONE\n"), "{text}");
    assert!(!text.contains("nodes\n"), "{text}");
    ok(&["unlink", "POL-1", "constrains", "SHOP"]);
    let (_, text) = since("HEAD");
    assert!(text.contains("no longer binds 13 nodes\n"), "{text}");
    assert!(run(&["affected", "--since", "HEAD", "--json"])
        .1
        .contains("SHOP-19"));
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
    // the first feature is the root, and what it does not contain is pointed out
    let index = std::fs::read_to_string(repo.join("specgraph/graph.json")).unwrap();
    assert!(index.contains("\"root\": \"SHOP\""), "{index}");
    let feature = |id: &str, more: &[&str]| {
        let mut a = vec!["new", "feature", id, "--title", "Part"];
        a.extend(["--description", "A part."]);
        run(repo, &[&a[..], more].concat())
    };
    let (code, text) = feature("IN", &["--parent", "SHOP"]);
    assert_eq!((code, text.contains("note:")), (Some(0), false), "{text}");
    let (code, text) = feature("OUT", &["--link", "depends_on:IN"]);
    assert_eq!(code, Some(0), "{text}");
    assert!(
        text.contains("note: OUT: SHOP does not contain it"),
        "{text}"
    );
    let (code, text) = run(repo, &["lint", "--strict"]);
    assert_eq!(code, Some(1));
    assert!(text.contains("[outside_root] OUT:"), "{text}");
    assert!(!text.contains("[outside_root] IN:"), "{text}");
    let (code, text) = run(repo, &[&init[..], &["Again."]].concat());
    assert_eq!(code, Some(2));
    assert!(text.contains("already holds a graph"), "{text}");
    // a graph above the repository root is not this repository's
    let inner = sub.join("vendored");
    std::fs::create_dir_all(inner.join(".git")).unwrap();
    assert_eq!(run(&inner, &["check"]).0, Some(2));
}

#[test]
fn a_rule_linked_to_every_feature_is_suggested_for_the_product() {
    let (_tmp, run) = shop();
    let ok = |args: &[&str]| assert_eq!(run(args).0, Some(0), "{args:?}");
    assert_eq!(run(&["root", "SHOP"]).0, Some(0));
    for id in ["F1", "F2", "F3"] {
        let new = ["new", "feature", id, "--title", "Part", "--text", "A part."];
        ok(&[&new[..], &["--parent", "SHOP"]].concat());
    }
    let rule = ["new", "policy", "POL-9", "--title", "Fair", "--severity"];
    let more = ["hard", "--text", "Be fair.", "--verification", "ask"];
    let to = ["--link", "constrains:F1", "--link", "constrains:F2"];
    ok(&[&rule[..], &more, &to].concat());
    let said = "one by one. Does it hold for the whole product? Then link it once: `ursus link POL-9 constrains SHOP`\n";
    // where it binds, and where it is missing
    for id in ["F1", "F3"] {
        let (_, text) = run(&["context", "--titles", id]);
        assert!(text.contains(said), "{text}");
    }
    ok(&["link", "POL-9", "constrains", "SHOP"]);
    let (_, text) = run(&["context", "--titles", "F3"]);
    assert!(!text.contains("one by one"), "{text}");
}

#[test]
fn a_policy_that_is_only_filed_in_a_group_is_pointed_out() {
    let tmp = tempfile::tempdir().unwrap();
    let repo = tmp.path();
    let run = |args: &[&str]| {
        let o = ursus().args(args).current_dir(repo).output().unwrap();
        let text = [o.stdout, o.stderr].concat();
        (o.status.code(), String::from_utf8(text).unwrap())
    };
    let init = ["init", "APP", "--title", "App", "--description"];
    assert_eq!(run(&[&init[..], &["Sells things."]].concat()).0, Some(0));
    let new = ["new", "policy", "POL-1", "--parent", "APP", "--title"];
    let more = ["Quiet", "--text", "No sounds at all.", "--severity", "hard"];
    let check = ["--verification", "ears", "--assert", "quiet"];
    assert_eq!(run(&[&new[..], &more, &check].concat()).0, Some(0));
    let hint = "ursus link POL-1 constrains ID";
    let (code, text) = run(&["lint", "--strict"]);
    assert_eq!(code, Some(1), "{text}");
    assert!(text.contains("[binds_nothing] POL-1:") && text.contains(hint));
    let (_, text) = run(&["context", "--titles", "POL-1", "APP"]);
    assert!(text.contains("(in APP; BINDS NOTHING: "), "{text}");
    assert_eq!(text.matches(hint).count(), 1, "{text}");
    // it is advice: the graph stays valid
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    assert_eq!(run(&["link", "POL-1", "constrains", "APP"]).0, Some(0));
    assert_eq!(run(&["lint", "--strict"]).0, Some(0));
    let (_, text) = run(&["context", "--titles", "POL-1"]);
    assert!(!text.contains("BINDS NOTHING"), "{text}");

    // --verification names the check that loses the assert, whatever stands before it
    let second = ["edit", "POL-1", "--verification", "mouth", "--assert"];
    assert_eq!(run(&[&second[..], &["quiet"]].concat()).0, Some(0));
    let (code, text) = run(&["edit", "POL-1", "--drop-assert", "quiet"]);
    assert_eq!(code, Some(2), "{text}");
    assert!(text.contains("--verification COMMAND before the --drop-assert"));
    let drop = ["edit", "POL-1", "--verification", "mouth", "--drop-assert"];
    let (code, text) = run(&[&drop[..], &["quiet"]].concat());
    assert_eq!((code, text.trim()), (Some(0), "edited"));
    let (_, text) = run(&["show", "POL-1", "--checks"]);
    assert!(text.contains("ears\n  - quiet\nmouth\n"), "{text}");
}

#[test]
fn context_prints_shared_rules_once_and_takes_a_subtree() {
    let g = golden().join("examples/03-layered-webapp");
    let ctx = |args: &[&str]| out(ursus().arg("context").args(args).arg("-g").arg(&g));
    let two = ctx(&["RECIPES-01", "RECIPES-02"]);
    assert_eq!(two.matches("DEC-DATA-01 [decision]:").count(), 1, "{two}");
    // only what helps to build it
    for noise in ["verification", "rationale", "$schema", "\"links\""] {
        assert!(!two.contains(noise), "{noise}: {two}");
    }
    let sub = ctx(&["RECIPES", "--subtree"]);
    assert!(sub.contains("# RECIPES-01 [behavior]:"), "{sub}");
    assert!(!ctx(&["RECIPES"]).contains("# RECIPES-01 [behavior]:"));
    let json: serde_json::Value =
        serde_json::from_str(&ctx(&["RECIPES-01", "RECIPES-02", "--json"])).unwrap();
    assert_eq!(json["nodes"].as_array().unwrap().len(), 2);
    assert!(!json["binding"].as_array().unwrap().is_empty());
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
    assert!(basis.contains("Goods are listed by name."), "{text}");
}

#[test]
fn search_prefers_nodes_with_every_term_and_marks_replaced_ones() {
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
    let both = run(&["dec-store", "02"]).0.lines().count();
    assert!(0 < both && both < one);
    // no node has them all: those with some, the most terms first, and it says so
    let (text, err) = run(&["dec-store", "zzzqqq", "02"]);
    assert!(
        err.contains("no node contains dec-store and zzzqqq and 02; these contain some:"),
        "{err}"
    );
    let lines: Vec<&str> = text.lines().collect();
    let both_at = |l: &&str| l.ends_with("(only dec-store, 02)");
    assert_eq!(lines.iter().take_while(|l| both_at(l)).count(), both);
    assert!(lines.len() > both && !lines[both..].iter().any(both_at));
    let (text, err) = run(&["zzzqqq"]);
    assert_eq!(text, "");
    assert_eq!(err, "no node contains zzzqqq\n");
}

#[cfg(unix)]
#[test]
fn a_closed_reader_ends_the_output_without_a_panic() {
    // the shell makes the pipe: one made here is inherited for a moment by whatever another test starts just then
    let script = r#"{ sleep 0.3; "$0" context RECIPES-01 -g "$1"; echo "exit $?" >&2; } | :"#;
    let o = std::process::Command::new("sh")
        .args(["-c", script])
        .arg(assert_cmd::cargo::cargo_bin("ursus"))
        .arg(golden().join("examples/03-layered-webapp"))
        .output()
        .unwrap();
    assert_eq!(String::from_utf8_lossy(&o.stderr), "exit 141\n");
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
    assert_eq!(code, Some(2));
    assert!(text.contains("`ursus root ID`"), "{text}");
    let index = tmp.path().join("specgraph/graph.json");
    let mut g: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(&index).unwrap()).unwrap();
    g.as_object_mut().unwrap().remove("root");
    std::fs::write(&index, g.to_string()).unwrap();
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
    // an assert belongs to the check before it, wherever other flags stand
    let two = [
        "--verification",
        "run a",
        "--assert",
        "x",
        "--constraint",
        "Stable",
        "--assert",
        "y",
        "--verification",
        "run b",
        "--verification",
        "run c",
        "--assert",
        "--z",
    ];
    assert_eq!(new("A-3", &two).0, Some(0));
    assert_eq!(
        checks("A-3"),
        serde_json::json!([{"command": "run a", "asserts": ["x", "y"]}, {"command": "run b"}, {"command": "run c", "asserts": ["--z"]}])
    );
    // a single check may come after its asserts, else none is before them
    let after = ["--assert", "x", "--verification", "run a"];
    assert_eq!(new("A-4", &after).0, Some(0));
    assert_eq!(
        checks("A-4"),
        serde_json::json!([{"command": "run a", "asserts": ["x"]}])
    );
    let (code, text) = new("A-5", &[&after[..], &["--verification", "run b"]].concat());
    assert_eq!(code, Some(2));
    assert!(text.contains("--verification COMMAND before it"), "{text}");
    assert_eq!(run(&["show", "A-5"]).0, Some(2));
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

#[test]
fn new_takes_own_rules_and_links_and_writes_nothing_when_one_is_wrong() {
    let (tmp, run) = shop();
    let new = |id: &str, more: &[&str]| {
        let mut a = vec!["new", "behavior", id, "--title", "Sorting", "--expectation"];
        a.extend(["Goods can be sorted.", "--verification", "run it"]);
        run(&[&a[..], more].concat())
    };
    let file = |id: &str| {
        tmp.path()
            .join(format!("specgraph/nodes/behaviors/{id}.json"))
    };
    let (code, text) = new(
        "A-1",
        &[
            "--constraint",
            "At most 3 keys: a, b, c",
            "--constraint",
            "Stable",
            "--link",
            "depends_on:SHOP-01",
            "--link",
            "depends_on:SHOP-02",
            "--link",
            "constrains:LONE",
        ],
    );
    assert_eq!(code, Some(0), "{text}");
    let n: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(file("A-1")).unwrap()).unwrap();
    assert_eq!(
        n["constraints"],
        serde_json::json!(["At most 3 keys: a, b, c", "Stable"])
    );
    assert_eq!(
        n["links"],
        serde_json::json!({"depends_on": ["SHOP-01", "SHOP-02"], "constrains": ["LONE"]})
    );
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    for (link, why) in [
        ("needs:SHOP-01", "unknown edge type needs"),
        ("depends_on:A-2", "self links"),
        ("SHOP-01", "EDGE:TARGET"),
        (
            "implements:SHOP-01",
            "behavior A-2 must not implements behavior SHOP-01",
        ),
    ] {
        let (code, text) = new("A-2", &["--link", link]);
        assert_eq!(code, Some(2), "{link}");
        assert!(text.contains(why), "{link}: {text}");
        assert!(!file("A-2").exists());
    }
    assert_eq!(run(&["show", "A-2"]).0, Some(2));
}

#[test]
fn a_new_node_may_link_to_one_that_is_created_later() {
    let (_tmp, run) = shop();
    let new = |ty: &str, id: &str, more: &[&str]| {
        let text = if ty == "behavior" {
            "--expectation"
        } else {
            "--statement"
        };
        let a = ["new", ty, id, "--title", "Sorting", text];
        let b = ["Goods can be sorted.", "--verification", "run it"];
        run(&[&a[..], &b, more].concat())
    };
    let waiting = ["--link", "implements:LATER", "--link", "depends_on:TYPO"];
    let (code, text) = new("behavior", "A-1", &waiting);
    assert_eq!(code, Some(0), "{text}");
    assert!(
        text.contains("A-1 implements LATER: there is no node LATER yet"),
        "{text}"
    );
    assert_eq!(run(&["check"]).0, Some(1));
    // the type is checked when the node comes: a behavior can't be implemented
    let (code, text) = new("behavior", "LATER", &[]);
    assert_eq!(code, Some(2), "{text}");
    assert!(text.contains("A-1 already links to LATER"), "{text}");
    assert_eq!(run(&["show", "LATER"]).0, Some(2));
    let (code, text) = new("domain", "LATER", &[]);
    assert_eq!((code, text.contains("note:")), (Some(0), false), "{text}");
    // a link to nothing can be taken back; other links are still not made to nothing
    assert_eq!(run(&["unlink", "A-1", "depends_on", "NOPE"]).0, Some(2));
    assert_eq!(run(&["unlink", "A-1", "depends_on", "TYPO"]).0, Some(0));
    assert_eq!(run(&["link", "A-1", "depends_on", "TYPO"]).0, Some(2));
    let (code, text) = run(&["check"]);
    assert_eq!(code, Some(0), "{text}");
}

#[test]
fn new_takes_the_text_under_any_of_its_names_and_lists_the_flags_that_are_missing() {
    let (tmp, run) = shop();
    let names = ["text", "description", "expectation", "statement"];
    for (k, (ty, field)) in [
        ("domain", "statement"),
        ("behavior", "expectation"),
        ("feature", "description"),
    ]
    .into_iter()
    .enumerate()
    {
        for name in names {
            let (id, flag) = (format!("X{k}-{}", name.to_uppercase()), format!("--{name}"));
            let mut a = vec![
                "new",
                ty,
                &id,
                "--title",
                "Some title",
                &flag,
                "Some long text",
            ];
            if ty != "feature" {
                a.extend(["--verification", "run it"]);
            }
            let (code, text) = run(&a);
            assert_eq!(code, Some(0), "{text}");
            let file = text.lines().find_map(|l| l.strip_prefix("created "));
            let file = tmp.path().join("specgraph").join(file.unwrap());
            let n: serde_json::Value =
                serde_json::from_str(&std::fs::read_to_string(file).unwrap()).unwrap();
            assert_eq!(n[field], "Some long text");
        }
    }
    let (code, text) = run(&[
        "new",
        "policy",
        "X-1",
        "--title",
        "Some title",
        "--text",
        "Some text",
    ]);
    assert_eq!(code, Some(2), "{text}");
    let hint = "a policy is made with --title --text --severity --verification\n";
    assert!(text.contains(hint), "{text}");
    assert!(!text.contains("False schema"), "{text}");
    // from stdin
    ursus()
        .args([
            "new",
            "feature",
            "X-2",
            "--title",
            "Some title",
            "--text",
            "-",
            "-g",
        ])
        .arg(tmp.path())
        .write_stdin("With `ticks`.\n")
        .assert()
        .code(0);
    assert!(run(&["show", "X-2"]).1.contains("\nWith `ticks`.\n"));
}

#[test]
fn show_takes_several_ids() {
    let (_tmp, run) = shop();
    let one = |id: &str| run(&["show", id]).1;
    let both = run(&["show", "SHOP-02", "SHOP-01"]);
    assert_eq!(both.0, Some(0));
    assert_eq!(both.1, format!("{}\n{}", one("SHOP-02"), one("SHOP-01")));
    let json = |a: &[&str]| -> serde_json::Value { serde_json::from_str(&run(a).1).unwrap() };
    assert_eq!(
        json(&["show", "SHOP-02", "SHOP-01", "--json"]),
        serde_json::json!([
            json(&["show", "SHOP-02", "--json"]),
            json(&["show", "SHOP-01", "--json"])
        ])
    );
    let (_, text) = run(&["show", "SHOP-02", "SHOP-01", "--checks"]);
    let checks = |id: &str| format!("# {id} [behavior]: Goods\n\nrun the test\n");
    assert_eq!(
        text,
        format!("{}\n{}", checks("SHOP-02"), checks("SHOP-01"))
    );
    assert!(run(&["show", "SHOP", "--checks"]).1.ends_with("\n\nnone\n"));
    assert!(!one("SHOP-01").contains("run the test"));
    let (code, text) = run(&["show", "SHOP-01", "NOPE"]);
    assert_eq!((code, text.contains("SHOP-01")), (Some(2), false), "{text}");
    assert_eq!(run(&["show"]).0, Some(2));
}

/// The texts of a node are told apart, and a check without a command is a line that a shell skips.
#[test]
fn constraints_and_checks_by_hand_are_marked() {
    let (tmp, run) = shop();
    let ok = |a: &[&str]| {
        let (code, text) = run(a);
        assert_eq!(code, Some(0), "{text}");
        text
    };
    assert!(!ok(&["show", "SHOP-01"]).contains("Constraints:"));
    ok(&["edit", "SHOP-01", "--constraint", "cash only"]);
    for args in [["show", "SHOP-01"], ["context", "SHOP-01"]] {
        let text = ok(&args);
        assert!(text.contains("\nConstraints:\n- cash only\n"), "{text}");
    }
    let file = walk(tmp.path(), "SHOP-01.json");
    let mut node: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(&file).unwrap()).unwrap();
    node["verification"] =
        serde_json::json!([{"kind": "observation", "description": "the sign\nis lit"}]);
    std::fs::write(&file, node.to_string()).unwrap();
    let text = ok(&["show", "SHOP-01", "--checks"]);
    assert!(text.ends_with("\n\n# By hand: the sign is lit\n"), "{text}");
    let text = ok(&["context", "SHOP-01", "--checks"]);
    assert!(
        text.contains("\n# By hand: the sign is lit  (SHOP-01)\n"),
        "{text}"
    );
}

fn walk(dir: &Path, name: &str) -> PathBuf {
    let find = |d: &Path| -> Option<PathBuf> {
        let mut todo = vec![d.to_path_buf()];
        while let Some(d) = todo.pop() {
            for e in std::fs::read_dir(d).unwrap().map(|e| e.unwrap().path()) {
                match e.is_dir() {
                    true => todo.push(e),
                    false if e.ends_with(name) => return Some(e),
                    false => {}
                }
            }
        }
        None
    };
    find(dir).unwrap()
}

/// The help is what agents read first: following it for a type gives a valid node, leaving one flag out does not.
#[test]
fn new_help_names_what_each_type_requires() {
    let help = out(ursus().args(["new", "--help"]));
    let part = help
        .split("Required besides --title, by type:")
        .nth(1)
        .unwrap();
    let mut types = vec![];
    let mut pending: Vec<String> = vec![];
    let (_tmp, run) = shop();
    for line in part.lines() {
        let (names, flags) = line.split_at(line.find("--").unwrap_or(line.len()));
        if names.trim_start().starts_with("artifact") {
            types.push("artifact".to_owned());
            continue;
        }
        let names = names.split([',', ' ']).filter(|w| !w.is_empty());
        pending.extend(names.map(str::to_owned));
        let flags: Vec<&str> = flags.split_whitespace().collect();
        if flags.is_empty() {
            continue;
        }
        for (k, ty) in pending.drain(..).enumerate() {
            let make = |id: &str, without: Option<&str>| {
                let mut a = vec!["new", &ty, id, "--title", "Some title"];
                for f in flags.iter().filter(|f| Some(**f) != without) {
                    a.extend([
                        *f,
                        match *f {
                            "--category" => "stack",
                            "--severity" => "hard",
                            _ => "long enough text",
                        },
                    ]);
                }
                run(&a)
            };
            let id = format!("T{}-{k}", types.len());
            for f in &flags {
                assert_eq!(make(&id, Some(f)).0, Some(2), "{ty} without {f}");
            }
            let (code, text) = make(&id, None);
            assert_eq!(code, Some(0), "{ty}: {text}");
            types.push(ty);
        }
    }
    types.sort();
    let mut all: Vec<&str> = ursus_core::vocab::NODE_TYPES
        .iter()
        .map(|t| t.name)
        .collect();
    all.sort();
    assert_eq!(types, all);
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

#[test]
fn links_that_check_rejects_are_refused_and_can_be_taken_back() {
    let (tmp, run) = shop();
    let policy = |id: &str| {
        let a = ["new", "policy", id, "--title", "Quiet", "--statement"];
        let b = [
            "No sounds.",
            "--severity",
            "hard",
            "--verification",
            "run it",
        ];
        run(&[&a[..], &b, &["--link", "constrains:SHOP"]].concat())
    };
    assert_eq!(policy("POL-QUIET").0, Some(0));
    let file = tmp.path().join("specgraph/nodes/behaviors/SHOP-01.json");
    let before = std::fs::read_to_string(&file).unwrap();
    let (code, text) = run(&["link", "SHOP-01", "implements", "POL-QUIET"]);
    assert_eq!(code, Some(2), "{text}");
    for part in [
        "behavior SHOP-01 must not implements policy POL-QUIET",
        "behavior -> domain",
        "POL-QUIET constrains SHOP-01",
    ] {
        assert!(text.contains(part), "{part}: {text}");
    }
    assert_eq!(std::fs::read_to_string(&file).unwrap(), before);
    assert_eq!(
        run(&["link", "SHOP-01", "verified_by", "POL-QUIET"]).0,
        Some(0)
    );
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    // written by hand: check names it, unlink takes it out
    let mut n: serde_json::Value = serde_json::from_str(&before).unwrap();
    n["links"]["implements"] = serde_json::json!(["POL-QUIET"]);
    std::fs::write(&file, n.to_string()).unwrap();
    let (code, text) = run(&["check"]);
    assert_eq!(
        (code, text.contains("implements_invalid")),
        (Some(1), true),
        "{text}"
    );
    assert_eq!(
        run(&["unlink", "SHOP-01", "implements", "POL-QUIET"]).0,
        Some(0)
    );
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
}

#[test]
fn root_names_the_product_of_a_graph_that_has_none() {
    let (tmp, run) = shop();
    let index = tmp.path().join("specgraph/graph.json");
    let read = || -> serde_json::Value {
        serde_json::from_str(&std::fs::read_to_string(&index).unwrap()).unwrap()
    };
    let mut without = read();
    without.as_object_mut().unwrap().shift_remove("root");
    std::fs::write(&index, without.to_string()).unwrap();
    assert_eq!(run(&["fmt"]).0, Some(0));
    // said, but no finding: a graph is valid without a root
    let text = run(&["lint"]).1;
    assert!(text.contains("root: none (`ursus root ID`"), "{text}");
    assert!(!text.contains("[outside_root]"), "{text}");

    let part = ["new", "feature", "OUT", "--title", "Outside"];
    let more = ["--description", "Apart.", "--link", "depends_on:SHOP-01"];
    assert_eq!(run(&[&part[..], &more].concat()).0, Some(0));
    for (id, why) in [("NOPE", "no node NOPE"), ("SHOP-01", "is a behavior")] {
        let (code, text) = run(&["root", id]);
        assert_eq!((code, text.contains(why)), (Some(2), true), "{text}");
        assert!(read().get("root").is_none());
    }
    let (code, text) = run(&["root", "SHOP"]);
    assert_eq!(code, Some(0), "{text}");
    assert!(text.contains("SHOP is now the root"), "{text}");
    assert!(
        text.contains("note: OUT: SHOP does not contain it"),
        "{text}"
    );
    assert_eq!(read()["root"], "SHOP");
    assert!(!text.contains("single features"), "{text}");
    // a rule on a part of the product: is it one for all of it?
    let rule = ["new", "policy", "POL-9", "--title", "Fair", "--severity"];
    let more = ["hard", "--text", "Be fair.", "--verification", "ask"];
    let to = ["--link", "constrains:OUT"];
    assert_eq!(run(&[&rule[..], &more, &to].concat()).0, Some(0));
    let (_, text) = run(&["root", "SHOP"]);
    assert!(text.contains("- POL-9 [policy]: Fair (on OUT)\n"), "{text}");
    assert!(text.contains("note: these rules bind single features."));
    assert_eq!(run(&["remove", "POL-9", "--unlink"]).0, Some(0));
    assert_eq!(run(&["fmt", "--check"]).0, Some(0));
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    assert!(run(&["lint"]).1.contains("root: SHOP\n"));
    assert!(run(&["root", "SHOP"]).1.contains("already the root"));
    // another one takes over, and only then can the first be removed
    assert_eq!(run(&["remove", "SHOP", "--unlink"]).0, Some(2));
    assert_eq!(run(&["root", "OUT"]).0, Some(0));
    assert_eq!(read()["root"], "OUT");
    assert_eq!(run(&["remove", "SHOP", "--unlink"]).0, Some(0));
}

#[test]
fn edit_changes_a_node_and_keeps_the_graph_valid() {
    let (tmp, run) = shop();
    let long = [
        "--constraint",
        "Sold out goods too.",
        "--verification",
        "run the test",
    ];
    let args = [
        &["edit", "SHOP-01"],
        &long[..],
        &["--assert", "sold out goods are there"],
    ]
    .concat();
    assert_eq!(run(&args), (Some(0), "edited\n".to_owned()));
    let by = [
        "edit",
        "SHOP-01",
        "--replace",
        "listed by name",
        "listed by price",
    ];
    assert_eq!(run(&by).1, "edited\n");
    let (_, text) = run(&["show", "SHOP-01"]);
    assert!(text.contains("listed by price"), "{text}");
    assert!(text.contains("- Sold out goods too."), "{text}");
    let (_, text) = run(&["context", "SHOP-01", "--checks"]);
    assert!(text.contains("- sold out goods are there"), "{text}");
    // asserts reach the only check without its command, and the text has its other names here too
    let more = ["edit", "SHOP-01", "--assert", "in any order"];
    assert_eq!(run(&more).1, "edited\n");
    assert_eq!(run(&more).1, "no change\n");
    let (_, text) = run(&["show", "SHOP-01", "--checks"]);
    assert!(
        text.ends_with("run the test\n  - sold out goods are there\n  - in any order\n"),
        "{text}"
    );
    // an assert in front of a further check could be meant for either
    let either = |first: &[&str]| {
        let a = [
            "edit",
            "SHOP-01",
            "--assert",
            "x",
            "--verification",
            "run b",
        ];
        run(&[&a, first].concat())
    };
    let (code, why) = either(&[]);
    assert_eq!(
        (code, why.contains("has 2 checks")),
        (Some(2), true),
        "{why}"
    );
    assert_eq!(run(&["show", "SHOP-01", "--checks"]).1, text);
    // not when the further one replaces the other
    assert_eq!(either(&["--drop-verification", "run the test"]).0, Some(0));
    let (_, text) = run(&["show", "SHOP-01", "--checks"]);
    assert!(text.ends_with("\n\nrun b\n  - x\n"), "{text}");
    // a command changes in place
    let command = ["edit", "SHOP-01", "--replace", "run b", "run c"];
    assert_eq!(run(&command).0, Some(0));
    let (_, text) = run(&["show", "SHOP-01", "--checks"]);
    assert!(text.ends_with("\n\nrun c\n  - x\n"), "{text}");
    // a text may start with dashes
    let dashes = ["edit", "SHOP-01", "--constraint", "--all lists everything."];
    assert_eq!(run(&dashes).0, Some(0));
    // the passage is gone, nothing to change, no such node
    assert_eq!(run(&by).0, Some(2));
    assert_eq!(run(&["edit", "SHOP-01"]).0, Some(2));
    assert_eq!(run(&["edit", "NOPE", "--title", "Other"]).0, Some(2));
    // long text without quoting trouble
    let done = ursus()
        .args(["edit", "SHOP-01", "--text", "-", "-g"])
        .arg(tmp.path())
        .write_stdin("Goods with `ticks` and \"quotes\".\n")
        .assert()
        .code(0);
    let said = String::from_utf8_lossy(&done.get_output().stderr).into_owned();
    assert!(
        said.ends_with("\n- Sold out goods too.\n- --all lists everything.\n"),
        "{said}"
    );
    // no reminder where the rules were looked at, or for another part
    for more in [["--constraint", "New."], ["--title", "Other goods"]] {
        let text = match more[0] {
            "--title" => &[][..],
            _ => &["--text", "Goods are sold."],
        };
        let (_, said) = run(&[&["edit", "SHOP-01"], text, &more].concat());
        assert_eq!(said, "edited\n");
    }
    run(&[
        "edit",
        "SHOP-01",
        "--text",
        "Goods with `ticks` and \"quotes\".",
    ]);
    let (_, text) = run(&["show", "SHOP-01"]);
    assert!(
        text.contains("Goods with `ticks` and \"quotes\".\n"),
        "{text}"
    );
    assert_eq!(run(&["check", "--strict"]).0, Some(0));
    assert_eq!(run(&["fmt", "--check"]).0, Some(0));
}

#[test]
fn context_names_shared_rules_once_and_outlines_a_product() {
    let (_tmp, run) = shop();
    let policy = |id: &str, to: &str| {
        let a = ["new", "policy", id, "--title", "Quiet", "--statement"];
        let b = ["No sounds.", "--severity", "hard", "--verification", "ears"];
        assert_eq!(run(&[&a[..], &b, &["--link", to]].concat()).0, Some(0));
    };
    policy("POL-ALL", "constrains:SHOP");
    policy("POL-ONE", "constrains:SHOP-01");
    let (_, text) = run(&["context", "SHOP-01", "SHOP-02"]);
    assert!(text.contains("Rules: the shared ones, POL-ONE\n"), "{text}");
    assert!(text.contains("bind every node above: POL-ALL\n"), "{text}");
    assert!(text.contains("Rules: the shared ones\n"), "{text}");
    assert_eq!(
        text.matches("## POL-ALL [policy, hard]").count(),
        1,
        "{text}"
    );
    // one node shares nothing
    let (_, text) = run(&["context", "SHOP-02"]);
    assert!(text.contains("## POL-ALL [policy, hard]"), "{text}");
    assert!(!text.contains("hared"), "{text}");

    // for a second look: rules by title, contracts still in full
    let dom = ["new", "domain", "DOM-1", "--title", "Stock", "--statement"];
    let link = ["constrains:POL-ONE", "--parent", "SHOP"];
    let args = [
        &dom[..],
        &["Never below zero.", "--verification", "count", "--link"],
        &link,
    ]
    .concat();
    assert_eq!(run(&args).0, Some(0));
    assert_eq!(run(&["link", "SHOP-01", "implements", "DOM-1"]).0, Some(0));
    let (_, text) = run(&["context", "SHOP-01", "--rule-titles"]);
    assert!(text.contains("- POL-ALL [policy]: Quiet\n"), "{text}");
    assert!(!text.contains("No sounds."), "{text}");
    assert!(text.contains("Never below zero."), "{text}");
    assert_eq!(
        run(&["unlink", "SHOP-01", "implements", "DOM-1"]).0,
        Some(0)
    );
    assert_eq!(run(&["remove", "DOM-1", "--unlink"]).0, Some(0));

    let (_, text) = run(&["context", "SHOP-01", "--checks"]);
    assert_eq!(
        text,
        "# Checks of the nodes\n\nrun the test  # SHOP-01\n\n# Checks of the rules and contracts that bind them\n\nears  # POL-ALL, POL-ONE\n"
    );
    // three that begin alike can perhaps share a call
    let more = ["run the test -k b", "run the test -k c"];
    for command in more {
        assert_eq!(
            run(&["edit", "SHOP-02", "--verification", command]).0,
            Some(0)
        );
    }
    let (_, all) = run(&["context", "SHOP-01", "SHOP-02", "--checks"]);
    assert!(
        all.contains("\n# 3 of these commands begin alike."),
        "{all}"
    );
    for command in more {
        assert_eq!(
            run(&["edit", "SHOP-02", "--drop-verification", command]).0,
            Some(0)
        );
    }
    // the checks alone, also here: they name no rule by its text
    let both = run(&["context", "SHOP-01", "--rule-titles", "--checks"]);
    assert_eq!(both, (Some(0), text));

    // which rule binds which node, and nothing of what they say
    let lone = ["LONE", "SHOP-01", "SHOP-02"];
    assert_eq!(
        run(&["link", "SHOP-02", "depends_on", "SHOP-01"]).0,
        Some(0)
    );
    let (code, text) = run(&[&["context", "--titles"], &lone[1..]].concat());
    assert_eq!(
        (code, &text[..]),
        (Some(0), "# Nodes\n\nSHOP-01 [behavior]: Goods (in SHOP)\nSHOP-02 [behavior]: Goods (in SHOP, depends_on SHOP-01)\n\n# Rules that bind them (`ursus show ID` has the text)\n\n- POL-ALL [policy]: Quiet (binds all of them)\n- POL-ONE [policy]: Quiet (binds all but SHOP-02)\n")
    );
    let (_, text) = run(&["context", "--titles", "SHOP", "SHOP-01", "SHOP-02"]);
    assert!(text.contains("Quiet (binds only SHOP-01)\n"), "{text}");
    let (_, text) = run(&["context", "--titles", "LONE"]);
    let missing = "constrains ID`)\n\n- POL-ALL [policy]: Quiet\n- POL-ONE [policy]: Quiet\n";
    assert!(text.ends_with(missing), "{text}");
    assert!(!text.contains("that bind them"), "{text}");
    // a feature has no check of its own
    let (_, text) = run(&["context", "SHOP", "--checks"]);
    assert!(
        text.starts_with("# Checks of the nodes\n\nnone\n"),
        "{text}"
    );

    let (code, text) = run(&["context", "SHOP", "--outline"]);
    assert_eq!(code, Some(0));
    for part in [
        "SHOP [feature]: Shop\n  SHOP-01 [behavior]: Goods\n  SHOP-02 [behavior]: Goods\n",
        "## POL-ALL [policy, hard]: Quiet\n\nNo sounds.\n\nBinds: all of them\n",
        "Binds: SHOP-01\n",
        "read it with `ursus context ID...`",
    ] {
        assert!(text.contains(part), "{part}: {text}");
    }
    for absent in ["Goods are listed", "ears", "LONE"] {
        assert!(!text.contains(absent), "{absent}: {text}");
    }
    assert_eq!(run(&["context", "--outline"]).1, text, "from the root");
    assert_eq!(run(&["context"]).0, Some(2));
    let (_, json) = run(&["context", "SHOP", "--outline", "--json"]);
    let json: serde_json::Value = serde_json::from_str(&json).unwrap();
    assert_eq!(json["nodes"].as_array().unwrap().len(), 3);
    assert_eq!(json["rules"][0]["binds"].as_array().unwrap().len(), 3);
    assert_eq!(run(&["context", "SHOP", "--outline", "--basis"]).0, Some(2));
}
