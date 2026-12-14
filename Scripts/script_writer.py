#!/usr/bin/env python3
"""
script_writer.py — من فكرة إلى سكريبت فيديو، بموديل محلي مجاني (Ollama).

كل حاجة محليّة: مفيش API key، مفيش فلوس، مفيش إنترنت بعد ما تنزّل الموديل.

الاستخدام:
    ollama pull qwen2.5:7b
    python Scripts/script_writer.py "فكرة الفيديو" --model qwen2.5:7b --out projects/x/script.md
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")

PROMPT = """أنت كاتب سكريبتات محترف لفيديوهات قصيرة على يوتيوب وتيك توك.
اكتب سكريبت عن الموضوع ده: {idea}

المطلوب منك بالترتيب:
1. عنوان جذاب (سطر واحد).
2. وصف من سطرين للنشر.
3. سكريبت كامل مقسّم لمشاهد، كل مشهد فيه:
   - اسم المشهد ومدته بالثواني
   - الكلام اللي هيتقال (بالمصري البسيط)
   - وصف مختصر للصورة أو اللقطة المناسبة
4. خاتمة فيها دعوة للمتابعة.

قواعد: الكلام طبيعي ومباشر، مفيش حشو، ومدة الفيديو الإجمالية {duration} ثانية.
اكتب بالعربي. متكتبش أي شرح خارج السكريبت.
"""


def ask_ollama(model: str, prompt: str, temperature: float = 0.7) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }
    req = urllib.request.Request(
        OLLAMA_URL + "/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=900) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        sys.exit(
            f"مش قادر أوصل لـ Ollama على {OLLAMA_URL}.\n"
            f"السبب: {exc}\n"
            f"اتأكد إن Ollama شغّال، وإنك نزّلت الموديل: ollama pull {model}"
        )
    if "response" not in data:
        sys.exit(f"رد غير متوقع من Ollama: {data}")
    return data["response"].strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="توليد سكريبت فيديو بموديل محلي مجاني")
    parser.add_argument("idea", help="فكرة الفيديو أو موضوعه")
    parser.add_argument(
        "--model",
        default=os.environ.get("OLLAMA_MODEL", ""),
        help="اسم الموديل في Ollama (مثال: qwen2.5:7b). أو حدده في OLLAMA_MODEL",
    )
    parser.add_argument("--duration", type=int, default=60, help="مدة الفيديو بالثواني (افتراضي 60)")
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--out", help="مسار حفظ السكريبت (Markdown)")
    args = parser.parse_args()

    if not args.model:
        sys.exit(
            "لازم تحدد الموديل: --model qwen2.5:7b\n"
            "لو مش نزّلته: ollama pull qwen2.5:7b"
        )

    prompt = PROMPT.format(idea=args.idea, duration=args.duration)
    script = ask_ollama(args.model, prompt, args.temperature)

    header = f"# {args.idea}\n\n> اتولّد بموديل محلي: `{args.model}` — مجاني ومفتوح المصدر.\n\n"
    text = header + script + "\n"

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"اتحفظ في: {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
