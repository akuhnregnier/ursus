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
