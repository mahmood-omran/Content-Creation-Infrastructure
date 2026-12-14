# workflows — قوالب التشغيل الجاهزة

القوالب دي بتشغّل المراحل ورا بعض بأمر واحد، عشان أي مشروع جديد يبدأ من نص الطريق مش من الصفر.

| القالب | بيعمل إيه |
|---|---|
| `01_idea_to_script.sh` | فكرة → سكريبت + مخطط بحث |
| `02_script_to_voice.sh` | سكريبت → صوت + صوت نضيف |
| `03_voice_to_subtitles.sh` | صوت → نص + SRT |
| `04_full_pipeline.sh` | كل اللي فوق + صور + فيديو نهائي |

## طريقة الاستخدام

```bash
bash workflows/01_idea_to_script.sh "فكرة الفيديو"
bash workflows/02_script_to_voice.sh projects/<اسم-المشروع>
bash workflows/03_voice_to_subtitles.sh projects/<اسم-المشروع>
bash workflows/04_full_pipeline.sh projects/<اسم-المشروع>
```

## الإعدادات

كل المسارات والإعدادات في ملف `workflows/pipeline_config.example.json`.
انسخه لملف باسم `pipeline_config.json` وعدّل فيه، والقوالب هتقرأه تلقائيًا.
(الملف الشخصي مش محتاج يترفع على GitHub، ومفيش فيه أي مفاتيح — بس مسارات وإعدادات.)

## شكل مجلد المشروع

```
projects/pendulum/
├── script.md          # السكريبت
├── brief.md           # مخطط البحث
├── voice.wav          # الصوت الخام
├── voice_clean.wav    # بعد التنظيف
├── subtitles.srt      # الترجمة
├── images/final/      # الصور بمقاس موحّد
└── final.mp4          # الفيديو
```
