#!/usr/bin/env sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
DIST="$ROOT/dist"
OUT="$DIST/private-picture-in-picture.zip"

python3 "$ROOT/scripts/audit_privacy.py"
node --check "$ROOT/src/background.js"
node --check "$ROOT/src/script.js"

mkdir -p "$DIST"
rm -f "$OUT"
(
  cd "$ROOT/src"
  zip -q -r "$OUT" . -x '*.DS_Store' -x '__MACOSX/*'
)

printf 'Created %s\n' "$OUT"
sha256sum "$OUT"
