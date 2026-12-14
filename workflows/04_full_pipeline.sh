#!/usr/bin/env bash
# كل المراحل: صور → توحيد مقاسات → فيديو نهائي.
# (لو لسه معملتش السكريبت والصوت، شغّل 01 و02 و03 الأول)
# الاستخدام: bash workflows/04_full_pipeline.sh projects/<اسم-المشروع>
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/_config.sh"

PROJECT="${1:-}"
[ -n "$PROJECT" ] || { echo "الاستخدام: bash workflows/04_full_pipeline.sh projects/<اسم-المشروع>"; exit 1; }
case "$PROJECT" in /*) ;; *) PROJECT="$ROOT/$PROJECT" ;; esac

need_python
need_ffmpeg

AUDIO="$PROJECT/voice_clean.wav"
[ -f "$AUDIO" ] || AUDIO="$PROJECT/voice.wav"
[ -f "$AUDIO" ] || { echo "مفيش صوت في $PROJECT — شغّل 02 الأول."; exit 1; }

SIZE="$(cfg video_size 1920x1080)"
FPS="$(cfg fps 30)"
CRF="$(cfg video_crf 20)"
MODEL_IMG="$(cfg image_model black-forest-labs/FLUX.1-schnell)"

mkdir -p "$PROJECT/images/raw" "$PROJECT/images/final"

echo "== 1/3: صور من السكريبت"
if [ -f "$PROJECT/script.md" ]; then
  python3 - "$PROJECT/script.md" "$PROJECT/images/raw" "$MODEL_IMG" <<'PY'
import os, re, subprocess, sys
script_path, out_dir, model = sys.argv[1], sys.argv[2], sys.argv[3]
root = os.path.dirname(os.path.dirname(os.path.abspath(script_path)))
text = open(script_path, encoding="utf-8").read()
# بناخد وصف كل مشهد: أول سطر وصفي بعد كل عنوان مشهد
prompts = re.findall(r"(?:المشهد|scene)[^\n]*\n(?:.*\n){0,3}?(?:صورة|لقطة|image|lens)[:：]\s*(.+)", text, re.IGNORECASE)
if not prompts:
    prompts = ["Cinematic dark background, minimal, high detail"]
for i, prompt in enumerate(prompts[:8], start=1):
    out = os.path.join(out_dir, f"{i:02d}.png")
    if os.path.exists(out):
        continue
    print(f"  صورة {i}: {prompt.strip()[:70]}")
    subprocess.run([sys.executable, os.path.join(root, "Visuals", "images.py"), "generate",
                    "--prompt", prompt.strip(), "--model", model, "--out", out], check=True)
PY
else
  echo "  مفيش script.md، هنستخدم الصور الموجودة في images/raw"
fi

echo "== 2/3: توحيد المقاسات"
python3 "$ROOT/Visuals/images.py" resize --dir "$PROJECT/images/raw" --size "$SIZE" --out-dir "$PROJECT/images/final"

echo "== 3/3: تجميع الفيديو"
SUBS=""
[ -f "$PROJECT/subtitles.srt" ] && SUBS="--subtitles $PROJECT/subtitles.srt"
python3 "$ROOT/Video_Automation/build_video.py" \
  --images "$PROJECT/images/final" --audio "$AUDIO" \
  --out "$PROJECT/final.mp4" --size "$SIZE" --fps "$FPS" --crf "$CRF" $SUBS

echo
echo "الفيديو جاهز: $PROJECT/final.mp4"
