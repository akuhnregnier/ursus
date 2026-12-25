# Work log

- [minor] Graph: no `root` was set; the only feature was about find/pin. The new app-wide rules (lost text, messages, draft privacy) needed something to constrain. Added product feature `APP` containing `DISC` and made it root.
- [minor] Graph: DISC-API-WRITE and DISC-FRESH constraints described the code "today" and were already false. Reworded them.
- [minor] Playwright: `yarn playwright test` wants headless shell build 1217, the workstation has 1243. Ran with a temporary config setting `executablePath: /opt/pw-browsers/chromium` (not committed).
- [minor] Guessed: what "sent" means (accepted by the server), and whether browser back / reload count as closing (yes). Recorded in POL-UNSAVED.
- [minor] Found while doing privacy: profile PATCH wrote any field, including `id` and `role`. Limited to the profile fields (API-DISC-DRAFT).
