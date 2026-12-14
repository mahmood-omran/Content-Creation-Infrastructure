#!/usr/bin/env bash
# تجهيز البيئة مرة واحدة. مجاني بالكامل، مفيش أي تحميل مدفوع.
set -e

echo "== 1/3: التأكد من وجود Python =="
python3 --version

echo "== 2/3: التأكد من وجود FFmpeg =="
if command -v ffmpeg >/dev/null 2>&1; then
  ffmpeg -version | head -1
else
  echo "FFmpeg مش موجود. نصّبه الأول:"
  echo "  ويندوز: نزّله من ffmpeg.org وحطه في PATH"
  echo "  لينكس:  sudo apt install ffmpeg"
  echo "  ماك:    brew install ffmpeg"
  exit 1
fi

echo "== 3/3: عمل بيئة بايثون وتنصيب الحزم =="
python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo
echo "تمام. كل مرة تفتح terminal جديد اعمل:"
echo "  source .venv/bin/activate"
