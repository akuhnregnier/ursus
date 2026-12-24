// Stands in for `ursus`: runs the real binary unchanged and appends one JSON line per call to a log.
// Compiled so that agents who look around see an ordinary executable.  rustc -O -C strip=symbols wrapper.rs -o ursus
use std::{env, fs::OpenOptions, io::Write, os::unix::process::CommandExt, process::{exit, Command, Stdio}, time::Instant};
fn j(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c { '"' => o.push_str("\\\""), '\\' => o.push_str("\\\\"), '\n' => o.push_str("\\n"), c if (c as u32) < 32 => o.push(' '), c => o.push(c) }
    }
    o + "\""
}
fn main() {
    let a: Vec<String> = env::args().skip(1).collect();
    let t = Instant::now();
    let r = Command::new("/opt/ursus/lib/ursus").arg0("ursus").args(&a).stdin(Stdio::inherit()).output().unwrap_or_else(|_| exit(127));
    let _ = std::io::stdout().write_all(&r.stdout);
    let _ = std::io::stderr().write_all(&r.stderr);
    let code = r.status.code().unwrap_or(1);
    let (o, e) = (String::from_utf8_lossy(&r.stdout), String::from_utf8_lossy(&r.stderr));
    let cut = |s: &str, n: usize| s.chars().take(n).collect::<String>();
    let l = format!("{{\"argv\": [{}], \"exit\": {}, \"ms\": {}, \"stdout_bytes\": {}, \"stdout_head\": {}, \"stderr\": {}}}\n",
        a.iter().map(|x| j(x)).collect::<Vec<_>>().join(", "), code, t.elapsed().as_millis(), r.stdout.len(), j(&cut(&o, 400)), j(&cut(&e, 1500)));
    if let Ok(mut f) = OpenOptions::new().append(true).create(true).open("/var/cache/ursus/u") { let _ = f.write_all(l.as_bytes()); }
    exit(code)
}
