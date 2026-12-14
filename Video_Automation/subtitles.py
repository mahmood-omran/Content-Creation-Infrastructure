#!/usr/bin/env python3
"""
subtitles.py — ترجمة SRT بتوقيت دقيق (لكل كلمة) + إمكانية حرقها على الفيديو.

بيستخدم faster-whisper (MIT) — مجاني ومحلي. الحرق بيستخدم FFmpeg.

الاستخدام:
    python Video_Automation/subtitles.py voice.wav --out subs.srt --language ar
    python Video_Automation/subtitles.py voice.wav --out subs.srt --burn video.mp4 --burn-out final.mp4
"""

import argparse
import os
import shutil
import subprocess
import sys


def fmt_ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def group_words(words, max_words: int, max_chars: int, max_gap: float):
    """نلم الكلمات في جمل قصيرة مناسبة للقراءة على الشاشة."""
    cue, cues = [], []
    for word in words:
        text = word.word.strip()
        if not text:
            continue
        gap = word.start - cue[-1].end if cue else 0.0
        long_enough = len(" ".join(w.word.strip() for w in cue)) >= max_chars
        if cue and (len(cue) >= max_words or long_enough or gap > max_gap):
            cues.append(cue)
            cue = []
        cue.append(word)
    if cue:
        cues.append(cue)
    return cues


def main() -> None:
    parser = argparse.ArgumentParser(description="توليد SRT بتوقيت دقيق")
    parser.add_argument("input", help="ملف الصوت أو الفيديو")
    parser.add_argument("--out", required=True, help="ملف SRT الناتج")
    parser.add_argument("--model", default="small")
    parser.add_argument("--language", default=None)
    parser.add_argument("--max-words", type=int, default=6)
    parser.add_argument("--max-chars", type=int, default=42)
    parser.add_argument("--max-gap", type=float, default=0.6, help="وقفة أطول من كده = جملة جديدة")
    parser.add_argument("--burn", help="فيديو نحرق الترجمة عليه")
    parser.add_argument("--burn-out", help="ملف الفيديو بعد حرق الترجمة")
    parser.add_argument("--font-size", type=int, default=18)
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("نصّب: pip install faster-whisper")

    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")

    print(f"بنفرّغ الصوت ({args.model})...")
    model = WhisperModel(args.model, device="auto", compute_type="auto")
    segments, info = model.transcribe(args.input, language=args.language,
                                      word_timestamps=True, vad_filter=True)

    words = []
    for seg in segments:
        if seg.words:
            words.extend(seg.words)

    cues = group_words(words, args.max_words, args.max_chars, args.max_gap)
    lines = []
    for i, cue in enumerate(cues, start=1):
        text = " ".join(w.word.strip() for w in cue)
        lines.append(f"{i}\n{fmt_ts(cue[0].start)} --> {fmt_ts(cue[-1].end)}\n{text}\n")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"الترجمة: {args.out} ({len(cues)} سطر، اللغة {info.language})")

    if args.burn:
        if not shutil.which("ffmpeg"):
            sys.exit("FFmpeg مش موجود، مش قادر أحرق الترجمة.")
        out = args.burn_out or os.path.splitext(args.burn)[0] + "_subbed.mp4"
        # بنهرّب المسار عشان FFmpeg يفهمه على كل الأنظمة
        srt_path = args.out.replace("\\", "/").replace(":", "\\:")
        style = f"FontSize={args.font_size},Outline=1,Shadow=0,MarginV=30"
        cmd = ["ffmpeg", "-y", "-i", args.burn,
               "-vf", f"subtitles='{srt_path}':force_style='{style}'",
               "-c:a", "copy", out]
        print("بنحرق الترجمة...")
        subprocess.run(cmd, check=True)
        print(f"الفيديو: {out}")


if __name__ == "__main__":
    main()
