# Work log

- **Guess (major):** "Backend only", but the web app also computes servings (recipe page, planner, recipe actions) and can show fractions. A rule about all computed servings would be false. I limited the rule to what the server computes and said so in the record.
- **Guess (major):** The calendar feed multiplies servings by the planned scale. I treated that result as computed and rounded it. At scale 1 the stated value stays.
- **Guess (minor):** The feed counts servings that nobody stated as 1. A standing rule says so. I kept it and rounded the scaled result.
- **Guess (minor):** I did not convert stored half servings, and I did not round servings that an import reads from a source.
- **Tool (minor):** `uv run --frozen pytest` with `-q` printed only log lines, no pass/fail summary. I wanted the summary line. I used `--junitxml` to get the counts.
