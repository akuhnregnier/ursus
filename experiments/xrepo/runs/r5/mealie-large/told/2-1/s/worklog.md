# Work log

- (minor) Code generation changed the order of exports in 8 `mealie/schema/*/__init__.py` files. I reverted with `git checkout mealie/schema`, which also removed my own schema edits. I applied those edits again.
- (minor) `dev/code-generation/main.py` needs `mise` tools and settings. Schema export reordered files, `types` needed `json2ts` and `nuxt prepare`, and `routes` needed `PRODUCTION=false TESTING=true`. I wanted one command. I ran `pnpm exec nuxt prepare`, installed `json-schema-to-typescript@16.0.0` into a temporary folder (deleted after), and ran `types`, `routes` and `data-paths` with those variables.
- (minor) The type generator also changed `meal-plan.ts`, which this task does not touch. The file was out of date before. I reverted it.
- (major) The new "comments disabled" check made 6 old comment tests fail. Test households register with comments off, and the old call did not check the setting. I switched comments on in the test fixtures.
- (minor, guess) The request does not say what an empty place looks like. I return `text: ""`, `userId: null`, `user: null`, only from `GET /recipes/{slug}/comments`. It accepts no read, change, delete or answer (404). An answer to one of its answers still goes below it.
- (minor, guess) "Nobody writes" where comments are off: I also block `PUT` (403). `DELETE` still works. I did not change timeline events, which also hold text that people type.
- (minor, guess) `GET /api/comments` lists no answers and no empty places.
