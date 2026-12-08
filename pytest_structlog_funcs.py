"""مولّد تلقائياً — مكتبة pytest_structlog لـ APL.

مكتبة pytest_structlog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_structlog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_STRUCTLOG_FUNCS = {
    "بيتيست_ستروكتلوج_بيتيست_ادوبتيون": "pytest_structlog.pytest_addoption",
    "بيتيست_ستروكتلوج_بيتيست_رونتيست_استدعاء": "pytest_structlog.pytest_runtest_call",
    "بيتيست_ستروكتلوج_بيتيست_ريبورت_كوليكتيونفينيش": "pytest_structlog.pytest_report_collectionfinish",
    "بيتيست_ستروكتلوج_بيتيست_كونفيجور": "pytest_structlog.pytest_configure",
    "بيتيست_ستروكتلوج_بيتيست_ونكونفيجور": "pytest_structlog.pytest_unconfigure",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور": "pytest_structlog.StructuredLogCapture",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_خطأ": "pytest_structlog.StructuredLogCapture.error",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_ديبوج": "pytest_structlog.StructuredLogCapture.debug",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_سجل": "pytest_structlog.StructuredLogCapture.log",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_عدد": "pytest_structlog.StructuredLogCapture.count",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_كريتيكال": "pytest_structlog.StructuredLogCapture.critical",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_معلومات": "pytest_structlog.StructuredLogCapture.info",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_وارنينج": "pytest_structlog.StructuredLogCapture.warning",
    "بيتيست_ستروكتلوج_ستروكتوريد_سجل_كابتور_يملك": "pytest_structlog.StructuredLogCapture.has",
    "بيتيست_ستروكتلوج_سجل": "pytest_structlog.log",
    "بيتيست_ستروكتلوج_سيتينجس": "pytest_structlog.Settings",
    "بيتيست_ستروكتلوج_سيتينجس_ريسيت": "pytest_structlog.Settings.reset",
    "بيتيست_ستروكتلوج_سيتينجس_وس_بروسيسور": "pytest_structlog.Settings.use_processor",
    "بيتيست_ستروكتلوج_ليفيل_إلى_اسم": "pytest_structlog.level_to_name",
    "بيتيست_ستروكتلوج_نو_وب": "pytest_structlog.no_op",
    "بيتيست_ستروكتلوج_هل_سوبسيق": "pytest_structlog.is_subseq",
    "بيتيست_ستروكتلوج_هل_سوبماب": "pytest_structlog.is_submap",
    "بيتيست_ستروكتلوج_يفينت_قائمة": "pytest_structlog.EventList",
}

PYTEST_STRUCTLOG_CONSTS = {
}

IMPORT_MODULES = ['pytest_structlog']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_structlog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_STRUCTLOG_HELP = [
    "# pytest_structlog - مكتبة pytest_structlog للغة APL",
]

_PYTEST_STRUCTLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_structlog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_STRUCTLOG_CONSTS:
        return PYTEST_STRUCTLOG_CONSTS[word]
    if word in PYTEST_STRUCTLOG_FUNCS:
        return PYTEST_STRUCTLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_STRUCTLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_STRUCTLOG_TOKEN.sub(_pytest_structlog_replace, text)
