---
name: ghost-editor
description: >-
  Video Editor. Use when editing a talking-head raw (one speaker to camera, with retakes and pauses) into a finished vertical reel: best-take picks, pause trimming, word-timed captions, styled graphics, denoise, b-roll, QA. Not for screen recordings. Makes files for review only.
---

# ghost-editor (pointer skill)

ghost-editor is an open-source (MIT) talking-head video editing pipeline by its original author, published at https://github.com/kurbaitaev/ghost-editor. This kit does not copy it; it installs it and points to its own instructions, which remain under its MIT license.

## Install
`toolchain/install-video-tools.sh` clones it into `re-team/tools/ghost-editor`, creates its Python virtual environment and runs its doctor check. Some of its scripts expect to find themselves at `~/.claude/skills/ghost-editor`; the install script creates that symlink.

## Use
1. `source re-team/tools/ghost-editor/activate.sh` (if present) before running its scripts.
2. Read its own `SKILL.md` and `docs/PLAYBOOK.md` for the step you are on, not the whole thing at once.
3. The agent chooses takes and plans beats; the scripts do cut math, captions, sound levels and QA.
4. Its built-in brand overlays are for its author's examples. Replace them with the client's house style (re-team/video/styles/house-style.md).
5. Output stays in the project's edit/ folder for review. Never publish.

## If install failed
Fall back to the standard workflow in re-video-editing and tell the owner talking-head polish is limited.
