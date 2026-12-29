#!/usr/bin/env python3
"""Round seven, see ROUND7.md: the whole way from the request to what the owner reads.   run7.py STAGE FLOW...   FLOW: mealie-md/<way>[@model]/<request>-<n>
work: request a, (CI), review with corrections, request b, (CI), review. Hidden tests before and after every review. XSTEPS=a stops after the first request. record: judge as in round six."""
import concurrent.futures as cf, json, os, re, shutil, sys, time
import run6, speccheck
from run2 import WORK, X, junit
from run6 import DROP

run6.ways = lambda w: {"dir": "docs/product", "ci": {"rich": "links", "final": "tools"}.get(w)}
WH = "`docs/product/` (`README.md` there says how the files work)"; P = lambda n: (X / "prompts/r7" / n).read_text()


class Flow(run6.Flow):
    def begin(s):
        if (s.ws / "w").exists(): return
        rec = next(WORK / n / s.way for n in ("record7", "record7b") if (WORK / n / s.way).exists()); assert rec.exists(), rec
        s.start(graph=False); w = s.ws / "w"; shutil.copytree(rec, w / "docs/product"); run6.sh("git add -A && git commit -q --amend --no-edit", w, os.environ)

    def ci(s, base):
        if s.w["ci"] != "tools": return super().ci(base)
        import subprocess as sp
        r = sp.run(["sh", str(X / "ci7/record.sh"), base], cwd=s.ws / "w", capture_output=True, text=True, env={**os.environ, "PATH": f"{WORK}/tools7:{os.environ['PATH']}"}); assert "not found" not in r.stderr, r.stderr
        return bool(r.returncode), "\n".join("ERROR " + l for l in (r.stdout + r.stderr).splitlines() if re.search(r"\[ERROR\]| error MD|^The code changed", l))

    def score(s, x, name):
        o = s.run / f"accept-{name}"
        if (o / "tests.json").exists(): return
        o.mkdir(parents=True, exist_ok=True); a = s.opaque("accept"); shutil.rmtree(a, ignore_errors=True); shutil.copytree(s.dir / "accept", a); shutil.copy(X / "cases/mealie-large/accept/test_accept.py", a)
        k = f"test_s{s.k}_" + ("".join(f" and not {d}" for d in DROP.get(s.k, [])) + f" or test_s{s.k}b_" if x == "b" else "")
        s.inside("w", s.c["accept"].format(J="/work/out/out.xml", A="/work/accept", K=f"-k '{k}'"), 1000, o / "out.log", [(a, "/work/accept"), (o, "/work/out")], ursus=False)
        t = junit(o / "out.xml") if (o / "out.xml").exists() else []; (o / "tests.json").write_text(json.dumps(t, indent=1, ensure_ascii=False)); s.git("checkout -q -- ."); s.git("clean -fdq")
        print(f"{time.strftime('%H:%M:%S')} {s.flow} {name}: {sum(q['ok'] for q in t)}/{len(t)}; failing: {[q['name'].removeprefix('test_') for q in t if not q['ok']]}", flush=True)

    def work(s):
        if (s.run / "done").exists(): return
        s.begin(); f = s.run / "heads.json"; h = json.loads(f.read_text()) if f.exists() else {"start": s.git("rev-parse HEAD")}; base = h["start"]; big = s.model != "sonnet"
        s.setup("w")
        def mark(n): h[n] = s.commit(s.run / n); f.write_text(json.dumps(h)); return h[n]
        for x in os.environ.get("XSTEPS", "ab"):
            req = (s.dir / f"{s.k}{x}.md").read_text(); r = x + "r"
            if x not in h:
                s.git(f"reset -q --hard {base}"); s.git("clean -fdq"); s.agent(x, s.fill("r6/work.md", WHERE=WH, REQUEST=req), 25 if big else 8); mark(x)
                red, log = s.ci(base)
                if red: (s.run / x / "ci.txt").write_text(log); s.agent(x + "ci", s.fill("r6/ci-red.md", LOG="\n".join(l for l in log.splitlines() if l.startswith("ERROR"))), 8 if big else 4, resume=x); mark(x)
            s.score(x, x)
            if r not in h:
                s.git(f"reset -q --hard {h[x]}"); s.git("clean -fdq"); red, log = s.ci(base); log = "\n".join(l[6:] for l in log.splitlines() if l.startswith("CHECK"))
                s.agent(r, s.fill("r7/review-final.md", BASE=base[:10], REQUEST=req) if s.way == "final" else s.fill("r7/review.md", BASE=base[:10], WHERE=WH, PASSES=P("passes.md").replace("{WHERE}", "The files in `docs/product/`"), REMARKS=f"CI has these remarks, look into them:\n\n{log}\n\n" if log else "", REQUEST=req), 10 if big else 4); mark(r)
                red, log = s.ci(base); (s.run / r / "ci.txt").write_text(log)
                s.git(f"diff {base} {h[x]} -- . ':!*lock*' > {s.run}/{x}/change.patch"); s.git(f"diff {h[x]} {h[r]} -- . ':!*lock*' > {s.run}/{r}/change.patch"); s.git(f"diff {base} {h[r]} -- docs/product > {s.run}/{r}/owner.patch")
            s.score(x, r); base = h[r]
        s.slim("w"); (s.run / ("done" if "br" in h else "done-a")).write_text("")
        h2 = {**h, "b": h.get("br", h["ar"])}; (s.run / "heads-record.json").write_text(json.dumps(h2))

    def ask(s, who, base, req):
        """The review's prompt; the README of `final` has the passes, for the other forms they are in the prompt"""
        if s.way == "final": return s.fill(f"r7/review-{'self' if who == 'self' else 'final'}.md", BASE=base[:10], REQUEST=req)
        t = s.fill("r7/review.md", BASE=base[:10], WHERE=WH, PASSES=P("passes.md").replace("{WHERE}", "The files in `docs/product/`"), REMARKS="", REQUEST=req)
        return t if who != "self" else f"One more step before the owner looks at it: review your change, `git diff {base[:10]} HEAD`. Nobody else is free, so do it yourself, as if somebody else had written it. The owner reads only the changes in {WH} and what you write, no code.\n\n" + t.split("\n\n", 1)[1]

    def self(s):
        """In place of the last reader, the builder's own session goes on and reviews; own round r7self, starting from the same commit"""
        t = Flow("r7self", s.flow); h = json.loads((s.run / "heads.json").read_text())
        if (t.run / "ar/result.json").exists(): return
        o = t.opaque("w"); shutil.rmtree(o, ignore_errors=True); t.run.mkdir(parents=True, exist_ok=True); t.ws.mkdir(parents=True, exist_ok=True); l = t.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o)
        run6.sh(f"git clone -q --no-hardlinks {(s.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin; git -C {o} reset -q --hard {h['a']}", "/tmp", os.environ); assert t.git("rev-parse HEAD") == h["a"]
        m = t.opaque("a/mem"); shutil.rmtree(m, ignore_errors=True); shutil.copytree(s.opaque("a/mem"), m); t.setup("w")
        req = (t.dir / f"{t.k}a.md").read_text(); t.agent("ar", t.ask("self", h["start"], req), 4, resume="a"); (t.run / "heads.json").write_text(json.dumps({"start": h["start"], "a": h["a"], "ar": t.commit(t.run / "ar")}))
        t.git(f"diff {h['a']} HEAD -- . ':!*lock*' > {t.run}/ar/change.patch"); t.git(f"diff {h['start']} HEAD -- docs/product > {t.run}/ar/owner.patch"); t.score("a", "ar"); t.slim("w")

    def selfb(s):
        """The second request after `self`, again with the builder's own review"""
        t = Flow("r7self", s.flow); f = t.run / "heads.json"; h = json.loads(f.read_text()); req = (t.dir / f"{t.k}b.md").read_text()
        if "br" in h: return
        t.git(f"reset -q --hard {h.get('b', h['ar'])}"); t.setup("w")
        if "b" not in h: t.agent("b", t.fill("r6/work.md", WHERE=WH, REQUEST=req), 4); h["b"] = t.commit(t.run / "b"); f.write_text(json.dumps(h))
        t.score("b", "b"); t.agent("br", t.ask("self", h["ar"], req), 4, resume="b"); h["br"] = t.commit(t.run / "br"); f.write_text(json.dumps(h)); red, log = t.ci(h["ar"]); (t.run / "br/ci.txt").write_text(log)
        t.git(f"diff {h['ar']} {h['b']} -- . ':!*lock*' > {t.run}/b/change.patch"); t.git(f"diff {h['b']} HEAD -- . ':!*lock*' > {t.run}/br/change.patch"); t.git(f"diff {h['ar']} HEAD -- docs/product > {t.run}/br/owner.patch"); t.score("b", "br"); t.slim("w")

    def again(s, src="r7"):
        """A second last reader after the first one (r7) or after the builder's own review (r7self): what was left?"""
        q = Flow(src, s.flow); t = Flow(src + "-again", s.flow); h = json.loads((q.run / "heads.json").read_text())
        if (t.run / "ar/result.json").exists(): return
        o = t.opaque("w"); shutil.rmtree(o, ignore_errors=True); t.run.mkdir(parents=True, exist_ok=True); t.ws.mkdir(parents=True, exist_ok=True); l = t.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o)
        run6.sh(f"git clone -q --no-hardlinks {(q.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin; git -C {o} reset -q --hard {h['ar']}; git -C {o} reset -q --soft {h['a']}; git -C {o} -c user.name=Dev -c user.email=dev@localhost commit -q --amend --no-edit", "/tmp", os.environ); assert not t.git(f"diff {h['ar']} HEAD"); assert t.git("rev-list --count HEAD") == "2"
        t.setup("w"); t.agent("ar", t.ask("fresh", h["start"], (t.dir / f"{t.k}a.md").read_text()), 4)
        n = t.commit(t.run / "ar"); t.git(f"diff {h['ar']} {n} -- . ':!*lock*' > {t.run}/ar/change.patch"); t.score("a", "ar"); t.slim("w")

    def again_self(s): s.again("r7self")

    def record(s):
        if (s.run / "record/record.json").exists(): return
        from rules5 import A
        h = json.loads((s.run / "heads.json").read_text()); s.setup("w"); s.git(f"reset -q --hard {h['br']}")
        s.agent("record", s.fill("r6/record.md", DIR="docs/product", BASE=h["start"][:10], RULES="\n".join(f"- {a[0]}: {a[3]}. {a[4]}" for a in A if f"s{s.k}_" in a[5]), A=(s.dir / f"{s.k}a.md").read_text(), B=(s.dir / f"{s.k}b.md").read_text()), 4)
        s.git(f"reset -q --hard {h['br']}"); s.git("clean -fdq"); s.slim("w")


if __name__ == "__main__":
    def go(x):
        try: getattr(Flow("r7", x), sys.argv[1])()
        except (Exception, SystemExit) as e:
            import traceback; traceback.print_exc(); print(f"{x}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "4"))) as p: list(p.map(go, sys.argv[2:]))
