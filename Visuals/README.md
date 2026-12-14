# Visuals — الصور

المرحلة التالتة: صور الخلفية والمشاهد اللي الفيديو هيتجمّع منها.

| الملف | بيعمل إيه |
|---|---|
| `images.py generate` | يولّد صور من وصف نصي (diffusers + موديل مفتوح) |
| `images.py removebg` | يشيل خلفية صورة (rembg) |
| `images.py resize` | يقص ويصغّر ويعمل نسخة موحّدة المقاس لكل الصور (Pillow) |

## توليد صور

```bash
python Visuals/images.py generate --prompt "بندول معدني على خلفية داكنة، إضاءة سينمائية" \
    --model black-forest-labs/FLUX.1-schnell --out projects/x/images/01.png --steps 4
```

الموديلات المفتوحة اللي تنفع (كلها مجانية، بتتنزل أول مرة بس):

| الموديل | الترخيص | ملاحظة |
|---|---|---|
| `black-forest-labs/FLUX.1-schnell` | Apache-2.0 | سريع (4 خطوات) وجودته عالية |
| `stabilityai/stable-diffusion-xl-base-1.0` | OpenRAIL++ | مشهور وله إضافات كتير |

> لو عايز تحكم أدق (ControlNet، إصلاح أجزاء، تكبير) استخدم **ComfyUI** أو **InvokeAI** بواجهة رسومية — موجودين في الجدول الرئيسي.

## إزالة الخلفية

```bash
python Visuals/images.py removebg --in projects/x/images/01.png --out projects/x/images/01_cut.png
```

## توحيد المقاسات

```bash
python Visuals/images.py resize --dir projects/x/images --size 1920x1080 --out-dir projects/x/images/final
```

مهم قبل المونتاج: كل الصور بنفس المقاس = فيديو نضيف من غير تشويه.
