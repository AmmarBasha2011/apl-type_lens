# مكتبة type_lens للغة APL

مكتبة type_lens للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `type_lens`.

## التثبيت

```
عمار مكتبة تحميل type_lens
```

أو من داخل مشروعك:

```apl
استورد type_lens
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `type_lens`، فلازم تكون متسطبة:

```
pip install type-lens
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 16، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوع_لينس_باراميتير_عرض_باراميتير_عرض` | `type_lens.parameter_view.ParameterView` | دالة |
| `نوع_لينس_باراميتير_عرض_باراميتير_عرض_فروم_باراميتير` | `type_lens.parameter_view.ParameterView.from_parameter` | دالة |
| `نوع_لينس_تيبينج_جلب_نوع_هينتس` | `type_lens.typing.get_type_hints` | دالة |
| `نوع_لينس_تيبينج_فيكس_انوتاتيد_وبتيونال_نوع_هينتس` | `type_lens.typing.fix_annotated_optional_type_hints` | دالة |
| `نوع_لينس_كالابل_عرض_كالابل_عرض` | `type_lens.callable_view.CallableView` | دالة |
| `نوع_لينس_كالابل_عرض_كالابل_عرض_فروم_كالابل` | `type_lens.callable_view.CallableView.from_callable` | دالة |
| `نوع_لينس_نوع_عرض_نوع_عرض` | `type_lens.type_view.TypeView` | دالة |
| `نوع_لينس_نوع_عرض_نوع_عرض_ستريب_نوع_الياس` | `type_lens.type_view.TypeView.strip_type_alias` | دالة |
| `نوع_لينس_نوع_عرض_نوع_عرض_ستريب_وبتيونال` | `type_lens.type_view.TypeView.strip_optional` | دالة |
| `نوع_لينس_نوع_عرض_نوع_عرض_هل_سوبتيب_من` | `type_lens.type_view.TypeView.is_subtype_of` | دالة |
| `نوع_لينس_نوع_عرض_نوع_عرض_هل_سوبكلاس_من` | `type_lens.type_view.TypeView.is_subclass_of` | دالة |
| `نوع_لينس_نوع_عرض_نوع_عرض_يملك_ينير_سوبتيب_من` | `type_lens.type_view.TypeView.has_inner_subtype_of` | دالة |
| `نوع_لينس_وتيلس_ونوراب_انوتاتيون` | `type_lens.utils.unwrap_annotation` | دالة |
| `نوع_لينس_يكسك_باراميتير_عرض_خطأ` | `type_lens.exc.ParameterViewError` | دالة |
| `نوع_لينس_يكسك_نوع_عرض_خطأ` | `type_lens.exc.TypeViewError` | دالة |
| `نوع_لينس_يكسك_نوع_لينس_خطأ` | `type_lens.exc.TypeLensError` | دالة |
| `نوع_لينس_باراميتير_عرض_TYPE_تشيكينج` | `type_lens.parameter_view.TYPE_CHECKING` | ثابت |
| `نوع_لينس_كالابل_عرض_TYPE_تشيكينج` | `type_lens.callable_view.TYPE_CHECKING` | ثابت |
