# Video_Automation — الفيديو

المرحلة الرابعة والأخيرة: تجميع الصور والصوت والترجمة في فيديو واحد.

| الملف | بيعمل إيه |
|---|---|
| `subtitles.py` | ترجمة بتوقيت دقيق لكل كلمة (whisperX / faster-whisper) + حرقها على الفيديو |
| `build_video.py` | يجمّع الصور + التعليق الصوتي + الترجمة في MP4 (FFmpeg) |
| `moviepy_example.py` | نفس الفكرة بس بـ MoviePy، لو عايز تعديل برمجي أعمق |
| `ffmpeg_recipes.md` | أوامر FFmpeg جاهزة للقص والدمج والتكبير وحرق الترجمة |

## الترتيب المعتاد

```bash
# 1) ترجمة بتوقيت دقيق
python Video_Automation/subtitles.py projects/x/voice_clean.wav --out projects/x/subtitles.srt --language ar

# 2) تجميع الفيديو
python Video_Automation/build_video.py \
    --images projects/x/images/final \
    --audio projects/x/voice_clean.wav \
    --subtitles projects/x/subtitles.srt \
    --out projects/x/final.mp4 \
    --size 1920x1080
```

بيطلع فيديو MP4 جاهز للنشر، والصوت متساوي مع الصور من أول لآخر صورة.

> **الترجمة العربية:** ملف SRT محتاج ترميز UTF-8، وده اللي السكريبتات بتعمله. لو حطيت الترجمة في برنامج مونتاج تاني، اتأكد إنه بيقرأ UTF-8.
