#!/usr/bin/env python3
"""Variants of ursus-adopt.   run10.py adopt V CASE-N...   | judge V CASE-N... | cover CASE V:N... | table V...   Needs XWORK, XNEW (the checkout with that variant)"""
import json, os, random, shutil, sys
from pathlib import Path
import run9
from run9 import ADOPT, CASES, NOENV, P, WORK, X, Repo, check, many, sh, statements, ur
# parts of large projects that no wording was tried on
ADOPT["meal"] = ("api-complex", "the shopping lists of the server in `mealie/`", "The other parts of the product and the web app follow later.", [])
ADOPT["draw"] = ("ui-complex", "drawing together live and sharing by link in the app in `excalidraw-app/`", "The other parts of the product follow later.", [])
Q = lambda n: (X / "prompts/r10" / n).read_text()
FACTS = json.loads((X / "cases/adopt/facts.json").read_text())


src = lambda v, c: "r9" if v == "A" and c in ("api", "ui") else "r10" + v  # A is the text of round nine


class R(Repo):
    """E is D with helpers allowed: in D itself they were still blocked by mistake, so its agents checked their own work"""
    @property
    def helpers(s): return s.rnd == "r10E"
    @property
    def more(s): return ["Skill", "Agent", "Task"] if s.helpers else ["Skill"]


def adopt(v, *a):
    def one(x):
        c, n = x.split("-"); case, what, rest, faults = ADOPT[c]; s = R("r10" + v, f"{case}/adopt/0-{n}")
        if (s.run / "adopt/result.json").exists(): return
        s.setup = lambda *_: None; o = s.fresh(); r = sh(f"git -C {WORK}/src/{CASES[case]['repo']} archive {CASES[case]['rev']} | tar x -C {o}", "/"); assert not r.returncode, r.stderr
        for f, b, w in faults: p = o / f; t = p.read_text(); assert t.count(b) == 1, (f, b); p.write_text(t.replace(b, w))
        s.repo(); s.skills(); s.git("commit -q --amend --no-edit"); s.agent("adopt", P("adopt.md").replace("{WHAT}", what).replace("{REST}", rest).replace("{ENV}", NOENV), 10); s.commit(s.run / "adopt")
        shutil.copytree(o / "docs/spec", s.run / "adopt/spec", dirs_exist_ok=True); s.git(f"diff main HEAD -- . ':!docs/spec' > {s.run}/adopt/other.patch"); print(v, x, check(o, "main"), flush=True)
    ur(); many(one, a)


def again(old, v, *a):
    """A second session with the text of variant v checks the specs of old"""
    def one(x):
        c, n = x.split("-"); f = f"{ADOPT[c][0]}/adopt/0-{n}"; q = Repo("r10" + old, f); s = R("r10" + v, f); s.setup = lambda *_: None
        if (s.run / "adopt/result.json").exists(): return
        o = s.fresh(); r = sh(f"git clone -q --no-hardlinks {(q.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin; git config user.name Dev; git config user.email dev@localhost; git config commit.gpgsign false; git branch -f main $(git rev-list --max-parents=0 HEAD)", "/"); assert not r.returncode, r.stderr
        h = s.git("rev-parse HEAD"); s.skills(); s.git("commit -q --allow-empty -m Skills"); h = s.git("rev-parse HEAD"); s.agent("adopt", Q("again.md").replace("{ENV}", NOENV), 10); s.commit(s.run / "adopt"); shutil.copytree(o / "docs/spec", s.run / "adopt/spec", dirs_exist_ok=True); s.git(f"diff {h} HEAD > {s.run}/adopt/change.patch"); print(v, x, check(o, "main"), flush=True)
    ur(); many(one, a)


def rare(tag, *a):
    """All objections to rules, shuffled, without a hint at the variant, sorted by what they mean"""
    B = []
    for v in a:
        for c in ("api", "ui", "meal", "draw"):
            for n in "1234":
                d = Repo("r10j" + v, f"{ADOPT[c][0]}/adopt/0-{n}").run
                if not (d / "judge/judge.json").exists(): continue
                L = json.loads((d / "list.json").read_text())[1]
                B += [[v, c, n, L[j["n"] - 1][3], j["evidence"]] for j in json.loads((d / "judge/judge.json").read_text())["statements"] if j["verdict"] == "false" and L[j["n"] - 1][0] == "Rules"]
    random.Random(tag).shuffle(B); s = Repo("r10rare", f"levels/x/0-{tag}"); s.setup = lambda *_: None; s.fresh(); (s.ws / "w/notes.md").write_text("Notes\n"); s.repo(); (s.run / "list.json").write_text(json.dumps(B, indent=1, ensure_ascii=False))
    s.agent("rare", Q("rare.md").replace("{LIST}", "\n".join(f"{i}. Sentence: {b[3]}\n   Objection: {b[4]}" for i, b in enumerate(B, 1))), 3)


def judge(v, *a):
    """The reviewer sees neither open.md nor which variant it is"""
    def one(x):
        c, n = x.split("-"); f = f"{ADOPT[c][0]}/adopt/0-{n}"; q = Repo(src(v, c), f); s = Repo("r10j" + v, f); s.setup = lambda *_: None
        if (s.run / "judge/result.json").exists(): return
        o = s.fresh(); r = sh(f"git clone -q --no-hardlinks {(q.ws / 'w').resolve()} {o} && cd {o} && git remote remove origin; rm -rf .claude/skills/ursus-* docs/spec/open.md; git config user.name Dev; git config user.email dev@localhost; git config commit.gpgsign false; git add -A; git commit -qm x", "/"); assert not r.returncode, r.stderr
        al = statements(o / "docs/spec"); g = random.Random(v + x); rules = [z for z in al if z[0] == "Rules"]; rest = [z for z in al if z[0] in ("Constraints", "Decisions")]; L = g.sample(rules, min(40, len(rules))); L += g.sample(rest, min(8, len(rest))); s.run.mkdir(parents=True, exist_ok=True); (s.run / "list.json").write_text(json.dumps([len(rules), L], indent=1, ensure_ascii=False))
        s.agent("judge", P("judge.md").replace("{LIST}", "\n".join(f"{i}. [{z[1]}, {z[0]}, \"{z[2]}\"] {z[3]}" for i, z in enumerate(L, 1))), 5); shutil.rmtree(o)
    many(one, a)


def cover(c, *a):
    """One reader, all specs of a project side by side under names that say nothing"""
    s = Repo("r10cover", f"{ADOPT[c][0]}/x/0-1"); s.setup = lambda *_: None; o = s.fresh(); g = random.Random(c); a = list(a); g.shuffle(a); key = {}
    for i, x in enumerate(a): v, n = x.split(":"); k = chr(97 + i); key[k] = x; q = Repo(src(v, c), f"{ADOPT[c][0]}/adopt/0-{n}"); shutil.copytree(q.run / "adopt/spec", o / k); (o / k / "README.md").unlink()
    s.repo(); (s.run / "key.json").write_text(json.dumps(key)); s.agent("cover", Q("cover.md").replace("{LIST}", "\n".join(f"{i}. {f}" for i, f in enumerate(FACTS[c], 1))), 4); print(c, key)


def table(*a):
    for v in a:
        T = [0, 0]; new = []
        for c in os.environ.get("XCASES", "api ui").split():
            for n in ("1", "2", "3", "4"):
                d = Repo("r10j" + v, f"{ADOPT[c][0]}/adopt/0-{n}").run
                if not (d / "judge/judge.json").exists(): continue
                al, L = json.loads((d / "list.json").read_text()); J = {j["n"]: j for j in json.loads((d / "judge/judge.json").read_text())["statements"]}; assert len(J) == len(L), (v, c, n, len(J), len(L))
                q = [i for i in J if L[i - 1][0] == "Rules"]; bad = [i for i in q if J[i]["verdict"] == "false"]; T[0] += len(bad); T[1] += len(q); r = json.loads((Repo(src(v, c), f"{ADOPT[c][0]}/adopt/0-{n}").run / "adopt/result.json").read_text())
                print(f"{v} {c}-{n}: {len(bad)} wrong of {len(q)} (rules in all {al}), unclear {sum(J[i]['verdict'] == 'unclear' for i in q)}, level objections {sum(not j['level_ok'] for j in J.values())} of {len(L)}; {r['cost_usd']:.2f} USD {r['minutes']} min"); new += [f"   {c}-{n} [{L[i-1][2]}] {L[i-1][3]}\n        {J[i]['evidence'][:400]}" for i in bad]
        print(f"== {v}: {T[0]} of {T[1]}, per 20: {20 * T[0] / max(T[1], 1):.2f}"); print("\n".join(new))


if __name__ == "__main__": globals()[sys.argv[1]](*sys.argv[2:])
