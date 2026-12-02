# Higgsfield-Directed Hybrid Commercial Ad Workflow

Reusable production system for creating 30–45 second cinema-grade product commercial videos by combining **Higgsfield ad-direction grammar**, **Google Flow (`/u/2` SharePoint credits: Nano Banana 2.1 + Veo 3.1 Quality)**, **deterministic Chromium HTML/CSS real UI motion**, **ElevenLabs Eleven v4 commercial narration**, and **4-layer broadcast audio mastering (`-14 LUFS`)**.

## Core Architecture

1. **Directorial Grammar (Higgsfield Ad Stack)**
   - **0–2s Pattern Interrupt Hook** (`social-hook`): Open frame 0 in motion with cool-to-warm contrast — never a static title card.
   - **Shot-Size Alternation & Hero Hold** (`shotlist-director`, `higgsfield-camera`): Never 3 consecutive medium shots. Alternate Wide/Dutch -> Real UI Motion -> Medium -> **5s+ Low-Angle 85mm F1.4 Hero Hold** -> Real UI Demo -> MCU -> **45mm Macro ECU Insert** -> UI Montage -> Wide Payoff -> Brand Lockup.
   - **Native 1.0x Speed Lock**: Zero artificial slow-motion stretching of Veo clips; trim to beat length instead.
   - **Information-Gap Thumbnail** (`higgsfield-youtube-thumbnail`): Before/After diagonal split with mobile-legible 3–4 word hook + real UI card proof.

2. **Hybrid Visual Pipeline**
   - **Character-Locked AI Cinema (`Google Flow /u/2`)**: Master 3-view character sheet -> Nano Banana 2.1 2K keyframes (0 credits) -> Veo 3.1 Quality 16:9 1080p clips (start-frame anchored, zero text inside generated imagery).
   - **Deterministic Real Product UI Motion (`motion-graphics` engine)**: Headless Chromium + Playwright frame-exact `window.renderAt(t)` composition using real product screenshots/assets and official brand design tokens.

3. **4-Layer Commercial Audio**
   - Layer 1: Punchy beat-by-beat Korean/English commercial VO (`ElevenLabs Eleven v4`, silence-trimmed).
   - Layer 2: Cut-synced procedural SFX WAVs (`whoosh`, `ui_click`, `scan_sweep`, `magic_pop`, `sub_impact`, `publish_chime`, `sparkle_rise`).
   - Layer 3: Upbeat instrumental BGM with sidechain ducking (`threshold=0.025, ratio=6`).
   - Master: `loudnorm=I=-14:TP=-1.0:LRA=7`, 48kHz stereo AAC 192k.

## Directory Layout

```text
workflows/higgsfield-commercial-ad/
  README.md
  workflow.md
  prompts/shotlist-template.md
  templates/flow-batch-template.json
  scripts/gen_sfx.py
  examples/ppajaki-content-forge-v3/
    brief.md
    history.md
```
