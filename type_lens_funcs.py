"""مولّد تلقائياً — مكتبة type_lens لـ APL.

مكتبة type_lens للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية type_lens، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPE_LENS_FUNCS = {
    "نوع_لينس_باراميتير_عرض_باراميتير_عرض": "type_lens.parameter_view.ParameterView",
    "نوع_لينس_باراميتير_عرض_باراميتير_عرض_فروم_باراميتير": "type_lens.parameter_view.ParameterView.from_parameter",
    "نوع_لينس_تيبينج_جلب_نوع_هينتس": "type_lens.typing.get_type_hints",
    "نوع_لينس_تيبينج_فيكس_انوتاتيد_وبتيونال_نوع_هينتس": "type_lens.typing.fix_annotated_optional_type_hints",
    "نوع_لينس_كالابل_عرض_كالابل_عرض": "type_lens.callable_view.CallableView",
    "نوع_لينس_كالابل_عرض_كالابل_عرض_فروم_كالابل": "type_lens.callable_view.CallableView.from_callable",
    "نوع_لينس_نوع_عرض_نوع_عرض": "type_lens.type_view.TypeView",
    "نوع_لينس_نوع_عرض_نوع_عرض_ستريب_نوع_الياس": "type_lens.type_view.TypeView.strip_type_alias",
    "نوع_لينس_نوع_عرض_نوع_عرض_ستريب_وبتيونال": "type_lens.type_view.TypeView.strip_optional",
    "نوع_لينس_نوع_عرض_نوع_عرض_هل_سوبتيب_من": "type_lens.type_view.TypeView.is_subtype_of",
    "نوع_لينس_نوع_عرض_نوع_عرض_هل_سوبكلاس_من": "type_lens.type_view.TypeView.is_subclass_of",
    "نوع_لينس_نوع_عرض_نوع_عرض_يملك_ينير_سوبتيب_من": "type_lens.type_view.TypeView.has_inner_subtype_of",
    "نوع_لينس_وتيلس_ونوراب_انوتاتيون": "type_lens.utils.unwrap_annotation",
    "نوع_لينس_يكسك_باراميتير_عرض_خطأ": "type_lens.exc.ParameterViewError",
    "نوع_لينس_يكسك_نوع_عرض_خطأ": "type_lens.exc.TypeViewError",
    "نوع_لينس_يكسك_نوع_لينس_خطأ": "type_lens.exc.TypeLensError",
}

TYPE_LENS_CONSTS = {
    "نوع_لينس_باراميتير_عرض_TYPE_تشيكينج": "type_lens.parameter_view.TYPE_CHECKING",
    "نوع_لينس_كالابل_عرض_TYPE_تشيكينج": "type_lens.callable_view.TYPE_CHECKING",
}

IMPORT_MODULES = ['type_lens', 'type_lens.callable_view', 'type_lens.exc', 'type_lens.parameter_view', 'type_lens.type_view', 'type_lens.typing', 'type_lens.utils']
IMPORT_CHECK = r"(?<![\w.])(?:type_lens)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPE_LENS_HELP = [
    "# type_lens - مكتبة type_lens للغة APL",
]

_TYPE_LENS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _type_lens_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPE_LENS_CONSTS:
        return TYPE_LENS_CONSTS[word]
    if word in TYPE_LENS_FUNCS:
        return TYPE_LENS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPE_LENS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPE_LENS_TOKEN.sub(_type_lens_replace, text)
