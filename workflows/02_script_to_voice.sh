#!/usr/bin/env bash
# سكريبت → صوت خام → صوت نضيف.
# الاستخدام: bash workflows/02_script_to_voice.sh projects/<اسم-المشروع>
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/_config.sh"

PROJECT="${1:-}"
[ -n "$PROJECT" ] || { echo "الاستخدام: bash workflows/02_script_to_voice.sh projects/<اسم-المشروع>"; exit 1; }
case "$PROJECT" in /*) ;; *) PROJECT="$ROOT/$PROJECT" ;; esac

need_python
need_ffmpeg
[ -f "$PROJECT/script.md" ] || { echo "مفيش script.md في $PROJECT"; exit 1; }

VOICE="${PIPER_VOICE:-$(cfg tts_voice_model)}"
[ -f "$VOICE" ] || { echo "ملف موديل الصوت مش موجود: $VOICE — عدّل tts_voice_model في pipeline_config.json"; exit 1; }

echo "== 1/2: تحويل النص لصوت"
python3 "$ROOT/Audio/tts.py" "$PROJECT/script.md" --voice "$VOICE" --out "$PROJECT/voice.wav"

echo "== 2/2: تنظيف الصوت"
python3 "$ROOT/Audio/clean_audio.py" "$PROJECT/voice.wav" --out "$PROJECT/voice_clean.wav" --loudnorm --trim-silence

echo
echo "تمام. بعدين:"
echo "  bash workflows/03_voice_to_subtitles.sh $(basename "$PROJECT")"
