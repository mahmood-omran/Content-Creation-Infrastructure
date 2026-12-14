#!/usr/bin/env bash
# قراءة الإعدادات المشتركة لكل القوالب. مش فيه أي مفاتيح، بس مسارات وإعدادات.

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG="$ROOT/workflows/pipeline_config.json"
[ -f "$CONFIG" ] || CONFIG="$ROOT/workflows/pipeline_config.example.json"

# cfg <اسم-المفتاح> [قيمة افتراضية]
cfg() {
  python3 - "$CONFIG" "$1" "${2:-}" <<'PY'
import json, sys
path, key, default = sys.argv[1], sys.argv[2], sys.argv[3]
try:
    with open(path, encoding="utf-8") as fh:
        value = json.load(fh).get(key, default)
except Exception:
    value = default
print("" if value is None else value)
PY
}

need_python() {
  command -v python3 >/dev/null 2>&1 || { echo "محتاج Python 3 على الجهاز."; exit 1; }
}

need_ffmpeg() {
  command -v ffmpeg >/dev/null 2>&1 || { echo "محتاج FFmpeg. شوف README الرئيسي."; exit 1; }
}
