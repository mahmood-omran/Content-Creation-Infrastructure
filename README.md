# Content-Creation-Infrastructure

مستودع فيه كل الأدوات المجانية اللي بنستخدمها لصناعة المحتوى: من الفكرة لحد الفيديو النهائي.
كل حاجة هنا **مجانية ومفتوحة المصدر**، وكلها بتشتغل على جهازك، ومفيش أي اشتراك ولا مفتاح API مدفوع.

---

## إيه ده بالظبط؟

تخيله زي "مطبخ" جاهز. بدل ما كل مرة تبدأ من الصفر وتدور على برنامج صوت وبرنامج مونتاج وبرنامج ترجمة،
كل الأدوات موجودة في مكان واحد، ومقسمة على أربع مراحل:

| المجلد | المرحلة | بيغطي إيه |
|---|---|---|
| `Scripts/` | التفكير والكتابة | توليد الأفكار، البحث، كتابة السكريبت |
| `Audio/` | الصوت | تحويل النص لكلام، تنظيف الصوت، تفريغ الصوت لنص |
| `Visuals/` | الصور | توليد صور، إزالة الخلفية، معالجة الصور |
| `Video_Automation/` | الفيديو | المونتاج البرمجي، الترجمة (Subtitle)، تجميع الفيديو |
| `workflows/` | الربط | قوالب جاهزة بتشغّل المراحل دي ورا بعض بأمر واحد |

---

## الأدوات: إيه هي وبتعمل إيه

كل أداة هنا موجودة على GitHub، مفتوحة المصدر، وبيتحدّث فيها بشكل مستمر.
الترخيص مكتوب جنب كل واحدة (MIT / Apache-2.0 / GPL معناها: مجاني للاستخدام والتعديل، بشرط تحترم شروط الترخيص).

### 1) توليد الأفكار والبحث وكتابة السكريبت

| الأداة | الترخيص | بتعمل إيه في شغلنا |
|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | MIT | بيشغّل موديلات لغوية (LLM) على جهازك من غير إنترنت ومن غير فلوس. ده "المخ" اللي بيكتب الأفكار والسكريبتات |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | MIT | بياخد موضوع ويعمل عليه بحث منظم ويطلع مقال/سكريبت طويل مبني على مصادر |
| [ItzCrazyKns/Vane](https://github.com/ItzCrazyKns/Vane) | MIT | محرك بحث بالذكاء الاصطناعي تشغّله بنفسك، بيرد على أسئلة البحث بمصادر (كان اسمه Perplexica) |
| [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines) | Apache-2.0 | بيجبر الموديل يطلع المخرجات بشكل ثابت (JSON مثلًا)، فمش بيهيس في صيغة السكريبت |
| [guidance-ai/guidance](https://github.com/guidance-ai/guidance) | MIT | لغة تحكم في الموديل خطوة بخطوة، مفيدة لما السكريبت له قالب ثابت |

### 2) الصوت: كلام من النص، تنظيف، تفريغ

| الأداة | الترخيص | بتعمل إيه في شغلنا |
|---|---|---|
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | يحوّل النص لصوت بشري بسرعة وعلى جهازك (النسخة الحالية من piper) |
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | Apache-2.0 | موديل صوت صغير (82 مليون باراميتر) خفيف وسريع، جودته عالية للإنجليزي |
| [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | MIT | صوت معبّر وإمكانية تقليد نبرة صوت من عيّنة، ونسخته Multilingual بتغطي لغات كتير |
| [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS) | MPL-2.0 | صندوق أدوات TTS كامل (XTTS) فيه دعم لغات متعددة وتقليد صوت |
| [timsainb/noisereduce](https://github.com/timsainb/noisereduce) | MIT | بيشيل الهوا والوش من التسجيل بالبايثون |
| [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | MIT / Apache-2.0 | إزالة ضوضاء قوية بالذكاء الاصطناعي (أحسن من الفلاتر التقليدية في الصوت الوحش) |
| [openai/whisper](https://github.com/openai/whisper) | MIT | تفريغ الصوت لنص بدقة عالية، وبيحدد اللغة لوحده |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | نفس Whisper بس أسرع وأخف على الذاكرة (ده اللي بنستخدمه في القوالب) |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | Whisper بلغة C، بيشتغل على أي جهاز تقريبًا حتى من غير كارت شاشة |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ | المقص والسكين بتاع الصوت والفيديو: تقطيع، دمج، تحسين مستوى الصوت، ضغط |

### 3) الصور

| الأداة | الترخيص | بتعمل إيه في شغلنا |
|---|---|---|
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | المكتبة الرسمية لتشغيل موديلات توليد الصور بالبايثون |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | واجهة رسومية لتوليد الصور بخطوات متسلسلة (nodes) |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | Apache-2.0 | بديل جاهز بواجهة أسهل لتوليد الصور |
| [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT | يشيل خلفية الصورة بأمر واحد |
| [nadermx/backgroundremover](https://github.com/nadermx/backgroundremover) | MIT | نفس الفكرة، وبيشتغل على الفيديو كمان |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | MIT-CMU | قص، تصغير، كتابة نص على الصورة، تحويل الصيغ |
| [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License | معالجة صور بالجملة من الـ terminal |

### 4) الفيديو والترجمة

| الأداة | الترخيص | بتعمل إيه في شغلنا |
|---|---|---|
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | MIT | مونتاج بالبايثون: تركيب صور وصوت ونص في فيديو |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | تفريغ بتوقيت دقيق لكل كلمة (مهم للترجمة) وفصل المتحدثين |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | تنزيل فيديوهات/صوت للرجوع أو لملفاتك. استخدمه في حدود حقوق الاستخدام |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ | حرق الترجمة على الفيديو، القص، الدمج، تحويل المقاسات |

---

## إزاي الأدوات دي بتشتغل مع بعض؟

خط الإنتاج اللي القوالب ماشية عليه:

```
فكرة
  ↓  (Scripts/)        ollama + storm + Vane
سكريبت مكتوب
  ↓  (Audio/)          piper / kokoro / chatterbox
ملف صوت (WAV)
  ↓  (Audio/)          ffmpeg + noisereduce  →  صوت نضيف
  ↓  (Audio/)          faster-whisper  →  نص بتوقيت لكل كلمة
ملف ترجمة (SRT)
  ↓  (Visuals/)        diffusers / rembg / Pillow  →  صور الخلفية
  ↓  (Video_Automation/)  ffmpeg / moviepy  →  الفيديو النهائي
فيديو MP4 جاهز للنشر
```

كل مرحلة بتحفظ ناتجها في مجلد المشروع، فالمرحلة اللي بعدها بتاخده من غير ما تعيد الشغل.

---

## تشغيل سريع

1. نصّب الأدوات الأساسية مرة واحدة:
   ```bash
   bash setup.sh
   ```
2. جرّب أول قالب (فكرة → سكريبت):
   ```bash
   bash workflows/01_idea_to_script.sh "ليه البندول بيتحرك بانتظام؟"
   ```
3. الباقي بالترتيب:
   ```bash
   bash workflows/02_script_to_voice.sh projects/pendulum
   bash workflows/03_voice_to_subtitles.sh projects/pendulum
   bash workflows/04_full_pipeline.sh projects/pendulum
   ```

كل مشروع بيبقى في مجلد لوحده جوه `projects/`، وفيه: السكريبت، الصوت، الصور، الترجمة، الفيديو.
(المجلد ده مش بيتحفظ في GitHub لأنه بيتقل بحجم الملفات الكبيرة، وهو مذكور في `.gitignore`.)

---

## المطلوب على جهازك

- **Python 3.10+**
- **FFmpeg** (على ويندوز: نزّله من ffmpeg.org وحطه في PATH. على لينكس: `sudo apt install ffmpeg`. على ماك: `brew install ffmpeg`)
- مساحة فاضية: حوالي **10 جيجا** لو نزّلت موديلات الصوت/الصور (الموديلات مش محفوظة في المستودع، بتتنزل عند أول استخدام)
- كارت شاشة (GPU) مش شرط، بس بيخلي توليد الصور أسرع بكتير

---

## قواعد ثابتة في المستودع ده

1. **مجاني فقط.** مفيش أداة مدفوعة ولا اشتراك ولا خدمة بتطلب كارت. لو احتجت حاجة مدفوعة في المستقبل، مش هنستخدمها.
2. **مفيش مفاتيح ولا بيانات شخصية.** أي إعدادات حساسة بتتحط في ملف `.env` محلي، والملف ده مستثنى من الرفع (موجود في `.gitignore`).
3. **مفيش طلبات كتير على أي موقع.** كل الأدوات بتشتغل محليًا، فمفيش خطر rate limit أو حظر حساب.
4. **احترام الحقوق.** `yt-dlp` لأغراض مشروعة: محتوى بتاعك، أو مواد مسموح بإعادة استخدامها. مش لتنزيل محتوى غيرك ونشره.

---

## الترخيص

الكود اللي في المستودع ده تحت ترخيص MIT (شوف ملف `LICENSE`).
كل أداة خارجية بترخيصها اللي مكتوب في الجدول فوق.
