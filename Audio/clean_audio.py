#!/usr/bin/env python3
"""
clean_audio.py — تنظيف الصوت بـ FFmpeg (LGPL/GPL، مجاني).

بيعمل بالترتيب:
  1. قطع الترددات الواطية (هوا المايك) والعالية (وش).
  2. إزالة ضوضاء ثابتة (afftdn).
  3. ضغط ديناميكي بسيط عشان الصوت يبان متساوي.
  4. (اختياري) توحيد مستوى الصوت لمعيار النشر -14 LUFS.

الاستخدام:
    python Audio/clean_audio.py in.wav --out clean.wav
    python Audio/clean_audio.py in.wav --out clean.wav --loudnorm
"""

import argparse
import os
import shutil
import subprocess
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="تنظيف صوت بـ FFmpeg")
    parser.add_argument("input")
    parser.add_argument("--out", required=True)
    parser.add_argument("--highpass", type=int, default=80, help="قطع الترددات الواطية (هرتز)")
    parser.add_argument("--lowpass", type=int, default=12000, help="قطع الترددات العالية (هرتز)")
    parser.add_argument("--noise", type=int, default=-25, help="شدة إزالة الضوضاء (ديسيبل)")
    parser.add_argument("--loudnorm", action="store_true", help="توحيد مستوى الصوت للنشر")
    parser.add_argument("--trim-silence", action="store_true", help="قص السكوت من الأول والآخر")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("FFmpeg مش موجود. نصّبه الأول (شوف README الرئيسي).")
    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")

    filters = [
        f"highpass=f={args.highpass}",
        f"lowpass=f={args.lowpass}",
        f"afftdn=nf={args.noise}",
        "dynaudnorm=f=200:g=5",
    ]
    if args.trim_silence:
        filters.append("silenceremove=start_periods=1:start_threshold=-50dB:stop_periods=-1:stop_threshold=-50dB")
    if args.loudnorm:
        filters.append("loudnorm=I=-14:TP=-1.5:LRA=11")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-i", args.input, "-af", ",".join(filters), args.out]
    print("بننضّف الصوت...")
    subprocess.run(cmd, check=True)
    print(f"خلص: {args.out}")


if __name__ == "__main__":
    main()
