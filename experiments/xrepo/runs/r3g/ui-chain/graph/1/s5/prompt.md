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

# A home page worth opening

The page behind "Dashboard" (`/app`) only says hello. It should show people what is going on (`apps/react-vite`, including its mocked API). The greeting can stay.

**News.** Under the heading "News": the five discussions of the team in which somebody else commented most recently, within the last seven days. Each with its title as a link, who wrote last and when. If there are none: "Nothing new". 

Each has a button "Reply" that opens a form right there with "Your reply" and the buttons "Send" and "Cancel"; it adds a comment to the discussion.

**The team in numbers.** Under the heading "Your team": how many discussions, open questions (discussions without an answer), comments and members the team has, as "12 discussions", "3 open questions", "48 comments" and "5 members".

In the API: `GET /home` with `news` (`discussionId`, `title`, `lastCommentBy` (a name), `lastCommentAt`) and `numbers` (`discussions`, `openQuestions`, `comments`, `members`).

