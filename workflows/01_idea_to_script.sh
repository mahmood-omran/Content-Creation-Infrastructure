#!/usr/bin/env bash
# فكرة → مخطط بحث + سكريبت. مجاني بالكامل، بموديل محلي (Ollama).
# الاستخدام: bash workflows/01_idea_to_script.sh "فكرة الفيديو" [اسم-المشروع]
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/_config.sh"

IDEA="${1:-}"
NAME="${2:-$(date +%Y%m%d-%H%M%S)}"
[ -n "$IDEA" ] || { echo 'الاستخدام: bash workflows/01_idea_to_script.sh "فكرة الفيديو" [اسم-المشروع]'; exit 1; }

need_python
MODEL="${OLLAMA_MODEL:-$(cfg ollama_model)}"
[ -n "$MODEL" ] || { echo "حدد الموديل: export OLLAMA_MODEL=qwen2.5:7b"; exit 1; }

PROJECT="$ROOT/projects/$NAME"
mkdir -p "$PROJECT"

echo "== المشروع: $PROJECT"
echo "== 1/2: مخطط البحث"
python3 "$ROOT/Scripts/research_topic.py" "$IDEA" --model "$MODEL" --out "$PROJECT/brief.md"

echo "== 2/2: السكريبت"
python3 "$ROOT/Scripts/script_writer.py" "$IDEA" --model "$MODEL" --out "$PROJECT/script.md"

echo
echo "تمام. راجع السكريبت، وبعدين:"
echo "  bash workflows/02_script_to_voice.sh projects/$NAME"
