#!/usr/bin/env python3
"""ClipShorts: cut vertical 1080x1920 clips from long videos with ffmpeg.

Give a start time and duration; get a ready-to-upload Short/Reel/TikTok clip.
Optional facecam-style rectangle overlay from a second video.
"""
import argparse, shutil, subprocess, sys

def main():
    p = argparse.ArgumentParser(description="Cut a vertical clip from a long video.")
    p.add_argument("input", help="Source video file")
    p.add_argument("--start", default="0", help="Start time, seconds or HH:MM:SS (default 0)")
    p.add_argument("--duration", type=float, default=60, help="Clip length in seconds (default 60)")
    p.add_argument("-o", "--output", default="clip.mp4")
    p.add_argument("--facecam", help="Optional facecam video to overlay as a rectangle")
    p.add_argument("--facecam-width", type=int, default=420)
    p.add_argument("--crf", type=int, default=20)
    a = p.parse_args()
    if a.duration <= 0:
        sys.exit("--duration must be greater than 0")
    if a.facecam_width < 16:
        sys.exit("--facecam-width must be at least 16")
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found. Install it first: https://ffmpeg.org/download.html")
    base = "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[main]"
    if a.facecam:
        w = a.facecam_width - a.facecam_width % 2; h = int(w * 9 / 16) // 2 * 2
        fc = base + f";[1:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}[cam];[main][cam]overlay=W-w-24:24[v]"
        inputs = ["-ss", str(a.start), "-i", a.input, "-stream_loop", "-1", "-i", a.facecam]
    else:
        fc = base + ";[main]null[v]"
        inputs = ["-ss", str(a.start), "-i", a.input]
    cmd = ["ffmpeg","-y",*inputs,"-t",str(a.duration),"-filter_complex",fc,
           "-map","[v]","-map","0:a?","-c:v","libx264","-preset","veryfast",
           "-crf",str(a.crf),"-c:a","aac","-movflags","+faststart",a.output]
    print("Running:", " ".join(cmd))
    raise SystemExit(subprocess.call(cmd))

if __name__ == "__main__":
    main()
