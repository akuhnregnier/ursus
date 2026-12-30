# Plan: ursus becomes markdown

ursus stops being a graph with a command line. It becomes one page of instructions, one small CI check and three prompts, which any project can copy. The specs are ordinary markdown files next to the code.

This plan is temporary. It stays on the experiments branch and never reaches `main`. Evidence: [REPORT8.md](xrepo/REPORT8.md) and the earlier rounds beside it.

## Decisions for you

| | Question | My recommendation |
|---|---|---|
| 1 | What happens to the graph, its checker and the command line? | **Remove them from `main`** and keep them under a tag, `graph-final`. Maintaining both would mean two sets of instructions for the same job. |
| 2 | What happens to sgui? | **Nothing for now.** It is pinned to an exact commit on `main`, which stays in the history, so it keeps building. It would then show a format that ursus no longer develops, so its future needs its own decision afterwards. |
| 3 | The docs site describes only the graph, and `CLAUDE.md` says that it has a separate owner. May I replace it? | **Yes, with three short pages.** Old links to the reference pages will break. |
| 4 | How does a project get ursus? | **By copying the files.** The check is a short shell script, so there is nothing to install. The price: projects don't get improvements by themselves. |
| 5 | May I push a new branch from `main` and the tag? | **Yes.** The current branch carries 115 MB of experiments, which shouldn't get into `main`. |

## What you end up with

```text
README.md                        what ursus is, how a project starts with it
template/docs/product/README.md  the page of instructions
template/ci/                     the check, its markdown rules, an example workflow
skills/ursus-adopt               write the first spec for an existing project
skills/ursus-sync                bring code and spec together, whichever moved
skills/ursus-audit               look for quiet drift in the commits since the last look
docs/                            the site, three pages
docs/product/                    ursus' own spec, in its own format
tests/                           small git repositories that the check has to judge correctly
```

Everyday work needs no skill: `AGENTS.md` or `CLAUDE.md` gets one line that points to `docs/product/README.md`.

### Where today's parts go

| Today | Afterwards |
|---|---|
| `ursus check`, `fmt`, `pin`, `lint` | link checker, markdown linter and size limit in CI |
| `ursus sync` | the same check, now in both directions |
| `ursus context`, `search`, `show` | agents read the files: `general.md` and the one for their subject |
| `ursus affected` | step 5 of the review ("left behind") |
| `ursus new`, `edit`, `link`, `rename`, `remove` | editing markdown |
| `ursus-author`, `ursus-implement`, `ursus-review`, `ursus-coherence` | the page of instructions |
| `ursus-audit` | stays, rewritten |
| 21 nodes of ursus' own graph | nearly all describe commands that go. What remains is below |
| schemas, golden data, Rust code | tag `graph-final` |

**What is lost:** exact queries ("what does this rule bind?"), the picture of the graph, a named test for every entry, and a machine-checked structure. In round four, the direct comparison, graph and markdown notes kept the owner's rules equally well (97 and 98 of 99); the graph cost half as much again and took three times as long. That case left little room for either to stand out, and no round found one where the graph did better.

### ursus' own spec, first draft

About one page in two files. `general.md` would say:

> ## ursus works with any language and framework
>
> Neither the instructions nor the check expect a certain tool, command or folder in a project, apart from the folder of the spec.
>
> ## Ordinary tools come before our own
>
> What a prompt or a common markdown tool can do gets no program of ours.
> There is no command line to install, no server and no user interface.
>
> ## Nothing in the code points to the spec
>
> No comments, ids or tags in a project's code.
>
> ## The spec says what holds now
>
> No history, plans or status.
> Questions to the owner are the exception: they stand in `open.md` until they are answered, and never reach the main branch.
>
> ## When the check can't tell, it fails
>
> A missing tool, an unknown starting commit or an incomplete history is an error and never a pass.

`check.md` would list what makes the check fail, and what a commit message has to say to excuse it.

## Steps

### 1. Secure what exists

Tag the end of the current branch as `graph-final`. It holds improvements to the command line that never reached `main`, and all experiments. Start a new branch from `main`.

### 2. Make the check fit for use

Trying the script of round eight outside the experiments showed five gaps. The experiments always gave it a valid starting commit, so their results stand.

| Gap | Fix |
|---|---|
| **It passes silently if the starting commit is unknown or empty, or the clone is shallow.** Common CI setups clone that way | It fails and says why |
| One commit with `Spec: none (...)` excuses the whole pull request | It excuses only itself |
| It counts no markdown outside the spec as code. For ursus itself that is the product | A setting for what to ignore |
| The markdown linter rejects tables written as `\|---\|`, which is common and harmless | That rule goes off |
| Only tried on Linux | Portable options, tested on macOS too |

**Done when** every rule of the check has a test that is red with the fault and green without it, and the example workflow fetches the full history.

### 3. Add the new files beside the old ones: first pull request

The page of instructions, the check, the three prompts, and ursus' own spec. Nothing is removed yet. The site leaves out `docs/product/`, and CI compares ursus' own copy of the page with the one in `template/`. The texts are those of round eight, with "record" replaced by "spec" throughout.

`ursus-adopt` is the only new text. The spec used in the experiments came from a graph by script, so **writing one from nothing hasn't been tested**. The prompt reads the code area by area, writes what holds today, marks nothing as intended that might be a bug, and collects such doubts in `open.md`.

**Done when** the check is green on ursus itself.

### 4. Prove the whole before removing anything

Blind agents, as before, with the final files and no help from me:

| Test | Passes if |
|---|---|
| Four changes in a row on mealie, one of them with a question for the owner, then an audit | All hidden tests pass, the question stops the merge, and the answer is carried out |
| `ursus-adopt` on one Python server and one React app that have no spec | A fresh agent finds at most 1 wrong sentence in 20 checked against the code. You read one of the two specs and find it useful |
| An agent that only gets a request and the line in `AGENTS.md` | It reads the right files without being told |

For scale: the first four changes in round eight cost 6 USD and took about 45 minutes. What `ursus-adopt` costs isn't known; I would stop it at 10 USD per project.

**If a test fails**, the text is changed and that test runs again. If `ursus-adopt` fails twice, ursus ships without it and says so.

### 5. Remove the old: second pull request

Rust code, schemas, golden data, own graph, the old skills, the Rust jobs in CI. New README, `CLAUDE.md` and docs site. The rule that golden data is never regenerated ends with the data.

**Done when** the check is green, nothing in the repository mentions a command that no longer exists, and sgui still builds and passes its tests against its pinned commit.

**Way back:** revert this one pull request. The tag keeps everything.

### 6. Use it

- Start with ursus itself. It is small, so an audit by hand now and then is enough.
- For a larger project, a weekly scheduled run of `ursus-audit`. It costs roughly 0.50 to 1.50 USD for twelve commits or changes and opens a pull request only if it finds something. Weekly is a guess, to be adjusted after a month.
- Then decide about sgui: keep it for old graphs, turn its own 189 nodes into markdown, or both.

## Risks

- **Building and upkeep were tested on one large Python project, with one model.** Step 4 adds two projects, but years of use and several people at once stay open.
- **The check sees that both sides changed, not that they agree.** The review and the audit have to do that, and both are agents.
- **The scheduled audit needs an account that runs it.** Where that isn't possible, the prompt can be started by hand.
