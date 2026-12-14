#!/usr/bin/env bash
# صوت → نص + ترجمة SRT.
# الاستخدام: bash workflows/03_voice_to_subtitles.sh projects/<اسم-المشروع>
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/_config.sh"

PROJECT="${1:-}"
[ -n "$PROJECT" ] || { echo "الاستخدام: bash workflows/03_voice_to_subtitles.sh projects/<اسم-المشروع>"; exit 1; }
case "$PROJECT" in /*) ;; *) PROJECT="$ROOT/$PROJECT" ;; esac

need_python
AUDIO="$PROJECT/voice_clean.wav"
[ -f "$AUDIO" ] || AUDIO="$PROJECT/voice.wav"
[ -f "$AUDIO" ] || { echo "مفيش ملف صوت في $PROJECT"; exit 1; }

LANG_CODE="$(cfg language ar)"
WHISPER_MODEL="$(cfg whisper_model small)"

echo "== تفريغ الصوت + ترجمة"
python3 "$ROOT/Audio/transcribe.py" "$AUDIO" --out-dir "$PROJECT" --model "$WHISPER_MODEL" --language "$LANG_CODE"
python3 "$ROOT/Video_Automation/subtitles.py" "$AUDIO" --out "$PROJECT/subtitles.srt" --model "$WHISPER_MODEL" --language "$LANG_CODE"

echo
echo "تمام. بعدين:"
echo "  bash workflows/04_full_pipeline.sh $(basename "$PROJECT")"
