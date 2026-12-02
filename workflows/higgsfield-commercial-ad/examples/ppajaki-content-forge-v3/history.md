# Production History — Dong-A Publishing Ppajaki × Content Forge

Versioned history tracking the evolution from v1 promo to v3 Higgsfield-Directed Hybrid Commercial Ad.

## Releases

### v3 — Higgsfield-Directed Hybrid Commercial Ad (2026-12-02)
- **YouTube (Unlisted)**: `https://youtu.be/agjdITWVRvQ` (ID: `agjdITWVRvQ`, Channel: `공유` / `UCkYZel8a-aj1BJdj6pYDr5w`)
- **Deliverables**:
  - Video: `1920x1080`, `24fps`, `42.436s`, `38.9 MB` (H.264 7.2 Mbps + 48kHz stereo AAC 192 kbps)
  - Thumbnail: `1280x720` JPEG (`185 KB`) — Before/After Information-Gap Split
  - Audio Loudness: `-14 LUFS` target (`mean_volume: -17.0 dB`, `max_volume: -0.7 dB`)
- **Stack & Credits Used (Already-Secured Accounts)**:
  - Google Flow `/u/2` (secured SharePoint credit account, Project `6db06d65-d416-4284-92f7-e059b5af0620`):
    - 3× Nano Banana 2.1 2K keyframes (`ad_kf1_night_hook`, `ad_kf2_hero_lowangle`, `ad_kf3_ecu_publish`): `0 credits`
    - 3× Veo 3.1 Quality 16:9 1080p clips (`ad_v1_night_hook`, `ad_v2_hero_lowangle`, `ad_v3_ecu_publish`): `300 credits` (`23,334 -> ~23,034` remaining)
    - Reused 3× v2 Veo 3.1 clips at native `1.0x` (`v2_morning_cms`, `v4_easy_edit`, `v6_classroom_users`): `0 additional credits`
  - Headless Chromium (`motion-graphics` engine): 4 deterministic real Content Forge UI motion clips (`ui_01_pdf_to_cms.mp4` 3.25s, `ui_02_smart_ppt_demo.mp4` 5.54s, `ui_03_publish_montage.mp4` 3.67s, `ui_04_brand_lockup.mp4` 4.50s + 0.35s hold)
  - ElevenLabs `Eleven v4` (`Anna Kim - Tender, Calm and Clear`, Seoul Korean): 10 beat VO tracks (`b01`–`b10`)
  - Procedural SFX (`scripts/gen_sfx.py`): 7 license-free 48kHz stereo WAVs + sidechain-ducked BGM (`Carefree`, CC-BY 4.0)
- **Key Upgrades vs v2**:
  - Removed static intro card; opened at frame 0 in cool-to-warm pattern interrupt motion
  - Enforced native `1.0x` Veo playback (zero slow-mo stretching)
  - Interleaved 4 real-product Chromium UI motion beats with 6 Veo cinema beats (alternating wide/UI/medium/85mm low-angle hero/UI/MCU/45mm macro ECU/UI/wide/lockup)
  - Added cut-synced procedural SFX layer + sidechain BGM ducking (`-14 LUFS`)
  - Passed 10-beat frame QA + 1280×720 thumbnail QA via `vision_analyze`
- **Engineering Lessons Captured**:
  - Flow start-frame popover requires DOM `el.click()` rather than `page.mouse.click` to populate `flow-ingredient-bar`
  - Always verify downloaded Flow clips with `shasum -a 256`; grid-order downloader fixes identical-file downloads without re-spending credits
  - Replacing `-loop 1 -i overlay.png` + `rgba` overlay with single-read `loop=loop=-1:size=1:start=0` + `format=yuv420` cut FFmpeg segment render time from ~20 min to ~15s

### v2 — ElevenLabs Eleven v4 Voice Upgrade (2026-12-02)
- **YouTube (Unlisted)**: `https://youtu.be/f3U14BR3ccQ` (`61.10s`, `1920x1080 24fps`, `mean_volume: -17.0 dB` / `max_volume: -0.7 dB`)
- **Upgrades**: Replaced initial TTS with ElevenLabs `Eleven v4` Korean female voice (`Anna Kim - Tender, Calm and Clear`, `303 / 10,000` credits used, `9,697` remaining).

### v1 — Initial Google Flow + Narration Promo (2026-12-02)
- **YouTube (Unlisted)**: `https://youtu.be/IfPf-VmyefE`
- **Stack**: Google Flow `/u/2` 5 keyframes + 6 Veo 3.1 clips (`v1`–`v6`) + initial Korean narration.
