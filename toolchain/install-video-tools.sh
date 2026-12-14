#!/usr/bin/env bash
# Install or check the video editing toolchain for the Video Editor agent.
# Usage: bash install-video-tools.sh            # install
#        bash install-video-tools.sh --check    # verify only
# Installs under $RE_TEAM_DIR (default: $HOME/re-team).
set -u
RE_TEAM_DIR="${RE_TEAM_DIR:-$HOME/re-team}"
TOOLS="$RE_TEAM_DIR/tools"
HYPERFRAMES_VERSION="0.8.155"                 # pinned; never use @latest
GHOST_EDITOR_REPO="https://github.com/kurbaitaev/ghost-editor"
GHOST_EDITOR_REF="${GHOST_EDITOR_REF:-68584c7f4eb73690bb9f5b63c4039149222f16fc}"  # pinned public commit (2026-11-30, between tags v0.3.0 and v0.4.0); override with a newer tag only after testing
mkdir -p "$TOOLS"

ok=0; fail=0
check() { if eval "$2" >/dev/null 2>&1; then echo "OK   $1"; ok=$((ok+1)); else echo "MISS $1"; fail=$((fail+1)); fi; }

run_checks() {
  check "ffmpeg"            "command -v ffmpeg"
  check "ffprobe"           "command -v ffprobe"
  check "python3 3.10+"     "python3 -c 'import sys; assert sys.version_info >= (3,10)'"
  check "node and npx"      "command -v npx"
  check "hyperframes $HYPERFRAMES_VERSION" "npx --yes hyperframes@$HYPERFRAMES_VERSION --version"
  check "whisper"           "test -x $TOOLS/venv/bin/whisper || command -v whisper"
  check "pillow"            "$TOOLS/venv/bin/python -c 'import PIL'"
  check "ghost-editor"      "test -d $TOOLS/ghost-editor"
  echo "checks passed: $ok, missing: $fail"
  [ "$fail" -eq 0 ]
}

if [ "${1:-}" = "--check" ]; then run_checks; exit $?; fi

echo "== system packages (needs sudo; skipped if unavailable)"
if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update -y && sudo apt-get install -y ffmpeg python3-venv git nodejs npm fonts-dejavu-core || echo "apt install incomplete; continuing"
fi

echo "== python venv with whisper and pillow"
python3 -m venv "$TOOLS/venv" && "$TOOLS/venv/bin/pip" install --upgrade pip >/dev/null \
  && "$TOOLS/venv/bin/pip" install openai-whisper pillow numpy || echo "venv install incomplete; continuing"

echo "== hyperframes (pinned)"
npx --yes "hyperframes@$HYPERFRAMES_VERSION" --version || echo "hyperframes not verified"

echo "== ghost-editor (MIT, third party)"
if [ ! -d "$TOOLS/ghost-editor" ]; then
  git clone "$GHOST_EDITOR_REPO" "$TOOLS/ghost-editor" || echo "ghost-editor clone failed"
  if [ -d "$TOOLS/ghost-editor" ]; then (cd "$TOOLS/ghost-editor" && git checkout -q "$GHOST_EDITOR_REF") || echo "ghost-editor pin $GHOST_EDITOR_REF not checked out; using the cloned version"; fi
fi
if [ -d "$TOOLS/ghost-editor" ]; then
  mkdir -p "$HOME/.claude/skills"
  ln -sfn "$TOOLS/ghost-editor" "$HOME/.claude/skills/ghost-editor"
  if [ -f "$TOOLS/ghost-editor/requirements.txt" ]; then "$TOOLS/venv/bin/pip" install -r "$TOOLS/ghost-editor/requirements.txt" || true; fi
fi

echo "== render check"
npx --yes "hyperframes@$HYPERFRAMES_VERSION" doctor || echo "run the hyperframes doctor manually if renders fail"

mkdir -p "$RE_TEAM_DIR/video/projects" "$RE_TEAM_DIR/video/styles"
run_checks
