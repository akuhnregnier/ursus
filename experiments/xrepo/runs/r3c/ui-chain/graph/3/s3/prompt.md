You are a developer on the project in the current directory. The product owner wrote the request below. Carry it out.

- The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Code and graph belong together: when you are done, both describe the new state. Work the way the project requires: the skills are in `.claude/skills/` (`ursus-author`, `ursus-implement` and others; read the ones you need first), their docs in /opt/ursus/docs.
- Follow the repository's own conventions. Write tests.
- Nobody can answer questions. Where something is open, decide.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs, the graph or the repository gets in your way, or you had to guess, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Node 22 and yarn; dependencies of `apps/react-vite` are installed. `yarn vitest run`, `yarn check-types` and `yarn lint` work there. Playwright with Chromium is preinstalled globally (/opt/pw-browsers/chromium; do not download browsers).

End with a short summary: what you built, what you decided for the owner, which checks you ran with their results.

THE REQUEST:

# Activity

People ask each other what is new. That should be on one page (`apps/react-vite`, including its mocked API).

**The page.** "Activity" in the navigation, for everyone, at `/app/activity`: what happened in the team's discussions, newest first, 20 per page. Each entry says who did what in which discussion and when, such as "Ann Lee commented on Summer party", with a link to the discussion. In the API: `GET /activity?page=1` with `data` (`id`, `type`, `actorName`, `discussionId`, `discussionTitle`, `createdAt`) and the usual `meta`. The types so far are `discussion_created`, `discussion_edited`, `comment_added`, `comment_deleted`, `discussion_closed` and `discussion_reopened`.

It is meant to spare people the asking, so it has to be complete: whatever anybody does in a discussion shows up there. What happened before this change need not. When a discussion is deleted, its entries go too.

**Muting.** Not everyone cares for everything. On the page of a discussion there is "Mute" and "Unmute", each person for themselves (`PUT` and `DELETE /discussions/:id/mute`, `muted` in all answers). A muted discussion stays in the list like any other, but it no longer makes itself heard: that person doesn't find it in the activity, nor anywhere else where the app points out what is new.

**Times.** Nobody wants to work out dates. All times that the app shows are given from now on as `Today, 14:05` or `Yesterday, 14:05`, and anything older as `3 Mar 2026, 14:05`.

