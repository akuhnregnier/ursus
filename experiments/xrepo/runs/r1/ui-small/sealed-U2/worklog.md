# Worklog U2

- **REMOVE-03** (ambiguous): "the removed entry's former position in the shown list" does not say what applies if the filter or order changed during the 5 s. Source: own assumption. Used the position at the time of removal, applied to the list shown when the offer ends.
- **QUEUE-07 / POL-A11Y** (missing): back/forward can hide the entry that has focus; no target is given. Source: own assumption, following QUEUE-02's last fallback. Focus goes to the pressed filter button.
- **LOOK-01** (points at something absent): asks for contrast of placeholders, but no field has a placeholder and DEC-UI names none. Source: code. Added no placeholders and no placeholder styling.
- **FND-APP** (environment, not the brief): repeat `npx playwright test` runs in this workstation can fail to start the web server. Once, Vite 8's preview lock named a defunct (unreaped) PID, and I deleted that file under `node_modules/.vite/lock/`. A later back-to-back run reported port 4173 already in use, with no visible owning process. Source: observed. Left `playwright.config.ts` as FND-APP specifies it.
