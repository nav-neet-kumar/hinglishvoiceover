# TechWestNews — Daily Reel Video Assembly Guide

This repository hosts the automated daily Hinglish tech news pipeline for **TechWestNews**.

## Daily Generated Inputs (`news/YYYY-MM-DD/`)
Each day (generated at 8:00 AM IST by `.github/workflows/daily_reel.yml`), the latest folder under `news/YYYY-MM-DD/` contains:
- `script.txt` — Narration script (Devanagari Hindi + English tech terms, ~1 minute) plus `AUDIO_URL`.
- `audio.wav` — 24 kHz mono studio-normalized voiceover (`gemini-2.5-flash-preview-tts`).
- `captions.srt` — Sentence-level SRT timestamps aligned to `audio.wav`.

## Brand Logos (`assets/logo/`)
Use these TechWestNews brand assets when building videos:
- `assets/logo/twn-transparent-logo.png` (`2170x725`, transparent background) — Primary overlay/watermark logo for video top header or corner branding.
- `assets/logo/twn-horizontal-logo.png` (`2095x750`) — Wide horizontal logo for top news-ticker bars or end cards.
- `assets/logo/favicon-twn.png` (`564x552`, square) — Compact channel icon/badge.
- `assets/logo/twn-yt-banner.png` (`2752x1536`) — Banner graphic for backgrounds or outro slates.

## Video Assembly Requirements (Stage 2)
When asked to create today's Reel video:
1. Pick the latest dated folder in `news/YYYY-MM-DD/` (or the date requested).
2. Output a vertical **`1080x1920`** (9:16, 30 fps, H.264 + AAC) `.mp4` Instagram Reel / YouTube Short (`news/YYYY-MM-DD/reel.mp4`).
3. Keep `audio.wav` synced with `captions.srt` (trim only dead silence > 0.4s if needed and adjust subtitle timestamps accordingly).
4. Include clean, high-contrast animated/styled captions (safe zone inside `y: 1250-1650`) and place `assets/logo/twn-transparent-logo.png` cleanly in the top safe zone (`y: ~120`).
5. Use dynamic tech-news visuals/cards matching each story in `script.txt` and finish with a crisp TechWestNews follow CTA card.
