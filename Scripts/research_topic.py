#!/usr/bin/env python3
"""
research_topic.py — مخطط بحث لموضوع، بموديل محلي مجاني (Ollama).

السكريبت ده مش بيدخل على الإنترنت بنفسه (عشان منضربش أي rate limit ولا نحتاج مفاتيح).
بتاعته إنه يحوّل الموضوع + ملاحظاتك لمخطط بحث منظم: أسئلة، نقاط، ومصادر مقترحة.
لو عندك ملاحظات من بحثك، مرّرها بـ --notes.

الاستخدام:
    python Scripts/research_topic.py "البندول العكسي" --notes notes.txt --model qwen2.5:7b --out brief.md
"""

import argparse
import os
import sys

from script_writer import ask_ollama  # نفس الاتصال المحلي بـ Ollama

PROMPT = """أنت باحث بيساعد في تحضير محتوى.
الموضوع: {topic}

ملاحظات المستخدم (لو موجودة):
{notes}

اكتب مخطط بحث مختصر ومنظم كده:
1. أهم 5 أسئلة لازم الفيديو يجاوب عليها.
2. 7 نقاط رئيسية مرتبة من الأهم للأقل.
3. مفاهيم علمية لازم تتشرح ببساطة (لو الموضوع علمي).
4. 5 أنواع مصادر موثوقة ينفع نرجع لها (مش روابط محددة، أنواع: جامعة، ورقة علمية، جهة رسمية...).
5. 3 زوايا مختلفة للفيديو عشان نقدر نختار أحسنها.

اكتب بالعربي، بشكل مختصر ومباشر.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="مخطط بحث لموضوع")
    parser.add_argument("topic")
    parser.add_argument("--notes", help="ملف نصي فيه ملاحظاتك أو بحثك")
    parser.add_argument("--model", default=os.environ.get("OLLAMA_MODEL", ""))
    parser.add_argument("--out", help="مسار حفظ المخطط")
    args = parser.parse_args()

    if not args.model:
        sys.exit("حدد الموديل: --model qwen2.5:7b (بعد ollama pull qwen2.5:7b)")

    notes = "مفيش ملاحظات."
    if args.notes:
        with open(args.notes, encoding="utf-8") as fh:
            notes = fh.read().strip() or notes

    brief = ask_ollama(args.model, PROMPT.format(topic=args.topic, notes=notes), 0.4)
    text = f"# مخطط بحث: {args.topic}\n\n{brief}\n"

    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"اتحفظ في: {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
