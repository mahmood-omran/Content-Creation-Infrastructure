#!/usr/bin/env python3
"""
transcribe.py — تفريغ الصوت لنص + ملف ترجمة SRT، بمحرك faster-whisper (MIT، مجاني).

أول تشغيل بينزّل الموديل تلقائيًا (مرة واحدة). مفيش مفاتيح ولا حساب.

الاستخدام:
    python Audio/transcribe.py voice.wav --out-dir projects/x --language ar
    python Audio/transcribe.py voice.wav --out-dir projects/x --model small
"""

import argparse
import os
import sys


def fmt_ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="صوت → نص + SRT")
    parser.add_argument("input")
    parser.add_argument("--out-dir", default=".")
    parser.add_argument("--model", default="small", help="tiny / base / small / medium / large-v3")
    parser.add_argument("--language", default=None, help="كود اللغة زي ar أو en (سيبه فاضي للكشف التلقائي)")
    parser.add_argument("--device", default="auto", help="auto / cpu / cuda")
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("نصّب faster-whisper الأول: pip install faster-whisper")

    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")

    print(f"بنحمّل الموديل ({args.model})... أول مرة ممكن ياخد وقت")
    model = WhisperModel(args.model, device=args.device, compute_type="auto")
    segments, info = model.transcribe(args.input, language=args.language, vad_filter=True)

    os.makedirs(args.out_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.input))[0]
    txt_path = os.path.join(args.out_dir, base + ".txt")
    srt_path = os.path.join(args.out_dir, base + ".srt")

    lines, srt = [], []
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        lines.append(text)
        srt.append(f"{i}\n{fmt_ts(seg.start)} --> {fmt_ts(seg.end)}\n{text}\n")

    with open(txt_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(srt_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(srt))

    print(f"اللغة: {info.language} (ثقة {info.language_probability:.0%})")
    print(f"النص:   {txt_path}")
    print(f"الترجمة: {srt_path}")


if __name__ == "__main__":
    main()
