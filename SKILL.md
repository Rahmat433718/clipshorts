---
name: clipshorts
description: Cut vertical 1080x1920 clips from long videos for TikTok, YouTube Shorts and Reels, with optional facecam rectangle overlay. Use when the user wants to clip a podcast, stream or long video into Shorts.
---

# ClipShorts

Cut a vertical clip from a long video with one command.

## Usage

```bash
python3 clipshorts.py podcast.mp4 --start 00:12:30 --duration 60 -o clip1.mp4
python3 clipshorts.py gameplay.mp4 --start 300 --duration 45 --facecam cam.mp4 -o clip2.mp4
```

Options: `--start` (seconds or HH:MM:SS), `--duration`, `--facecam`, `--facecam-width 420`, `--crf 20`.

Requires Python 3 and ffmpeg on PATH. Output is 1080x1920, 30fps, H.264 + AAC.
