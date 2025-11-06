تم إيقاف gomdslides.

استخدم https://github.com/nobonobo/spago-slides بدلاً من هذا.

# gomdslides

أبسط أداة عرض تقديمي لمطوري Go
(مخرجات wasm مكتوبة بلغة Go)

- اكتب بصيغة markdown
- استخدم wasmserve في التطوير
- "make deploy"
- قدم الملفات الثابتة من مجلد dist فقط

# مثال على النشر

- make deploy
- cd dist && python3 -m http.server
- open http://localhost:8000

# الميزات المدعومة

- كتل الأكواد والتمييز
- الأجزاء (fragment)
- الضوء الكاشف (spotlight)

# الاستخدام

- `<-` الصفحة السابقة
- `->` الصفحة التالية
- `s` أو النقر بالزر الأوسط للفأرة لتفعيل الضوء الكاشف
- `f` ملء الشاشة
- `r` إعادة تحميل contents.md
