"""مولّد تلقائياً — مكتبة ensure لـ APL.

مكتبة ensure للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ensure، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENSURE_FUNCS = {
    "ينسور_مين_تشيك": "ensure.main.Check",
    "ينسور_مين_تشيك_وثيرويس": "ensure.main.Check.otherwise",
    "ينسور_مين_تشيك_ور_استدعاء": "ensure.main.Check.or_call",
    "ينسور_مين_تشيك_ور_ريس": "ensure.main.Check.or_raise",
    "ينسور_مين_ريفيرينك_ينسبيكتور": "ensure.main.ReferenceInspector",
    "ينسور_مين_سلسلة_ينسبيكتور": "ensure.main.ChainInspector",
    "ينسور_مين_كالابل_ينسبيكتور": "ensure.main.CallableInspector",
    "ينسور_مين_كالابل_ينسبيكتور_ريتورنس": "ensure.main.CallableInspector.returns",
    "ينسور_مين_مابينج_ينسبيكتور": "ensure.main.MappingInspector",
    "ينسور_مين_مابينج_ينسبيكتور_إلى": "ensure.main.MappingInspector.to",
    "ينسور_مين_مابينج_ينسبيكتور_إلى_نونيمبتي": "ensure.main.MappingInspector.to_nonempty",
    "ينسور_مين_مفتاح_ينسبيكتور": "ensure.main.KeyInspector",
    "ينسور_مين_مولتي_ينسبيكتور": "ensure.main.MultiInspector",
    "ينسور_مين_مولتي_ينسور": "ensure.main.MultiEnsure",
    "ينسور_مين_نو_وب_ينسبيكتور": "ensure.main.NoOpInspector",
    "ينسور_مين_ورابيد_فونكتيون": "ensure.main.WrappedFunction",
    "ينسور_مين_ورابيد_فونكتيون_ريتورن": "ensure.main.WrappedFunctionReturn",
    "ينسور_مين_يتيرابل_ينسبيكتور": "ensure.main.IterableInspector",
    "ينسور_مين_يتيرابل_ينسبيكتور_من": "ensure.main.IterableInspector.of",
    "ينسور_مين_يتيرابل_ينسبيكتور_من_نونيمبتي": "ensure.main.IterableInspector.of_nonempty",
    "ينسور_مين_ينسبيكتور": "ensure.main.Inspector",
    "ينسور_مين_ينسبيكتور_بروكسي": "ensure.main.InspectorProxy",
    "ينسور_مين_ينسور": "ensure.main.Ensure",
    "ينسور_مين_ينسور_انوتاتيونس": "ensure.main.ensure_annotations",
    "ينسور_مين_ينسور_خطأ": "ensure.main.EnsureError",
    "ينسور_مين_ينسور_دويس_نوت_يحتوي": "ensure.main.Ensure.does_not_contain",
    "ينسور_مين_ينسور_دويس_نوت_يكوال": "ensure.main.Ensure.does_not_equal",
    "ينسور_مين_ينسور_ريسيس": "ensure.main.Ensure.raises",
    "ينسور_مين_ينسور_ريسيس_ريجيكس": "ensure.main.Ensure.raises_regex",
    "ينسور_مين_ينسور_ساتيسفيس": "ensure.main.Ensure.satisfies",
    "ينسور_مين_ينسور_كاليد_ويث": "ensure.main.Ensure.called_with",
    "ينسور_مين_ينسور_مطابقات": "ensure.main.Ensure.matches",
    "ينسور_مين_ينسور_نوت_ا": "ensure.main.Ensure.not_a",
    "ينسور_مين_ينسور_نوت_ين": "ensure.main.Ensure.not_in",
    "ينسور_مين_ينسور_هاساتر": "ensure.main.Ensure.hasattr",
    "ينسور_مين_ينسور_هل": "ensure.main.Ensure.is_",
    "ينسور_مين_ينسور_هل_ا": "ensure.main.Ensure.is_a",
    "ينسور_مين_ينسور_هل_ا_بوسيتيف": "ensure.main.Ensure.is_a_positive",
    "ينسور_مين_ينسور_هل_ا_ضبط_من": "ensure.main.Ensure.is_a_set_of",
    "ينسور_مين_ينسور_هل_ا_قائمة_من": "ensure.main.Ensure.is_a_list_of",
    "ينسور_مين_ينسور_هل_ا_قاموس_من": "ensure.main.Ensure.is_a_dict_of",
    "ينسور_مين_ينسور_هل_ا_مابينج_من": "ensure.main.Ensure.is_a_mapping_of",
    "ينسور_مين_ينسور_هل_ا_نوميريك_بيتيسترينج": "ensure.main.Ensure.is_a_numeric_bytestring",
    "ينسور_مين_ينسور_هل_ا_نوميريك_نص": "ensure.main.Ensure.is_a_numeric_string",
    "ينسور_مين_ينسور_هل_ا_نونيجاتيف": "ensure.main.Ensure.is_a_nonnegative",
    "ينسور_مين_ينسور_هل_ا_نونيمبتي": "ensure.main.Ensure.is_a_nonempty",
    "ينسور_مين_ينسور_هل_ا_نيجاتيف": "ensure.main.Ensure.is_a_negative",
    "ينسور_مين_ينسور_هل_ان": "ensure.main.Ensure.is_an",
    "ينسور_مين_ينسور_هل_ان_يتيرابل_من": "ensure.main.Ensure.is_an_iterable_of",
    "ينسور_مين_ينسور_هل_ان_يمبتي": "ensure.main.Ensure.is_an_empty",
    "ينسور_مين_ينسور_هل_ان_ينتيجير_بيتيسترينج": "ensure.main.Ensure.is_an_integer_bytestring",
    "ينسور_مين_ينسور_هل_ان_ينتيجير_نص": "ensure.main.Ensure.is_an_integer_string",
    "ينسور_مين_ينسور_هل_ان_ينستانك_من": "ensure.main.Ensure.is_an_instance_of",
    "ينسور_مين_ينسور_هل_بوسيتيف": "ensure.main.Ensure.is_positive",
    "ينسور_مين_ينسور_هل_جريتير_ثان": "ensure.main.Ensure.is_greater_than",
    "ينسور_مين_ينسور_هل_جريتير_ثان_ور_يكوال_إلى": "ensure.main.Ensure.is_greater_than_or_equal_to",
    "ينسور_مين_ينسور_هل_خطأ": "ensure.main.Ensure.is_false",
    "ينسور_مين_ينسور_هل_صحيح": "ensure.main.Ensure.is_true",
    "ينسور_مين_ينسور_هل_كالابل": "ensure.main.Ensure.is_callable",
    "ينسور_مين_ينسور_هل_لاشيء": "ensure.main.Ensure.is_none",
    "ينسور_مين_ينسور_هل_ليس_ثان": "ensure.main.Ensure.is_less_than",
    "ينسور_مين_ينسور_هل_ليس_ثان_ور_يكوال_إلى": "ensure.main.Ensure.is_less_than_or_equal_to",
    "ينسور_مين_ينسور_هل_مرتب": "ensure.main.Ensure.is_sorted",
    "ينسور_مين_ينسور_هل_نوت": "ensure.main.Ensure.is_not",
    "ينسور_مين_ينسور_هل_نوت_ا": "ensure.main.Ensure.is_not_a",
    "ينسور_مين_ينسور_هل_نوت_لاشيء": "ensure.main.Ensure.is_not_none",
    "ينسور_مين_ينسور_هل_نوت_يكوال_إلى": "ensure.main.Ensure.is_not_equal_to",
    "ينسور_مين_ينسور_هل_نوت_ين": "ensure.main.Ensure.is_not_in",
    "ينسور_مين_ينسور_هل_نوميريك": "ensure.main.Ensure.is_numeric",
    "ينسور_مين_ينسور_هل_نونيجاتيف": "ensure.main.Ensure.is_nonnegative",
    "ينسور_مين_ينسور_هل_نونيمبتي": "ensure.main.Ensure.is_nonempty",
    "ينسور_مين_ينسور_هل_نيجاتيف": "ensure.main.Ensure.is_negative",
    "ينسور_مين_ينسور_هل_يمبتي": "ensure.main.Ensure.is_empty",
    "ينسور_مين_ينسور_هل_ين": "ensure.main.Ensure.is_in",
    "ينسور_مين_ينسور_ويث_ارجس": "ensure.main.Ensure.with_args",
    "ينسور_مين_ينسور_يتش_من": "ensure.main.Ensure.each_of",
    "ينسور_مين_ينسور_يحتوي": "ensure.main.Ensure.contains",
    "ينسور_مين_ينسور_يحتوي_سوم_من": "ensure.main.Ensure.contains_some_of",
    "ينسور_مين_ينسور_يحتوي_فقط": "ensure.main.Ensure.contains_only",
    "ينسور_مين_ينسور_يحتوي_كل_من": "ensure.main.Ensure.contains_all_of",
    "ينسور_مين_ينسور_يحتوي_لاشيء_من": "ensure.main.Ensure.contains_none_of",
    "ينسور_مين_ينسور_يحتوي_مفتاح": "ensure.main.Ensure.contains_key",
    "ينسور_مين_ينسور_يحتوي_نو": "ensure.main.Ensure.contains_no",
    "ينسور_مين_ينسور_يحتوي_واحد_من": "ensure.main.Ensure.contains_one_of",
    "ينسور_مين_ينسور_يحتوي_واحد_ور_مور_من": "ensure.main.Ensure.contains_one_or_more_of",
    "ينسور_مين_ينسور_يكسيدس": "ensure.main.Ensure.exceeds",
    "ينسور_مين_ينسور_يكوالس": "ensure.main.Ensure.equals",
    "ينسور_مين_ينسور_يملك_اتريبوت": "ensure.main.Ensure.has_attribute",
    "ينسور_مين_ينسور_يملك_طول": "ensure.main.Ensure.has_length",
    "ينسور_مين_ينسور_يملك_فقط_مفاتيح": "ensure.main.Ensure.has_only_keys",
    "ينسور_مين_ينسور_يملك_مفاتيح": "ensure.main.Ensure.has_keys",
    "ينسور_مين_ينسور_يملك_مفتاح": "ensure.main.Ensure.has_key",
}

ENSURE_CONSTS = {
}

IMPORT_MODULES = ['ensure', 'ensure.main']
IMPORT_CHECK = r"(?<![\w.])(?:ensure)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENSURE_HELP = [
    "# ensure - مكتبة ensure للغة APL",
]

_ENSURE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ensure_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENSURE_CONSTS:
        return ENSURE_CONSTS[word]
    if word in ENSURE_FUNCS:
        return ENSURE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENSURE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENSURE_TOKEN.sub(_ensure_replace, text)
