# Higgsfield-Directed Hybrid Commercial Ad — Playbook

Goal: Turn a product, mascot/brand identity, and real UI assets into a ~35–45s YouTube commercial ad using already-secured credits (Google Flow `/u/2` + ElevenLabs) plus deterministic Chromium motion graphics, verified frame-by-frame before upload.

## Default Production Profile

- **Resolution / Rate**: `1920x1080`, `24fps`, `yuv420p`, `h264`, `+faststart`
- **Runtime**: 35–45 seconds (10 tight beats, 2.6–5.5s per beat)
- **Visual Split**: ~55–60% Veo 3.1 Quality 1.0x character/world cinema + ~40–45% deterministic HTML/CSS real UI motion
- **Voice**: ElevenLabs `Eleven v4` (Korean default: `Anna Kim - Tender, Calm and Clear`, Seoul accent)
- **Audio Target**: `-14 LUFS`, True Peak `<= -1.0 dBFS`, 48kHz stereo AAC 192k
- **Thumbnail**: `1280x720` JPEG (< 2MB), Before/After Information-Gap Split

## End-to-End Production Loop

### 1. Brief & 10-Beat Shotlist
- Define product promise, visual anchor (master character sheet), real UI assets, and brand palette tokens.
- Lock shot grammar across all 10 beats so consecutive shots always vary scale, lighting temperature, or medium (AI cinema vs real UI).
- Write tight commercial VO lines (<= 14 words / <= 4s per beat; total ~240–280 Korean chars).

### 2. Character-Locked Keyframes (Google Flow `/u/2` — Nano Banana 2.1)
- Verify account is the credit-bearing Flow `/u/2` account (`<secured-flow-account>`) before any submission.
- Attach `master_ref.png` as reference ingredient; generate `2K`, `16:9` keyframes (`0 credits` on Flow Pro/Ultra).
- Mandatory prompt suffix: `Zero text, zero letters, zero watermark.`
- Visually inspect EVERY keyframe via `vision_analyze` (check silhouette, face/eyebrows/accessories, lighting contrast, zero pseudo-text) before spending video credits.

### 3. Hero Video Clips (Google Flow `/u/2` — Veo 3.1 Quality)
- Switch to Video -> `Frames` (`시작 프레임`) and upload each verified keyframe.
- Model: `Veo 3.1 - Quality`, `16:9`, `1080p` download.
- After download, run `shasum -a 256` and `ffprobe` to ensure zero duplicate downloads and exact `1920x1080 24fps`.
- **Rule**: Never stretch clips past `1.0x` (`setpts` slow-mo degrades animation energy).

### 4. Deterministic Real UI Motion Graphics (Headless Chromium)
- Build pure-function `MG.scene` compositions driven by `window.renderAt(t)` (zero `Date`, `performance.now()`, `requestAnimationFrame`, or `Math.random`).
- Embed real product `.webp/.png` UI captures and brand CSS tokens.
- Render preview stills (`--stills`) first and inspect with `vision_analyze` for overlap, clipping, and typography balance.
- Once clean, render full `1920x1080 24fps` MP4 clips with `--workers 4 --crf 16`.

### 5. Commercial Narration (ElevenLabs `Eleven v4`)
- Generate beat-by-beat VO tracks (`b01`..`b10`) via Ego Lite browser session on ElevenLabs.
- Trim leading/trailing silence (`silenceremove -45dB`), resample to `48kHz` stereo WAV, and measure exact durations via `ffprobe`.

### 6. Procedural SFX & 4-Layer Broadcast Audio Master
- Synthesize license-free 48kHz stereo SFX WAVs (`gen_sfx.py`): `whoosh_fast`, `ui_click`, `scan_sweep`, `magic_pop`, `sub_impact`, `publish_chime`, `sparkle_rise`.
- Align SFX cue offsets to visual hits (mouse click, scan sweep start, 3D pop eruption, launch button press, publish toast).
- Sidechain-duck BGM under VO (`threshold=0.025:ratio=6:attack=20:release=260`) and master final mix to `-14 LUFS / TP -1.0 dBFS`.

### 7. Composite, Thumbnail & Visual QA Gate
- Composite all 10 segments with tight commercial transitions (`0.12s` wipeleft/fade/smoothleft), kinetic hook/hero headlines, and non-overlapping captions (`bottom_center` on cinema shots, `top_right`/`bottom_right` on UI shots).
- Generate `1280x720` Information-Gap Split thumbnail (`Before` cool-blue vs `After` warm-gold hero + real UI badge).
- Extract 1 verification frame per beat (10 frames total) + thumbnail and inspect ALL with `vision_analyze`.
- Verify `ffprobe` streams, duration, and `volumedetect` mean/max dB.

### 8. YouTube Unlisted Publish & Verification
- Upload as `unlisted` (`일부 공개`) with `LANGUAGE_LABEL=한국어`, `ALTERED_CONTENT=0`, custom `1280x720` thumbnail.
- Verify HD processing completion (`youtube-verify-details.mjs`) before delivering link and requesting public-release approval.

## Pitfalls & Hard Rules Learned

1. **Flow `/u/2` Account Guard**: Always verify the credit-bearing `/u/2` account in the account dialog before generating; default `/u/0` may have 0 credits.
2. **Ego Lite Task Space Recovery**: Numeric `space_id` can expire across restarts; auto-fallback to named `taskSpace(space_name)` and persist the active `spaceId`.
3. **Submit Button Race**: Wait `800ms` after filling the Flow prompt box before clicking submit so the button finishes enabling.
4. **Existing-File Skip Check**: Flow downloads images as `.jpg` or `.png` depending on model; check all image extensions (`['.png', '.jpg', '.jpeg', '.webp']`) to prevent duplicate generations.
5. **UI Caption Non-Overlap**: Real UI motion scenes carry bottom STEP/chrome bars; place narration captions in `top_right` or `bottom_right` rather than `bottom_center`.
6. **Turnaround Crop Check**: When cropping a solo mascot from a 3-view reference sheet, visually inspect edges for neighboring cape/limb slivers.
7. **Flow Start-Frame Popover & Duplicate Download Guard**: Click Flow popover `[role="option"]` via DOM `el.click()` rather than `page.mouse.click` so the ingredient bar attaches reliably. After batch video downloads, verify distinct `shasum -a 256` hashes; if the batch runner saves the same tile repeatedly, run a grid-order downloader targeting each unique `flow-tile-container` image `src`.
8. **FFmpeg PNG Overlay Performance**: Avoid `-loop 1 -i overlay.png` + `rgba` overlay (re-decodes 1080p PNG every frame and triggers software `swscale`, ~2 min/segment). Instead pass `-i overlay.png` once with `format=yuva420p,loop=loop=-1:size=1:start=0,setpts=N/(24*TB)` and `overlay=0:0:format=yuv420:shortest=1` plus `setpts=PTS-STARTPTS` on trimmed clips (~15s total for all 10 beats).
