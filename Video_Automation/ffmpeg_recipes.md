# أوامر FFmpeg جاهزة

كل الأوامر دي مجانية (FFmpeg ترخيصه LGPL/GPL). انسخ والصق، وغيّر أسماء الملفات بس.

## معلومات عن ملف
```bash
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 file.mp4
```

## قص جزء من فيديو (بدون إعادة ترميز = أسرع)
```bash
ffmpeg -ss 00:00:12 -to 00:00:38 -i in.mp4 -c copy out.mp4
```

## دمج فيديوهين ورا بعض
```bash
printf "file '%s'\n" part1.mp4 part2.mp4 > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy merged.mp4
```

## حرق ترجمة SRT على الفيديو
```bash
ffmpeg -i in.mp4 -vf "subtitles=subs.srt:force_style='FontSize=18,Outline=1,MarginV=30'" -c:a copy out.mp4
```

## تحويل الفيديو لرأسي (9:16) لريلز/تيك توك
```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy vertical.mp4
```

## صوت أنقى
```bash
ffmpeg -i voice.wav -af "highpass=f=80,lowpass=f=12000,afftdn=nf=-25,dynaudnorm=f=200" clean.wav
```

## توحيد مستوى الصوت للنشر (-14 LUFS)
```bash
ffmpeg -i in.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" out.wav
```

## خفض موسيقى الخلفية تحت الكلام
```bash
ffmpeg -i voice.wav -i music.mp3 -filter_complex \
  "[1:a]volume=0.12,aloop=loop=-1:size=2e9[m];[0:a][m]amix=inputs=2:duration=first[a]" \
  -map "[a]" mixed.wav
```

## صورة مصغّرة (Thumbnail) من الفيديو
```bash
ffmpeg -ss 00:00:03 -i in.mp4 -frames:v 1 -q:v 2 thumb.jpg
```

## تحويل لفيديو GIF
```bash
ffmpeg -i in.mp4 -vf "fps=12,scale=640:-1:flags=lanczos" -loop 0 out.gif
```

## ملاحظة عن ويندوز
في ويندوز، مسار ملف الترجمة لازم يتهرب: `subtitles='C\\:/path/subs.srt'`. السكريبتات في المستودع بتعمل ده لوحدها.
