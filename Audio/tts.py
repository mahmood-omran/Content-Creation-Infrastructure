#!/usr/bin/env python3
"""
tts.py — تحويل نص لكلام بمحرك Piper (مجاني، محلي، مفتوح المصدر - GPL-3.0).

محتاج Piper مثبّت على الجهاز + ملف موديل صوت:
    pip install piper-tts
    # وبعدين نزّل صوت من https://github.com/OHF-Voice/piper1-gpl (قسم الأصوات)

الاستخدام:
    python Audio/tts.py script.md --voice ar_JO-kareem-medium.onnx --out voice.wav
"""

import argparse
import os
import re
import shutil
import subprocess
import sys


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    # نشيل تنسيق الماركداون عشان الصوت يطلع كلام عادي مش رموز
    raw = re.sub(r"^#+\s*", "", raw, flags=re.MULTILINE)
    raw = re.sub(r"[*_`>]", "", raw)
    raw = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", raw)  # الروابط تبقى نصها
    return raw.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="نص → صوت بـ Piper")
    parser.add_argument("text_file", help="ملف النص (txt أو md)")
    parser.add_argument("--voice", required=True, help="مسار ملف موديل الصوت .onnx")
    parser.add_argument("--out", default="voice.wav", help="ملف الصوت الناتج")
    parser.add_argument("--speed", type=float, default=1.0, help="سرعة الكلام (1.0 = عادي)")
    args = parser.parse_args()

    if not shutil.which("piper"):
        sys.exit(
            "Piper مش مثبّت. نصّبه:\n"
            "  pip install piper-tts\n"
            "وبعدين نزّل موديل صوت .onnx من مستودع piper1-gpl."
        )
    if not os.path.exists(args.voice):
        sys.exit(f"ملف الصوت مش موجود: {args.voice}")

    text = read_text(args.text_file)
    if not text:
        sys.exit("ملف النص فاضي.")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    cmd = [
        "piper",
        "--model", args.voice,
        "--length_scale", str(round(1.0 / max(args.speed, 0.1), 3)),
        "--output_file", args.out,
    ]
    print("بنولّد الصوت...")
    subprocess.run(cmd, input=text.encode("utf-8"), check=True)
    print(f"خلص: {args.out}")


if __name__ == "__main__":
    main()
