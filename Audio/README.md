# Audio — الصوت

المرحلة التانية: من نص مكتوب لصوت نضيف، ومن صوت لنص بتوقيت.

| الملف | بيعمل إيه |
|---|---|
| `tts.py` | يحوّل نص لصوت WAV بمحرك Piper (محلي، مجاني) |
| `clean_audio.py` | ينضّف التسجيل: يشيل الضوضاء، يظبط مستوى الصوت، ويقص السكوت |
| `transcribe.py` | يفرّغ الصوت لنص، ويطلع ملف ترجمة SRT |

## 1) تحويل النص لكلام (TTS)

Piper محتاج ملف موديل صوت (`.onnx`) وملف إعداداته (`.onnx.json`). بتنزّلهم مرة واحدة من صفحة الأصوات:

```bash
# مثال: صوت عربي
python Audio/tts.py projects/x/script.md --voice /path/to/ar_JO-kareem-medium.onnx --out projects/x/voice.wav
```

الأصوات البديلة لو عايز جودة أعلى أو نبرة مختلفة (كلها مجانية): **Kokoro** (خفيف وسريع)، **Chatterbox** (معبّر + تقليد صوت)، **Coqui XTTS** (لغات متعددة).

## 2) تنظيف الصوت

```bash
python Audio/clean_audio.py projects/x/voice.wav --out projects/x/voice_clean.wav
```

بيعمل: قطع الترددات الواطية والوش، إزالة ضوضاء، وتوحيد مستوى الصوت لمعيار النشر.

## 3) تفريغ الصوت لنص + ترجمة

```bash
python Audio/transcribe.py projects/x/voice_clean.wav --out-dir projects/x --language ar
```

بيعمل ملفين: `*.txt` (النص) و `*.srt` (الترجمة بتوقيت).
