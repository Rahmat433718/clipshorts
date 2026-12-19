# ClipShorts

Cut vertical 1080x1920 clips from long videos for TikTok, YouTube Shorts and Reels with one command.

## Requirements

- Python 3
- [ffmpeg](https://ffmpeg.org/download.html) on your PATH

## Usage

```bash
# 60-second clip starting at 12:30
python3 clipshorts.py podcast.mp4 --start 00:12:30 --duration 60 -o clip1.mp4

# With a facecam rectangle overlay (top-right)
python3 clipshorts.py gameplay.mp4 --start 300 --duration 45 --facecam cam.mp4 -o clip2.mp4
```

| Flag | Default | Meaning |
|---|---|---|
| `--start` | `0` | Start time, seconds or HH:MM:SS |
| `--duration` | `60` | Clip length in seconds |
| `-o, --output` | `clip.mp4` | Output file |
| `--facecam` | — | Facecam video to overlay as a rectangle |
| `--facecam-width` | `420` | Facecam width in pixels |
| `--crf` | `20` | Video quality (lower = better) |

Output is always 1080x1920, 30fps, H.264 + AAC, ready to upload.

## License

MIT

## Demo

![ClipShorts demo](demo.gif)
