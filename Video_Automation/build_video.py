#!/usr/bin/env python3
"""
build_video.py — يجمّع صور + تعليق صوتي + ترجمة في فيديو MP4، بـ FFmpeg (مجاني).

الفكرة: الصور بتتقسم على مدة الصوت بالتساوي، كل صورة بتاخد نفس الوقت،
والصوت والترجمة بيتحطوا فوق. النتيجة فيديو جاهز للنشر.

الاستخدام:
    python Video_Automation/build_video.py --images images/final --audio voice.wav \
        --subtitles subs.srt --out final.mp4 --size 1920x1080
"""

import argparse
import os
import shutil
import subprocess
import sys


def audio_duration(path: str) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def main() -> None:
    parser = argparse.ArgumentParser(description="تجميع فيديو من صور وصوت")
    parser.add_argument("--images", required=True, help="مجلد الصور (مرتب أبجديًا)")
    parser.add_argument("--audio", required=True, help="ملف التعليق الصوتي")
    parser.add_argument("--out", required=True)
    parser.add_argument("--subtitles", help="ملف SRT (اختياري)")
    parser.add_argument("--size", default="1920x1080")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--crf", type=int, default=20, help="جودة الفيديو (أقل = أعلى جودة)")
    parser.add_argument("--font-size", type=int, default=18)
    args = parser.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} مش موجود. نصّبه الأول (شوف README الرئيسي).")
    if not os.path.exists(args.audio):
        sys.exit(f"الصوت مش موجود: {args.audio}")

    images = sorted(
        os.path.join(args.images, n) for n in os.listdir(args.images)
        if n.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    )
    if not images:
        sys.exit(f"مفيش صور في: {args.images}")

    width, height = (int(x) for x in args.size.lower().split("x"))
    total = audio_duration(args.audio)
    per_image = max(total / len(images), 0.5)
    print(f"{len(images)} صورة × {per_image:.1f} ثانية = {total:.1f} ثانية")

    cmd = ["ffmpeg", "-y"]
    filters = []
    for i, img in enumerate(images):
        cmd += ["-loop", "1", "-t", f"{per_image:.3f}", "-i", img]
        filters.append(
            f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=black,"
            f"setsar=1,fps={args.fps},trim=duration={per_image:.3f},setpts=PTS-STARTPTS[v{i}]"
        )

    audio_index = len(images)
    cmd += ["-i", args.audio]

    concat_inputs = "".join(f"[v{i}]" for i in range(len(images)))
    filters.append(f"{concat_inputs}concat=n={len(images)}:v=1:a=0[vcat]")

    last = "[vcat]"
    if args.subtitles:
        srt = args.subtitles.replace("\\", "/").replace(":", "\\:")
        style = f"FontSize={args.font_size},Outline=1,Shadow=0,MarginV=30"
        filters.append(f"[vcat]subtitles='{srt}':force_style='{style}'[vout]")
        last = "[vout]"

    cmd += ["-filter_complex", ";".join(filters), "-map", last, "-map", f"{audio_index}:a"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart", args.out]

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    print("بنبني الفيديو...")
    subprocess.run(cmd, check=True)
    print(f"خلص: {args.out}")


if __name__ == "__main__":
    main()
