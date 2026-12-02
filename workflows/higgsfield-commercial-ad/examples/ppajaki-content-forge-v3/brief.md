# Dong-A Publishing Ppajaki × Content Forge — Commercial Ad v3 (Higgsfield-Directed Hybrid)

## Creative Brief
- **Product**: Dong-A Publishing Content Forge (PDF -> CMS Auto-Conversion -> Smart eBook & Smart PPT -> Easy Edit -> One-Click Publish -> Classroom Smartboard & Student Tablet)
- **Character Anchor**: Official Dong-A Publishing 3D Ppajaki (`ppajaki_master_ref.png`)
- **Target Format**: 1920x1080, 24fps, 16:9 YouTube Commercial (42.4s final)
- **Core Upgrade vs v1/v2**:
  1. **0–2s Pattern Interrupt Hook** (`social-hook`): Drop static intro card. Open frame 0 in motion with cool steel-blue late-night overtime PDF overwhelm flipping via click into warm golden portal light.
  2. **Shot-Size Alternation & Hero Hold** (`shotlist-director`, `higgsfield-camera`): Wide/Dutch Night Hook -> Real UI Motion -> Morning Medium -> **Low-Angle 85mm F1.4 Hero Hold** -> Real Smart PPT UI Demo -> MCU Stylus Edit -> **45mm Macro ECU Click Insert** -> 3-Device UI Publish Montage -> Wide Sunlit Classroom Payoff -> Brand Lockup.
  3. **Native 1.0x Speed Lock**: Zero artificial slow-mo stretching (`v2` stretched 7.8s clips to 8–9s). Every Veo clip plays at native 1.0x speed.
  4. **Deterministic Code-Driven Real UI Motion** (`motion-graphics`): Headless Chromium HTML/CSS animations driven by `window.renderAt(t)` using actual Content Forge `.webp` captures and official design tokens.
  5. **4-Layer Commercial Audio**: Punchy Korean VO (`ElevenLabs Eleven v4` — Anna Kim), 7 cut-synced procedural SFX WAVs, sidechain-ducked upbeat BGM, mastered to `-14 LUFS` / True Peak `<= -1.0 dBFS`.
  6. **Information-Gap Thumbnail**: Before/After diagonal split (`야근 PDF` cool-blue vs `다음 날 뿅!` warm-gold hero + real Smart PPT card).

## 10-Beat Shotlist (Final Rendered Timings: 42.436s)
| Beat | Start | Dur | Source | Shot Grammar | VO Copy (KR) | Kinetic Overlay / SFX |
|---|---|---|---|---|---|---|
| 01 | 0.00s | 4.25s | NEW Veo 3.1 `ad_v1_night_hook` | Dutch -> Super Dolly In (Cool->Warm) | 교과서 디지털화, 아직도 밤새 수작업하세요? | "아직도 밤새 수작업?" -> "PDF 한 번이면 끝." / sub_impact + ui_click |
| 02 | 4.13s | 3.25s | HTML UI `ui_01_pdf_to_cms` | 3D Card Drop + Scan Sweep | PDF만 넣어두고 퇴근하면 끝. | Real `page-5.webp` -> `shelf-card.webp` / whoosh + scan_sweep + chime |
| 03 | 7.26s | 4.90s | Veo 3.1 `v2_morning_cms` (1.0x) | Medium 3/4 Morning Warm | 다음 날 아침, 문항과 정답까지 스마트 이북으로 완성! | "09:00 AM · 스마트 이북 자동 완성" / sparkle_rise |
| 04 | 12.04s | 5.75s | NEW Veo 3.1 `ad_v2_hero_lowangle` | **Low Angle 85mm F1.4 Hero Hold** | 클릭 한 번에 스마트 PPT로 뿅! 디지털 콘텐츠, 참 쉽네! | "스마트 PPT로 뿅!" -> "디지털 콘텐츠, 참 쉽네!" / magic_pop + sub_impact |
| 05 | 17.67s | 5.55s | HTML UI `ui_02_smart_ppt_demo` | 3D Device Push + Cursor Tap Reveal | 정답 가림막부터 입체 도형까지, 수업 화면이 그대로 살아납니다. | Real Smart PPT answer reveal + 3D popup / ui_click + magic_pop |
| 06 | 23.10s | 3.30s | Veo 3.1 `v4_easy_edit` (1.0x) | MCU Relaxed Stylus Edit | 수정도 클릭 몇 번이면 바로 끝. | "간단 편집 · 문항 & 정답 수정" / whoosh + ui_click |
| 07 | 26.28s | 3.00s | NEW Veo 3.1 `ad_v3_ecu_publish` | **45mm Macro ECU Insert + Dolly In** | 그리고 원클릭 출판! | "ONE-CLICK · 원클릭 출판" / sub_impact + publish_chime |
| 08 | 29.16s | 3.67s | HTML UI `ui_03_publish_montage` | Fast Multi-Device Fan-out Montage | 이북과 스마트 PPT 동시 배포! | Smartboard + Tablet + CMS cards / whoosh + chime |
| 09 | 32.71s | 5.00s | Veo 3.1 `v6_classroom_users` (1.0x) | Wide Sunlit Classroom Payoff | 선생님은 전자칠판으로, 학생은 태블릿에서 생생하게. | "교실 현장 즉시 활용 · 전자칠판 & 태블릿" / sparkle_rise |
| 10 | 37.59s | 4.85s | HTML UI `ui_04_brand_lockup` | Brand Lockup + CTA (Held 2.5s+) | 동아출판 빠작이 × Content Forge 스마트 이북! | Solo Ppajaki + Content Forge Lockup / publish_chime |
