#!/usr/bin/env python3
"""
images.py — صور لمشاريع الفيديو: توليد، إزالة خلفية، توحيد مقاسات.
كل الأدوات المستخدمة مجانية ومفتوحة المصدر: diffusers (Apache-2.0)، rembg (MIT)، Pillow (MIT-CMU).

أمثلة:
    python Visuals/images.py generate --prompt "..." --model black-forest-labs/FLUX.1-schnell --out img.png
    python Visuals/images.py removebg --in img.png --out cut.png
    python Visuals/images.py resize --dir images/ --size 1920x1080 --out-dir images/final
"""

import argparse
import os
import sys


def cmd_generate(args) -> None:
    try:
        import torch
        from diffusers import AutoPipelineForText2Image
    except ImportError:
        sys.exit("نصّب الحزم الأول: pip install diffusers transformers accelerate torch")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"بنحمّل الموديل {args.model} على {device}... (أول مرة بس بينزل)")

    pipe = AutoPipelineForText2Image.from_pretrained(args.model, torch_dtype=dtype)
    pipe = pipe.to(device)

    kwargs = {"prompt": args.prompt, "num_inference_steps": args.steps}
    if args.seed is not None:
        kwargs["generator"] = torch.Generator(device=device).manual_seed(args.seed)
    if args.width and args.height:
        kwargs["width"], kwargs["height"] = args.width, args.height

    image = pipe(**kwargs).images[0]
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    image.save(args.out)
    print(f"الصورة اتحفظت: {args.out}")


def cmd_removebg(args) -> None:
    try:
        from rembg import remove
        from PIL import Image
    except ImportError:
        sys.exit("نصّب: pip install rembg pillow")

    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")

    with Image.open(args.input) as img:
        result = remove(img)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    result.save(args.out)
    print(f"الخلفية اتشالت: {args.out}")


def cmd_resize(args) -> None:
    try:
        from PIL import Image
    except ImportError:
        sys.exit("نصّب: pip install pillow")

    width, height = (int(x) for x in args.size.lower().split("x"))
    os.makedirs(args.out_dir, exist_ok=True)
    count = 0
    for name in sorted(os.listdir(args.dir)):
        if not name.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            continue
        src = os.path.join(args.dir, name)
        with Image.open(src) as img:
            img = img.convert("RGB")
            # نكبّر/نصغّر مع الحفاظ على النسبة، وبعدين نكمّل الفراغ بخلفية سادة
            ratio = max(width / img.width, height / img.height)
            resized = img.resize((max(1, int(img.width * ratio)), max(1, int(img.height * ratio))))
            left = (resized.width - width) // 2
            top = (resized.height - height) // 2
            final = resized.crop((left, top, left + width, top + height))
        final.save(os.path.join(args.out_dir, name))
        count += 1
    print(f"اتظبط {count} صورة على مقاس {width}x{height} في: {args.out_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description="أدوات الصور")
    sub = parser.add_subparsers(dest="command", required=True)

    gen = sub.add_parser("generate", help="توليد صورة من وصف")
    gen.add_argument("--prompt", required=True)
    gen.add_argument("--model", default="black-forest-labs/FLUX.1-schnell")
    gen.add_argument("--out", required=True)
    gen.add_argument("--steps", type=int, default=4)
    gen.add_argument("--width", type=int, default=None)
    gen.add_argument("--height", type=int, default=None)
    gen.add_argument("--seed", type=int, default=None)
    gen.set_defaults(func=cmd_generate)

    cut = sub.add_parser("removebg", help="إزالة الخلفية")
    cut.add_argument("--in", dest="input", required=True)
    cut.add_argument("--out", required=True)
    cut.set_defaults(func=cmd_removebg)

    rs = sub.add_parser("resize", help="توحيد مقاسات مجلد صور")
    rs.add_argument("--dir", required=True)
    rs.add_argument("--size", default="1920x1080")
    rs.add_argument("--out-dir", required=True)
    rs.set_defaults(func=cmd_resize)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
