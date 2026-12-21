# جزارة الفاروق — AL FAROUK BUTCHER

هذه نسخة قابلة للمراجعة من ملفات الموقع المستعادة من نشر Vercel الحالي. واجهة التطبيق عربية RTL، والطلبات تفتح رسالة جاهزة على WhatsApp. لا يوجد دفع إلكتروني أو خادم طلبات.

## التشغيل محليًا

شغّل خادم ملفات ثابتة من هذا المجلد، مثل:

```powershell
py -m http.server 8000
```

ثم افتح `http://localhost:8000/`. افتح الصفحة عبر خادم محلي حتى يعمل الـservice worker؛ فتح `index.html` مباشرة لا يتيح اختبار PWA.

## الملفات

- `index.html`, `styles.css`, `app.js`: واجهة المنيو وسلوك السلة والطلب.
- `manifest.webmanifest`, `sw.js`: إعدادات التثبيت والعمل دون اتصال.
- `assets/logo.png`: نسخة 512×512 من اللوجو الأصلي لعرض الويب وPWA.
- `assets/original-brand.png`: ملف اللوجو الأصلي دون تعديل.
- `المنيو واقسامة.txt`: ملف بيانات المنيو الأصلي المرفق.

لم يُضف `package.json` لأن هذا الموقع ثابت ولا يحتاج إلى بناء أو اعتمادات npm.

## إضافة صور حقيقية للمنتجات

1. ضع الصورة داخل `assets/products/` باسم واضح، مثل `lahm-malbas.webp`. استخدم صورة المنتج الحقيقية؛ لا تستبدل placeholder بصورة غير مطابقة.
2. افتح `app.js` وابحث عن مدخل المنتج، ثم أضف مسار الصورة إلى نفس السطر، مثل:

```js
{id:"b1",name:"لحم ملبس",category:CATEGORIES[1],price:300,image:"/assets/products/lahm-malbas.webp"}
```

3. أضف الملف والسطر إلى المشروع ثم أنشئ Preview واختبر الصورة على الهاتف والكمبيوتر. المنتجات التي لا تحتوي على `image` ستظل تعرض placeholder.
4. عند تغيير ملفات الواجهة، حدّث رقم النسخة `v=20` إلى رقم جديد في مراجع `index.html` و`sw.js` و`app.js`، وغيّر اسم cache في `sw.js` من `farouk-menu-v20` إلى `farouk-menu-v15` حتى لا تبقى نسخة قديمة مخزنة لدى الزوار.

يفضل WebP مربع أو بنسبة قريبة من 1:1 لتقليل الحجم؛ إعداد CSS يعرضها داخل مساحة موحدة ويقص الزائد دون تغيير ملف الصورة الأصلي.


## ????? ??????? ????????

????? ?????? ???? ??? ?????? `Developed by BOKA FADL` ?????? ?? ????? `index.html`. ???? ????? ??????? ?? ????? `social-links` ????.


Current image update: 16 supplied product images are linked from app.js. The two menu entries named ??? ??? use separate photos. The source photos and ASCII-named image copies are in assets/products.

The current product list has 37 entries. Per the owner correction, the Sweets line from the original menu text is excluded from the customer menu; the source file remains preserved.
