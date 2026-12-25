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

# Answers and reports

Both concern the comments in `apps/react-vite`, including its mocked API.

**Answers.** Many discussions are really questions. The person who started the discussion, and admins, can mark a comment as the answer: "Mark as answer" at the comment, and "Unmark answer" at the one that is marked. There is one answer at most; marking another one replaces it. The answer is the first comment on the page and carries the word "Answer". In the API: `PUT` and `DELETE /comments/:id/answer`, `isAnswer` in comments, and `answered` in discussions. In the list, answered discussions have the word "Answered" in their row.

**Reports.** Everyone can report a comment that somebody else wrote. "Report" at the comment opens a form with "Reason" and the button "Send report". In the API: `POST /reports` with `commentId` and `reason`; an empty reason gives 400.

Admins see the open reports of their team on the page "Reports" at `/app/reports`, in the navigation for admins only: the text of the comment, who wrote it, the reason, who reported it and when. "Done" removes a report from the page (`DELETE /reports/:id`). In the API: `GET /reports` with `data`: `id`, `reason`, `reportedBy` and `commentAuthor` (names), `commentBody`, `discussionId`, `createdAt`. A report is a confidential matter between the person and the admins; nobody else learns about it (403 for others). When the comment is deleted, its reports are gone.

