# TechWestNews Reel Guide

## Inputs (`news/<YYYY-MM-DD>/`)
- `script.txt` — Hinglish script + `AUDIO_URL`
- `audio.wav` — 24 kHz male voiceover
- `captions.srt` — Subtitle timestamps
- `sources.txt` — RSS headlines, URLs, summaries (for fact-checking)

## Logos (`assets/logo/`)
- `twn-transparent-logo.png` (white text + blue "West", transparent bg) — **Required** on dark headers & follow end-screen. Never use plain "TechWestNews" text.
- `twn-horizontal-logo.png` (black text, white bg) — Light cards only.
- `favicon-twn.png` (square icon), `twn-yt-banner.png` (banner).

## Video Spec (`1080x1920`, 30fps MP4)
- Reuse our established Reel template (blue theme `#060D1F`–`#0B1836` bg, `#0066FF`–`#00A8FF` accents, captions, India map, follow screen).
- Clean `audio.wav` (trim long pauses / `"aa"` glitches), sync `captions.srt`, add subtle tech background music (~10–15% under voice).
- Generate fresh visuals for that day's 5 stories.
- Also output a concise **YouTube Shorts Title, Description, Hashtags & Tags** from `script.txt`.

## Fact-Check Option
If asked to `fact-check` (or verify), cross-check `script.txt` claims/numbers against `sources.txt` and flag any mismatch before rendering.
