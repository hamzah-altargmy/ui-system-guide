# Radix UI

حدّد Primitives أو Themes أولًا. في Primitives قد تكون Root وTrigger وContent صادرات منفصلة في حزمة @radix-ui/react-*؛ قيّد البحث بالمدخل حتى لا تختلط Root الخاصة بالحوار مع Root الخاصة بالقائمة. تتبع ترتيب Portal وOverlay وContent وTitle من القصة الفعلية. عند استخدام asChild يجب أن يمرر العنصر الخصائص والمرجع المطلوبين.

ابدأ بـ `python scripts/component_lookup.py --system radix --component DialogContent --recipe` من مجلد المهارة. استخدم `--entry` لتمييز المداخل التي تتشارك اسمًا، و`--source` لفتح تعريف الناشر.

[سجلات المكونات](records.jsonl) · [دليل قراءة العقد والأمثلة](../guide.md)
