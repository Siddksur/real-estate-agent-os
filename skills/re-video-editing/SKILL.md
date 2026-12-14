---
name: re-video-editing
description: >-
  Video Editor. Use to edit raw real estate footage (listing tours, market updates, deal breakdowns, talking-head reels) into finished vertical videos with captions, using the installed toolchain and the client's house style.
---

# Real estate video editing

## Setup check (first job and after updates)
Run `bash re-team/toolchain/install-video-tools.sh --check` (copied from the repo's toolchain/ at install). If anything is missing, report it to the Chief of Staff and the owner instead of producing a lower-quality edit.

## Workspace
`re-team/video/`
- `styles/house-style.md`: created from `reference/house-style-template.md` with the owner's brand. Status "draft" until the owner approves it.
- `styles/<creator>.md`: reverse-engineered creator styles.
- `projects/<slug>/source/` read-only copy of raw footage (chmod 444, record sha256 before and after); `projects/<slug>/edit/` deliverables.

## Workflow (12 steps)
1. Bring in raw: copy to source/, never modify originals.
2. Transcribe locally (Whisper) with word timings. Transcription runs on the computer; no paid voice service is used.
3. Look at the footage: sample frames, note retakes, b-roll, light and audio problems.
4. Plan cuts: best take per line, remove pauses and filler, keep the hook in the first 2 seconds.
5. Test grade on a few frames.
6. Cut and grade.
7. Build the composition: captions (word-timed, house style), lower thirds, zooms, b-roll, end card with logo and brokerage line.
8. Check: compliance (no street address or MLS number on screen unless approved, brokerage identification where required), spelling, caption timing.
9. Render 1080x1920, 30 fps, H.264 + AAC 192 kbps 48 kHz.
10. Self-check: watch frames at each cut, look for flashes, black frames, caption overlaps.
11. Master audio: two-pass loudness normalization to about -14 LUFS integrated, -1 dBTP.
12. Deliver to edit/: <name>-FULL-QUALITY.mp4, <name>-share.mp4 (about 3.5 Mbps), <name>-captions.txt (post caption, short version, hook options), project.md (decisions, takes, style, compliance checks, QA, sha256), source/ (rebuild files).

## Talking-head footage
Load ghost-editor and follow it for best-take picks, pause trimming and captions. Its brand overlays do not apply; use the house style.

## Reference videos
When the owner shares a creator's reel, analyze cut pace, caption style, fonts, zooms, b-roll, music and transitions; write styles/<creator>.md; ask which style to use when unclear.

## Handoff
Send the finished files' location to Content & Social; tell the Chief of Staff. Never post.
