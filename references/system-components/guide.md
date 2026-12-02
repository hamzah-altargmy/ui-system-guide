# دليل مكونات الأنظمة والقوالب

حدّد النظام والمنصة والمدخل العام أولًا. افتح مرجع ذلك النظام، ثم ابحث عن المكوّن في سجلاته. في الردود بالعربية ترجم وصف المهمة إلى اسم الناشر؛ مثلًا قد تعني «نافذة حوار» Dialog أو Modal أو GlModal أو VDialog أو s-modal. احتفظ بحدود النظام في البحث والتنفيذ.

- [Kelvin UI](kelvin-ui/guide.md)
- [AdminKit](adminkit/guide.md)
- [Webix](webix/guide.md)
- [Angular Material](angular-material/guide.md)
- [Ant Design](ant-design/guide.md)
- [Atlassian Design System](atlassian/guide.md)
- [Uber Base Web](base/guide.md)
- [Blueprint](blueprint/guide.md)
- [IBM Carbon](carbon/guide.md)
- [Chakra UI](chakra/guide.md)
- [Elastic UI](elastic/guide.md)
- [Microsoft Fluent 2](fluent/guide.md)
- [Zendesk Garden](garden/guide.md)
- [Mantine](mantine/guide.md)
- [Google Material Design](material-design/guide.md)
- [Material UI](material-ui/guide.md)
- [GitLab Pajamas](pajamas/guide.md)
- [Pluralsight Classic](pluralsight/guide.md)
- [Shopify Polaris](polaris/guide.md)
- [GitHub Primer](primer/guide.md)
- [Radix UI](radix/guide.md)
- [Adobe Spectrum 2](spectrum/guide.md)
- [Vuetify](vuetify/guide.md)

## قراءة بطاقة المكوّن

من مجلد المهارة شغّل `python scripts/component_lookup.py --system radix --component DialogContent --entry @radix-ui/react-dialog --recipe`. ولعرض جميع مداخل نظام شغّل الأمر مع `--system` وحده. يمكن أيضًا قراءة records.jsonl لكل نظام مباشرة أو البحث فيه بـrg. استخدم exports.jsonl للوصول إلى واجهات TypeScript المساعدة والتصديرات التي تعذّر استنتاج نوعها من الحزمة.

1. **هوية التنفيذ.** يعطي entry مسار الاستيراد أو منصة التسجيل، وversion يحدد نسخة الحزمة أو تعريفات الوسوم. export يميّز default عن التصدير المسمى. source وcontract يشيران إلى مسار وسطر نسبةً إلى assets/systems/<system>. عند توفر implementation افتح هذا المسار لرؤية التنفيذ الفعلي. استخدم --detail لعرض نوع كل خاصية ومصدر تعريفها، و--example 2 لمقارنة استعمال آخر. في Polaris Web يحدد إصدار السجل حزمة الأنواع، وتحدد منصة Shopify إصدار المشغّل. في Compose قد تظهر تواقيع متعددة للاسم نفسه.
2. **الأجزاء العامة.** يعطي parts أعضاء namespace أو أعضاء ساكنة يمكن تركيبها. اقرأ slots وselector وevents وsignature إن وجدت. أعضاء العائلة التي تُصدّر بشكل منفصل يمكن إيجادها ببادئة الاسم. افتح مثال التكوين المطلوب لتحديد الاحتواء والترتيب، وتحقّق من الـProvider أو Portal والثيم في مدخل المشروع. وجود جزء في العائلة وحده لا يجعله إلزاميًا.
3. **المدخلات.** props هي الحقول التي استطاع الاستخراج تتبّعها. مرجع at يعيدك إلى التعريف. optional صفة من عقد النوع عندما أمكن قراءتها. افحص التوارث وoverloads والاتحادات في المصدر لمعرفة الشروط بين الحقول والبدائل. في Kotlin اقرأ التوقيع بما فيه القيم الافتراضية وفتحات المحتوى. في Vue راجع mixins ومواضع slot عند نقص البيانات الوصفية. الحقل الغائب عن الفهرس يحتاج إلى تحقق من تعريف النسخة.
4. **التركيب الفعلي.** افتح example لتجد ملف الناشر والسطر الذي يستعمل الوسم أو المكوّن. افحص جملة import، والمالك الفعلي للحالة، وعلاقة الوالد بالأجزاء، والخصائص الممررة. الأمثلة مرتبطة بذكر الاسم أو الوسم وقد تعرضه داخل مكوّن آخر. اقرأ أقرب provenance.json لمعرفة مصدر المثال ومراجعته؛ قد تختلف مراجعة المثال عن الحزمة. إذا غاب المثال المباشر، افتح التعريف والتنفيذ الفعليين، وابحث في component-examples لنفس النظام عن اسم التصدير وبدائله. عندما لا يثبت أي مصدر التكوين، وضّح الفجوة قبل استعمال خاصية أو جزء متخيّل.
5. **الإسقاط على المشروع.** عيّن لكل جزء مطلوب قيمة أو فعلًا من الشاشة القائمة. مثلًا، إغلاق الحوار عند النجاح تابع لنتيجة الحفظ؛ وموضع التركيز بعد الإغلاق تابع للعنصر الذي سيعود المستخدم إليه. استخدم [اختبارات السلوك المشتركة](../component-design.md) بعد معرفة واجهة النظام نفسه. نفّذ اختبارًا للمسار الحقيقي، ولحالة فشل أو إلغاء تخص التفاعل.

### حدود التغطية وإعادة التحقق

[تقرير التغطية](coverage.json) يفصل عدد السجلات عن عدد الأسماء وعن عدد السجلات ذات مثال مطابق. قد تتكرر الأسماء بين الحزم والمداخل أو تواقيع الدالة. تشمل السجلات أجزاء داخل التكوين مثل Header وTrigger وبعض القيم العامة التي تحتاج فحص تعريفها. يسجّل التقرير إصدارات الحزم حتى يستطيع الوكيل موازنتها بملف قفل المشروع. عند تغيير نسخة الحزمة، تصبح تعريفات المشروع المثبتة هي المرجع التنفيذي.
