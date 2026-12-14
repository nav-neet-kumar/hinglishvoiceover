# TechWestNews — Daily Reel Video Assembly Guide

This repository hosts the automated daily Hinglish tech news pipeline for **TechWestNews** ("TECH NEWS FOR A SMARTER TOMORROW").

## Daily Generated Inputs (`news/YYYY-MM-DD/`)
Each day (generated at 8:00 AM IST by `.github/workflows/daily_reel.yml`), `news/YYYY-MM-DD/` contains:
- `script.txt` — Narration script (Devanagari Hindi + English tech terms, ~1 minute) plus `AUDIO_URL`.
- `audio.wav` — 24 kHz mono studio-normalized male voiceover (`gemini-2.5-flash-preview-tts`, `Fenrir`/`Charon`).
- `captions.srt` — Sentence-level SRT timestamps aligned to `audio.wav`.
- `sources.txt` — Original RSS headlines, sources, timestamps, URLs, and summaries used to generate `script.txt`.
- `youtube.txt` — Ready-to-post YouTube Shorts title, description, hashtags, and tags.

## Brand Logos (`assets/logo/`) — DO NOT Use Plain "TechWestNews" Text Instead of the Logo
Always use the actual image assets in `assets/logo/`:
- `assets/logo/twn-transparent-logo.png` (`2170x725`, **transparent background with white `"Tech"`/`"News"` text and electric-blue `"West"` + swoosh**) — **Primary logo** for dark/deep-blue video headers, overlays, and the follow end-screen.
- `assets/logo/twn-horizontal-logo.png` (`2095x750`, **white background with black `"Tech"`/`"News"` text and electric-blue `"West"` + swoosh**) — Use only on light/white surfaces or cards.
- `assets/logo/favicon-twn.png` (`564x552`, square `T` + blue swoosh + pixel sparks on white) — Compact icon/badge.
- `assets/logo/twn-yt-banner.png` (`2752x1536`, white background banner) — Full-width banner slate.

## Brand Theme & Visual Style
- **Color Palette (matching the TechWestNews logo):**
  - Background: Deep dark navy / midnight blue (`#060D1F` to `#0B1836`) so `twn-transparent-logo.png` reads crisply.
  - Primary Accent Blue: Electric blue (`#0066FF` to `#00A8FF` gradient, matching the `"West"` & swoosh in the logo).
  - Secondary Highlight: Cyan pixel accent (`#00B4FF`) & crisp white (`#FFFFFF`) typography.
- **Format:** `1080x1920` (9:16, 30 fps, H.264 + AAC) `.mp4` Instagram Reel / YouTube Short (`reel.mp4`).
- **Layout & Assembly:**
  - Place `assets/logo/twn-transparent-logo.png` cleanly in the top header safe zone (never replace it with plain text).
  - Reuse the blue theme, caption styling, India map visual elements, and branded follow screen (using `twn-transparent-logo.png`).
  - Clean `audio.wav` if needed (check/trim dead pauses or `"aa"` artifacts), add subtle background music (~10–15% under voice), and keep `captions.srt` synced.
  - Generate fresh visuals/story cards for each day's 5+ stories.

## Optional Fact-Check Mode
If the user says **`fact-check`** (or asks to verify before rendering):
1. Compare every company name, figure, and claim in `news/<YYYY-MM-DD>/script.txt` against `news/<YYYY-MM-DD>/sources.txt` (and live web search if enabled).
2. Report a concise story-by-story verification table (`Verified` / `Needs edit` + source link) and flag any discrepancy before rendering the MP4.
3. Also review/refine `youtube.txt` if any fact changed.
