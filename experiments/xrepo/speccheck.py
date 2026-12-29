#!/usr/bin/env python3
"""A check for CI on plain markdown entries, for the way `links` of round six.   speccheck.py REPO BASE [HEAD]
Needs only git and the files: no tool for whoever writes, no comments in the code, no lock file. What changed comes from BASE. Exit 1 with errors; notices don't fail.
Knows nothing of languages or test tools: a test is a link whose text has to stand in the file it leads to."""
import difflib, posixpath, re, subprocess, sys

D = "docs/product/"
LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
slug = lambda t: re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-")


named = lambda text, name: re.search(r"(?<!\w)" + re.escape(name.strip("`")) + r"(?!\w)", text)  # as a word of its own


class State:
    def __init__(s, repo, rev):
        s.git = lambda *a: subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, errors="replace").stdout
        s.rev = rev; s.files = set(s.git("ls-tree", "-r", "--name-only", rev).splitlines()); s.cache = {}
        s.entries = {}  # (file, title) -> {line, text (without tests), tests, links}
        s.twice = []
        for f in sorted(f for f in s.files if f.startswith(D) and f.endswith(".md") and f != D + "README.md"):
            cur, fence = None, False
            for n, l in enumerate(s.read(f).splitlines(), 1):
                if l.startswith("```"): fence = not fence
                m = None if fence else re.match(r"#{1,6}\s+(.*?)\s*$", l); deep = len(l) - len(l.lstrip("#"))
                if m:
                    k = (f, m[1])
                    if slug(m[1]) in {slug(t) for g, t in s.entries if g == f}: s.twice.append((f, n, m[1]))
                    if cur is not None and deep > cur["deep"]: cur["group"] = True
                    cur = s.entries.setdefault(k, {"line": n, "text": [], "tests": None, "links": [], "to": [], "here": [], "deep": deep, "group": deep == 1}); here = False
                elif cur is not None:
                    here = l.startswith("Also holds here:") or here and (not l.strip() or l.startswith("- "))
                    if here: cur["here"] += [(n, *x) for x in LINK.findall(l)]; continue
                    if l.startswith("Applies to:"): cur["to"] = [s.to(f, u)[0] for _, u in LINK.findall(l)] + [D + "general.md"] * ("the whole product" in l)
                    if l.startswith("Tests:"): cur["tests"] = (n, l)
                    elif l.strip(): cur["text"].append(l.strip())
                    cur["links"] += [(n, *x) for x in LINK.findall(l)]
        for e in s.entries.values(): e["text"] = "\n".join(e["text"])

    def read(s, f):
        if f not in s.cache: s.cache[f] = s.git("show", f"{s.rev}:{f}")
        return s.cache[f]

    def to(s, f, url):
        """The entry or file that a link in F leads to."""
        path, _, a = url.partition("#"); p = posixpath.normpath(posixpath.join(posixpath.dirname(f), path)) if path else f
        return p, a


def check(repo, base, head="HEAD"):
    a, b = State(repo, base), State(repo, head); err, note = [], []; words = lambda e: LINK.sub(r"\1", e["text"])
    anchors = {}
    for f, t in b.entries: anchors.setdefault(f, set()).add(slug(t))
    name = lambda k: f'"{k[1]}" ({k[0]})'
    for f, n, t in b.twice: err.append(f'{f}:{n}: the heading "{t}" stands in this file twice')
    for (f, t), e in b.entries.items():
        for n, text, url in e["links"] + e["here"]:
            if re.match(r"\w+:", url): continue
            p, h = b.to(f, url); isdir = any(x.startswith(p + "/") for x in b.files) if p not in b.files else False
            if p not in b.files and not isdir: err.append(f"{f}:{n}: [{text}]({url}): there is no file {p}")
            elif h and p in anchors and h not in anchors[p]: err.append(f"{f}:{n}: [{text}]({url}): {p} has no such heading")
            elif e["tests"] and n == e["tests"][0] and p in b.files and not named(b.read(p), text): err.append(f"{f}:{n}: test {text} isn't in {p}")
    # both ends of a rule that holds in another file; only where a record has such lists
    area = lambda p: p.replace("/details/", "/"); listed = {(f, *b.to(f, u)) for (f, _), e in b.entries.items() for _, _, u in e["here"]}
    if listed:
        want = {(area(p), f, slug(t)): t for (f, t), e in b.entries.items() for p in e["to"] if area(p) != area(f)}
        err += [f'{f}: "Also holds here" lacks "{t}" ({g}), which says that it applies here' for (f, g, _), t in want.items() if (f, g, _) not in listed]
        err += [f'{f}: "Also holds here" lists {g}#{h}, which doesn\'t say that it applies here' for f, g, h in sorted(listed) if (f, g, h) not in want and h in anchors.get(g, ())]
    index = {b.to(D + "README.md", u)[0] for _, u in LINK.findall(b.read(D + "README.md"))}
    err += [f"{D}README.md doesn't list {f}" for f in sorted({f for f, _ in b.entries} - index)] + [f"{D}README.md lists {f}, which doesn't exist" for f in sorted(index - b.files) if f.startswith(D)]
    # what changed
    new = [k for k in b.entries if k not in a.entries]; gone = [k for k in a.entries if k not in b.entries]; moved = {}
    for k in gone:
        c = max(new, key=lambda x: difflib.SequenceMatcher(None, words(a.entries[k]), words(b.entries[x])).ratio(), default=None)
        if c and difflib.SequenceMatcher(None, words(a.entries[k]), words(b.entries[c])).ratio() > .6: moved[c] = k; new.remove(c)
    changed = [k for k in b.entries if (o := moved.get(k, k)) in a.entries and words(a.entries[o]) != words(b.entries[k])]
    for k in new:
        if not b.entries[k]["tests"] and not b.entries[k]["group"]: err.append(f"{k[0]}:{b.entries[k]['line']}: the new entry \"{k[1]}\" has no line `Tests:` (or `Tests: none, because ...`)")
    diff = b.git("diff", "--name-only", base, head).splitlines(); istest = lambda f: re.search(r"(^|/)(tests?|__tests__|e2e|spec)/|(^|[/._-])(test|spec)[._]|[._](test|spec)\.", f)
    code = [f for f in diff if not istest(f) and not f.startswith(D) and not re.search(r"\.(md|lock|txt)$|(^|/)\.|lock\.", f)]
    if code and not any(f.startswith(D) for f in diff) and not re.search(r"^Spec: none", b.git("log", "--format=%B", f"{base}..{head}"), re.M):
        err.append(f"code changed ({', '.join(code[:3])}{', ...' if len(code) > 3 else ''}) but no entry in {D} did. Update the entries, or add a line `Spec: none (<reason>)` to the commit message")
    def proof(st, k): return [(b.to(k[0], u)[0], t.strip("`")) for n, t, u in st.entries[k]["links"] if st.entries[k]["tests"] and n == st.entries[k]["tests"][0]]
    def body(st, p, t):
        """The lines of a test: from its name to the next line that is indented no deeper."""
        if p not in st.files: return None
        ls = st.read(p).splitlines(); i = next((i for i, l in enumerate(ls) if named(l, t)), None)
        if i is None: return None
        ind = len(ls[i]) - len(ls[i].lstrip()); j = next((j for j in range(i + 1, len(ls)) if ls[j].strip() and len(ls[j]) - len(ls[j].lstrip()) <= ind and ls[j].strip()[0] not in ")}]"), len(ls))
        return "\n".join(l for l in ls[i:j] if l.strip())
    bare = []
    for k in changed:
        if b.entries[k]["group"]: continue
        ts = proof(b, k); same = ts and all(body(a, p, t) == body(b, p, t) for p, t in ts)
        if not ts: bare.append(k[1])
        elif same: note.append(f"{name(k)} changed, but none of its tests did: {', '.join(t for _, t in ts)}")
    if bare: note.append(f"{len(bare)} changed entries name no test: " + "; ".join(bare))
    hit = {k: k for k in changed} | {k: k for k in gone if k not in moved.values()}
    for k in hit:
        back = [x for x, e in b.entries.items() if x != k and x not in changed and x not in new and any(b.to(x[0], u) == (k[0], slug(k[1])) for _, _, u in e["links"])]
        if back: note.append(f"{name(k)} {'changed' if k in changed else 'is gone'}; these refer to it and didn't change: " + "; ".join(name(x) for x in back[:12]))
    for k in b.entries:
        if k in a.entries and k not in changed:
            m = [t for p, t in proof(b, k) if (o := body(a, p, t)) is not None and o != body(b, p, t)]
            if m: note.append(f"{name(k)} didn't change, but its test did: {', '.join(m)}")
    return err, note, {"new": new, "changed": changed, "gone": [k for k in gone if k not in moved.values()], "renamed": [(moved[k], k) for k in moved]}


def report(err, note):
    return "\n".join(["ERROR " + e for e in err] + ["CHECK " + n for n in note])


if __name__ == "__main__":
    e, n, _ = check(*sys.argv[1:4]); print(report(e, n) or "ok"); sys.exit(bool(e))
