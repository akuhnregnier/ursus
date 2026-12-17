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
    assert!(out(ursus().args(["context", &id, "-g"]).arg(&g)).contains("## Effective constraints"));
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
    for k in ["constrained", "decided", "dependents"] {
        assert!(!json[k].as_array().unwrap().is_empty(), "{k}");
    }
    ursus()
        .args(["affected", "NOPE", "-g"])
        .arg(&g)
        .assert()
        .code(2);
}
