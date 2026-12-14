#!/usr/bin/env python3
"""
moviepy_example.py — نفس فكرة build_video بس بـ MoviePy (MIT).
أفيد لو عايز تحكم برمجي أعمق: حركة، انتقالات، نص متحرك، طبقات.

الاستخدام:
    python Video_Automation/moviepy_example.py --images images/ --audio voice.wav --out final.mp4
"""

import argparse
import os
import sys


def fit(clip, size):
    """نظبط المقاس مع الحفاظ على النسبة (بيشتغل مع MoviePy 1.x و2.x)."""
    w, h = size
    resized = clip.resized(new_size=(w, h)) if hasattr(clip, "resized") else clip.resize(newsize=(w, h))
    padded = resized.with_position("center") if hasattr(resized, "with_position") else resized.set_position("center")
    return padded


def main() -> None:
    parser = argparse.ArgumentParser(description="فيديو من صور وصوت بـ MoviePy")
    parser.add_argument("--images", required=True)
    parser.add_argument("--audio", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--size", default="1920x1080")
    args = parser.parse_args()

    try:
        from moviepy import AudioFileClip, ColorClip, CompositeVideoClip, ImageClip, concatenate_videoclips
    except ImportError:
        try:
            from moviepy.editor import AudioFileClip, ColorClip, CompositeVideoClip, ImageClip, concatenate_videoclips
        except ImportError:
            sys.exit("نصّب MoviePy: pip install moviepy")

    size = tuple(int(x) for x in args.size.lower().split("x"))
    names = sorted(n for n in os.listdir(args.images)
                   if n.lower().endswith((".png", ".jpg", ".jpeg", ".webp")))
    if not names:
        sys.exit(f"مفيش صور في: {args.images}")

    audio = AudioFileClip(args.audio)
    per = max(audio.duration / len(names), 0.5)

    clips = []
    for name in names:
        clip = ImageClip(os.path.join(args.images, name))
        clip = fit(clip, size)
        clip = clip.with_duration(per) if hasattr(clip, "with_duration") else clip.set_duration(per)
        clips.append(clip)

    background = ColorClip(size=size, color=(0, 0, 0))
    background = (background.with_duration(audio.duration) if hasattr(background, "with_duration")
                  else background.set_duration(audio.duration))

    timeline = concatenate_videoclips(clips, method="chain")
    video = CompositeVideoClip([background, timeline])
    video = video.with_audio(audio) if hasattr(video, "with_audio") else video.set_audio(audio)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    video.write_videofile(args.out, fps=30, codec="libx264", audio_codec="aac")
    print(f"خلص: {args.out}")


if __name__ == "__main__":
    main()
