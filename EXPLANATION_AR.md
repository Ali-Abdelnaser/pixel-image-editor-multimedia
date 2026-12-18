# شرح مشروع Pixel Image Editor

## فكرة المشروع

المشروع Web Application لمعالجة الصور باستخدام:

- Streamlit لبناء واجهة الويب.
- OpenCV لتنفيذ عمليات معالجة الصور.
- NumPy لتمثيل الصورة في صورة Matrix.
- Pillow لقراءة الصور وتحويل النتيجة إلى PNG.

## ترتيب شرح المشروع

ابدأ بشرح الملفات بهذا الترتيب:

1. `app.py`
2. `processing.py`
3. `utils.py`
4. `ui.py`

ملف `ui.py` يحتوي على تصميم CSS فقط، لذلك لا تحتاج إلى شرح كل سطر داخله.

## app.py

هذا هو الملف الرئيسي.

### prepare_state

يجهز القيم اللازمة لزر Reset وزر Undo.

### get_input_image

إذا رفع المستخدم صورة يقرأها، وإذا لم يرفع صورة يستخدم صورة القطة الافتراضية.

### process_image

يحدد العملية المطلوبة، ثم يستدعي الدالة المناسبة من `processing.py`.

### render_tool_controls

يعرض الكنترولز المتعلقة بالأداة المختارة فقط.

مثلاً:

- Filters يظهر قائمة الفلاتر.
- Adjustments يظهر Brightness وContrast وSaturation.
- Rotate & Flip يظهر زاوية الدوران واتجاه العكس.

### render_image_comparison

يعرض الصورة الأصلية والصورة المعدلة بجانب بعضهما.

### main

يرتب الصفحة بالكامل:

- العنوان.
- قائمة الأدوات.
- رفع الصورة.
- عرض الصور.
- الكنترولز.
- Reset وUndo.
- Download.

## processing.py

كل عملية موجودة في Function مستقلة:

- `apply_filter`: تطبيق الفلاتر.
- `adjust_brightness_contrast`: السطوع والتباين.
- `adjust_saturation`: تشبع الألوان.
- `crop_image`: قص منتصف الصورة.
- `resize_by_percent`: تغيير الحجم.
- `rotate_image`: تدوير الصورة.
- `flip_image`: عكس الصورة.
- `blur_image`: تنعيم الصورة.
- `sharpen_image`: زيادة التفاصيل.
- `detect_edges`: اكتشاف الحواف.
- `apply_threshold`: تحويل الصورة لأبيض وأسود.

## utils.py

يحتوي على الدوال المساعدة:

- قراءة الصورة المرفوعة.
- قراءة الصورة الافتراضية.
- استخراج أبعاد الصورة.
- تحويل النتيجة إلى PNG للتحميل.

## جملة مناسبة للمناقشة

> المشروع عبارة عن Image Editor Web Application باستخدام Streamlit. الصورة تتحول إلى NumPy Array، وبعد ذلك OpenCV ينفذ العملية التي يختارها المستخدم، ثم Streamlit يعرض الصورة الأصلية والنتيجة ويوفر إمكانية تحميلها.

## مسار الصورة داخل المشروع

```text
Image File
    ↓
Pillow
    ↓
NumPy Array
    ↓
OpenCV Function
    ↓
Streamlit Preview
    ↓
PNG Download
```
