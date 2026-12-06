# مكتبة ensure للغة APL

مكتبة ensure للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ensure`.

## التثبيت

```
عمار مكتبة تحميل ensure
```

أو من داخل مشروعك:

```apl
استورد ensure
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ensure`، فلازم تكون متسطبة:

```
pip install ensure
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 92، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينسور_مين_تشيك` | `ensure.main.Check` | دالة |
| `ينسور_مين_تشيك_وثيرويس` | `ensure.main.Check.otherwise` | دالة |
| `ينسور_مين_تشيك_ور_استدعاء` | `ensure.main.Check.or_call` | دالة |
| `ينسور_مين_تشيك_ور_ريس` | `ensure.main.Check.or_raise` | دالة |
| `ينسور_مين_ريفيرينك_ينسبيكتور` | `ensure.main.ReferenceInspector` | دالة |
| `ينسور_مين_سلسلة_ينسبيكتور` | `ensure.main.ChainInspector` | دالة |
| `ينسور_مين_كالابل_ينسبيكتور` | `ensure.main.CallableInspector` | دالة |
| `ينسور_مين_كالابل_ينسبيكتور_ريتورنس` | `ensure.main.CallableInspector.returns` | دالة |
| `ينسور_مين_مابينج_ينسبيكتور` | `ensure.main.MappingInspector` | دالة |
| `ينسور_مين_مابينج_ينسبيكتور_إلى` | `ensure.main.MappingInspector.to` | دالة |
| `ينسور_مين_مابينج_ينسبيكتور_إلى_نونيمبتي` | `ensure.main.MappingInspector.to_nonempty` | دالة |
| `ينسور_مين_مفتاح_ينسبيكتور` | `ensure.main.KeyInspector` | دالة |
| `ينسور_مين_مولتي_ينسبيكتور` | `ensure.main.MultiInspector` | دالة |
| `ينسور_مين_مولتي_ينسور` | `ensure.main.MultiEnsure` | دالة |
| `ينسور_مين_نو_وب_ينسبيكتور` | `ensure.main.NoOpInspector` | دالة |
| `ينسور_مين_ورابيد_فونكتيون` | `ensure.main.WrappedFunction` | دالة |
| `ينسور_مين_ورابيد_فونكتيون_ريتورن` | `ensure.main.WrappedFunctionReturn` | دالة |
| `ينسور_مين_يتيرابل_ينسبيكتور` | `ensure.main.IterableInspector` | دالة |
| `ينسور_مين_يتيرابل_ينسبيكتور_من` | `ensure.main.IterableInspector.of` | دالة |
| `ينسور_مين_يتيرابل_ينسبيكتور_من_نونيمبتي` | `ensure.main.IterableInspector.of_nonempty` | دالة |
| `ينسور_مين_ينسبيكتور` | `ensure.main.Inspector` | دالة |
| `ينسور_مين_ينسبيكتور_بروكسي` | `ensure.main.InspectorProxy` | دالة |
| `ينسور_مين_ينسور` | `ensure.main.Ensure` | دالة |
| `ينسور_مين_ينسور_انوتاتيونس` | `ensure.main.ensure_annotations` | دالة |
| `ينسور_مين_ينسور_خطأ` | `ensure.main.EnsureError` | دالة |
| `ينسور_مين_ينسور_دويس_نوت_يحتوي` | `ensure.main.Ensure.does_not_contain` | دالة |
| `ينسور_مين_ينسور_دويس_نوت_يكوال` | `ensure.main.Ensure.does_not_equal` | دالة |
| `ينسور_مين_ينسور_ريسيس` | `ensure.main.Ensure.raises` | دالة |
| `ينسور_مين_ينسور_ريسيس_ريجيكس` | `ensure.main.Ensure.raises_regex` | دالة |
| `ينسور_مين_ينسور_ساتيسفيس` | `ensure.main.Ensure.satisfies` | دالة |
| `ينسور_مين_ينسور_كاليد_ويث` | `ensure.main.Ensure.called_with` | دالة |
| `ينسور_مين_ينسور_مطابقات` | `ensure.main.Ensure.matches` | دالة |
| `ينسور_مين_ينسور_نوت_ا` | `ensure.main.Ensure.not_a` | دالة |
| `ينسور_مين_ينسور_نوت_ين` | `ensure.main.Ensure.not_in` | دالة |
| `ينسور_مين_ينسور_هاساتر` | `ensure.main.Ensure.hasattr` | دالة |
| `ينسور_مين_ينسور_هل` | `ensure.main.Ensure.is_` | دالة |
| `ينسور_مين_ينسور_هل_ا` | `ensure.main.Ensure.is_a` | دالة |
| `ينسور_مين_ينسور_هل_ا_بوسيتيف` | `ensure.main.Ensure.is_a_positive` | دالة |
| `ينسور_مين_ينسور_هل_ا_ضبط_من` | `ensure.main.Ensure.is_a_set_of` | دالة |
| `ينسور_مين_ينسور_هل_ا_قائمة_من` | `ensure.main.Ensure.is_a_list_of` | دالة |
| `ينسور_مين_ينسور_هل_ا_قاموس_من` | `ensure.main.Ensure.is_a_dict_of` | دالة |
| `ينسور_مين_ينسور_هل_ا_مابينج_من` | `ensure.main.Ensure.is_a_mapping_of` | دالة |
| `ينسور_مين_ينسور_هل_ا_نوميريك_بيتيسترينج` | `ensure.main.Ensure.is_a_numeric_bytestring` | دالة |
| `ينسور_مين_ينسور_هل_ا_نوميريك_نص` | `ensure.main.Ensure.is_a_numeric_string` | دالة |
| `ينسور_مين_ينسور_هل_ا_نونيجاتيف` | `ensure.main.Ensure.is_a_nonnegative` | دالة |
| `ينسور_مين_ينسور_هل_ا_نونيمبتي` | `ensure.main.Ensure.is_a_nonempty` | دالة |
| `ينسور_مين_ينسور_هل_ا_نيجاتيف` | `ensure.main.Ensure.is_a_negative` | دالة |
| `ينسور_مين_ينسور_هل_ان` | `ensure.main.Ensure.is_an` | دالة |
| `ينسور_مين_ينسور_هل_ان_يتيرابل_من` | `ensure.main.Ensure.is_an_iterable_of` | دالة |
| `ينسور_مين_ينسور_هل_ان_يمبتي` | `ensure.main.Ensure.is_an_empty` | دالة |
| `ينسور_مين_ينسور_هل_ان_ينتيجير_بيتيسترينج` | `ensure.main.Ensure.is_an_integer_bytestring` | دالة |
| `ينسور_مين_ينسور_هل_ان_ينتيجير_نص` | `ensure.main.Ensure.is_an_integer_string` | دالة |
| `ينسور_مين_ينسور_هل_ان_ينستانك_من` | `ensure.main.Ensure.is_an_instance_of` | دالة |
| `ينسور_مين_ينسور_هل_بوسيتيف` | `ensure.main.Ensure.is_positive` | دالة |
| `ينسور_مين_ينسور_هل_جريتير_ثان` | `ensure.main.Ensure.is_greater_than` | دالة |
| `ينسور_مين_ينسور_هل_جريتير_ثان_ور_يكوال_إلى` | `ensure.main.Ensure.is_greater_than_or_equal_to` | دالة |
| `ينسور_مين_ينسور_هل_خطأ` | `ensure.main.Ensure.is_false` | دالة |
| `ينسور_مين_ينسور_هل_صحيح` | `ensure.main.Ensure.is_true` | دالة |
| `ينسور_مين_ينسور_هل_كالابل` | `ensure.main.Ensure.is_callable` | دالة |
| `ينسور_مين_ينسور_هل_لاشيء` | `ensure.main.Ensure.is_none` | دالة |
| `ينسور_مين_ينسور_هل_ليس_ثان` | `ensure.main.Ensure.is_less_than` | دالة |
| `ينسور_مين_ينسور_هل_ليس_ثان_ور_يكوال_إلى` | `ensure.main.Ensure.is_less_than_or_equal_to` | دالة |
| `ينسور_مين_ينسور_هل_مرتب` | `ensure.main.Ensure.is_sorted` | دالة |
| `ينسور_مين_ينسور_هل_نوت` | `ensure.main.Ensure.is_not` | دالة |
| `ينسور_مين_ينسور_هل_نوت_ا` | `ensure.main.Ensure.is_not_a` | دالة |
| `ينسور_مين_ينسور_هل_نوت_لاشيء` | `ensure.main.Ensure.is_not_none` | دالة |
| `ينسور_مين_ينسور_هل_نوت_يكوال_إلى` | `ensure.main.Ensure.is_not_equal_to` | دالة |
| `ينسور_مين_ينسور_هل_نوت_ين` | `ensure.main.Ensure.is_not_in` | دالة |
| `ينسور_مين_ينسور_هل_نوميريك` | `ensure.main.Ensure.is_numeric` | دالة |
| `ينسور_مين_ينسور_هل_نونيجاتيف` | `ensure.main.Ensure.is_nonnegative` | دالة |
| `ينسور_مين_ينسور_هل_نونيمبتي` | `ensure.main.Ensure.is_nonempty` | دالة |
| `ينسور_مين_ينسور_هل_نيجاتيف` | `ensure.main.Ensure.is_negative` | دالة |
| `ينسور_مين_ينسور_هل_يمبتي` | `ensure.main.Ensure.is_empty` | دالة |
| `ينسور_مين_ينسور_هل_ين` | `ensure.main.Ensure.is_in` | دالة |
| `ينسور_مين_ينسور_ويث_ارجس` | `ensure.main.Ensure.with_args` | دالة |
| `ينسور_مين_ينسور_يتش_من` | `ensure.main.Ensure.each_of` | دالة |
| `ينسور_مين_ينسور_يحتوي` | `ensure.main.Ensure.contains` | دالة |
| `ينسور_مين_ينسور_يحتوي_سوم_من` | `ensure.main.Ensure.contains_some_of` | دالة |
| `ينسور_مين_ينسور_يحتوي_فقط` | `ensure.main.Ensure.contains_only` | دالة |
| `ينسور_مين_ينسور_يحتوي_كل_من` | `ensure.main.Ensure.contains_all_of` | دالة |
| `ينسور_مين_ينسور_يحتوي_لاشيء_من` | `ensure.main.Ensure.contains_none_of` | دالة |
| `ينسور_مين_ينسور_يحتوي_مفتاح` | `ensure.main.Ensure.contains_key` | دالة |
| `ينسور_مين_ينسور_يحتوي_نو` | `ensure.main.Ensure.contains_no` | دالة |
| `ينسور_مين_ينسور_يحتوي_واحد_من` | `ensure.main.Ensure.contains_one_of` | دالة |
| `ينسور_مين_ينسور_يحتوي_واحد_ور_مور_من` | `ensure.main.Ensure.contains_one_or_more_of` | دالة |
| `ينسور_مين_ينسور_يكسيدس` | `ensure.main.Ensure.exceeds` | دالة |
| `ينسور_مين_ينسور_يكوالس` | `ensure.main.Ensure.equals` | دالة |
| `ينسور_مين_ينسور_يملك_اتريبوت` | `ensure.main.Ensure.has_attribute` | دالة |
| `ينسور_مين_ينسور_يملك_طول` | `ensure.main.Ensure.has_length` | دالة |
| `ينسور_مين_ينسور_يملك_فقط_مفاتيح` | `ensure.main.Ensure.has_only_keys` | دالة |
| `ينسور_مين_ينسور_يملك_مفاتيح` | `ensure.main.Ensure.has_keys` | دالة |
| `ينسور_مين_ينسور_يملك_مفتاح` | `ensure.main.Ensure.has_key` | دالة |
