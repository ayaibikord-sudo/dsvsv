# Paraveda — Command Center CRM

## شنو هاد المشروع؟ / Qu'est-ce que c'est ?

هاد المشروع كيحوّل الواجهة ديال الـ CRM الأصلي (`CRM.html`) لـ **Command Center** عصري واحترافي وداكن (Mission Control style)، **بلا ما يمس ولا يحذف أي وظيفة أو بيانات**:

- ✅ جميع البيانات سليمة (الطلبيات، الزبناء، المنتجات، المدن، البنات، العمولات، الملاحظات، التاريخ، إلخ)
- ✅ جميع الصفحات خدامة بحال بحال (COMONDES، Dashboard performance، LES RENV، PRODUITS، LES OBJECTIFS، suivi confirmation، pièce، RECLAMATION، statistique، suivi rentabilité، Sheet129، Les villes، Work Times + صفحات إضافية: Work Team، Ranking، Live Activity، Heatmap، CRM Ads، Salaire، Users، Historique + الصفحات المخصصة وصفحات البنات)
- ✅ جميع الوظائف والعمليات الحسابية ما تبدلاتش (العمولات، الرواتب، CA، التوصيل، الفلاتر، الاستيراد/التصدير، إلخ)
- ✅ نفس ملف `CRM.html` — الثيم غير **مضاف فوقو** (طبقة CSS فقط، بدون أي تغيير في الكود الأصلي)

## كيفاش تفتحو؟ / Comment lancer ?

```bash
cd dsvsv
python3 -m http.server 8000 --bind 0.0.0.0
```

ثم افتح: **http://localhost:8000** — الصفحة `index.html` كتعطي Splash صغير وكدير تحويل تلقائي لـ `CRM.html` (الـ Command Center).

> ⚠️ خاصك تفتحو عبر خادم HTTP محلي (ماشي مباشرة بـ file://) باش يخدم localStorage ديال الداتا.

## الملفات / Fichiers

| الملف | الدور |
|---|---|
| `CRM.html` | الـ CRM الأصلي **+** الثيم Command Center محقون فيه (كود الأصلي ما تبدلش) |
| `cc-theme.css` | الثيم الكامل (مصدر CSS) — طبقة تجميلية فوق Tailwind الأصلي |
| `build_theme.py` | سكريبت كيحقن الثيم فـ `CRM.html` بطريقة idempotente (أعد تشغيلو بعد أي تعديل على `cc-theme.css`) |
| `index.html` | Splash كيحوّل تلقائيًا لـ `CRM.html` |
| `X-para.zip` | نسخة أرشيفية من CRM الأصلي (بدون تغيير) |

## شنو تبدل؟ (بصري فقط) / Ce qui change (visuellement uniquement)

- 🎨 ثيم داكن "Mission Control": خلفية فضائية متدرجة + شبكة تكتيكية + هالات ضوئية
- 🕹️ شريط علوي زجاجي (glass) مع خط نيون + ساعة حية وتاريخ (overlay خارج React — ما كيأثرش على الأداء)
- 📑 أشرطة الصفحات (tabs) ولّات كبسولات زجاجية بحدود ملونة + توهج نيون للصفحة النشطة
- 📊 الجداول: رؤوس ملونة بتدرجات، zebra rows خفيفة، hover سماوي
- 🏷️ الشارات والبطاقات والمودالات: زجاج داكن مع ألوان نيون
- 🎛️ زر عائم للشات متوهج + شريط سفلي عائم (dock)
- 🌙 صفحة تسجيل الدخول على نفس الهوية البصرية

## مبدأ عدم المساس / Non-régression

الثيم مجرد **قراءة بصرية**: `cc-theme.css` كيتحط فآخر الـ `<head>` وكيعيد تعريف الألوان فوق كلاسات Tailwind الموجودة. ما كاين أي تغيير في الـ JavaScript، في الـ localStorage، ولا في منطق التطبيق. باش ترجع للشكل الأصلي، حيد غير `<style id="cc-command-center-theme">…</style>` و `<script>` الساعة من `CRM.html`.
