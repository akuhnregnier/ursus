#!/usr/bin/env bash
# check_impl.sh WS BASE -> one line per mechanical check (PASS/FAIL), for implementation runs on sgui.
WS=$1; BASE=$2; U=$WS/.ursus-variant/bin/ursus
cd "$WS" || exit 1
export CARGO_TARGET_DIR=/home/user/sgui/target
r() { local name=$1; shift; if out=$("$@" 2>&1); then echo "PASS $name"; else echo "FAIL $name: $(echo "$out" | tail -3 | tr '\n' ' ' | cut -c1-200)"; fi; }
n=$(git rev-list --count "$BASE"..HEAD); [ "$n" = 1 ] && echo "PASS one-commit" || echo "FAIL one-commit ($n commits)"
[ -z "$(git status --porcelain)" ] && echo "PASS clean-tree" || echo "FAIL clean-tree: $(git status --porcelain | head -5 | tr '\n' ' ')"
r ursus-check "$U" check --strict -g specgraph
r ursus-fmt "$U" fmt --check -g specgraph
r ursus-lint "$U" lint --strict -g specgraph
r ursus-sync "$U" sync "$BASE..HEAD" --code crates/sgui-core/src --code crates/sgui-web/src --code crates/sgui-server/src -g specgraph
r cargo-fmt cargo fmt --all --check
r test-core cargo test -q -p sgui-core --offline
r clippy-core cargo clippy -q -p sgui-core --offline --all-targets -- -D warnings
echo "INFO files: $(git diff --stat "$BASE"..HEAD | tail -1)"
echo "INFO nodes: $(git diff --name-only "$BASE"..HEAD -- specgraph/nodes | xargs -n1 basename 2>/dev/null | tr '\n' ' ')"
