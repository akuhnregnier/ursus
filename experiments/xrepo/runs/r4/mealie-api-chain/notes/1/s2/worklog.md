# Work log

- (minor) Code generation: `dev/code-generation/main.py` failed without `PRODUCTION` (`AppSettings` validation error). `mise.toml` sets it. I exported `PRODUCTION=false`.
- (minor) TypeScript types need `json2ts`, which was not installed. I installed `json-schema-to-typescript@16.0.0` into a temporary `.tools/` folder in the repo and deleted it afterwards.
- (minor) Code generation reordered `__all__` in nine `mealie/schema/*/__init__.py` files that have no schema change. I wanted a diff with real changes only. I checked that only the line order differed and restored them.
- (minor) The local pnpm is 11.28.12, the project asks for 12.30.0 (warning only).
- (minor) `mise` is not available. I ran semgrep with `uvx semgrep@1.189.0`. It scans only files that git tracks, so I staged the new files and ran it again.
- (minor) The log output of pytest hid the summary line. I wrote a JUnit XML file to get the test counts.
