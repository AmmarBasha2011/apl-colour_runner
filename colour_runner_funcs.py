"""مولّد تلقائياً — مكتبة colour_runner لـ APL.

مكتبة colour_runner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colour_runner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLOUR_RUNNER_FUNCS = {
    "كولاور_رونير_دجانجو_رونير_كولاور_رونير_ميكسين": "colour_runner.django_runner.ColourRunnerMixin",
    "كولاور_رونير_دجانجو_رونير_كولاور_رونير_ميكسين_شغّل_سويت": "colour_runner.django_runner.ColourRunnerMixin.run_suite",
    "كولاور_رونير_رونير_كولاور_نص_تيست_رونير": "colour_runner.runner.ColourTextTestRunner",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة": "colour_runner.result.ColourTextTestResult",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_أضف_خطأ": "colour_runner.result.ColourTextTestResult.addError",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_أضف_سكيب": "colour_runner.result.ColourTextTestResult.addSkip",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_أضف_سوكسيس": "colour_runner.result.ColourTextTestResult.addSuccess",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_أضف_فيلور": "colour_runner.result.ColourTextTestResult.addFailure",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_أضف_ونيكسبيكتيد_سوكسيس": "colour_runner.result.ColourTextTestResult.addUnexpectedSuccess",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_أضف_يكسبيكتيد_فيلور": "colour_runner.result.ColourTextTestResult.addExpectedFailure",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_بدء_تيست": "colour_runner.result.ColourTextTestResult.startTest",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_برينت_خطأ_قائمة": "colour_runner.result.ColourTextTestResult.printErrorList",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_برينت_نتيجة": "colour_runner.result.ColourTextTestResult.printResult",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_برينت_يرورس": "colour_runner.result.ColourTextTestResult.printErrors",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_جلب_شورت_ديسكريبتيون": "colour_runner.result.ColourTextTestResult.getShortDescription",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_جلب_كلاس_ديسكريبتيون": "colour_runner.result.ColourTextTestResult.getClassDescription",
    "كولاور_رونير_نتيجة_كولاور_نص_تيست_نتيجة_جلب_لونج_ديسكريبتيون": "colour_runner.result.ColourTextTestResult.getLongDescription",
}

COLOUR_RUNNER_CONSTS = {
}

IMPORT_MODULES = ['colour_runner', 'colour_runner.django_runner', 'colour_runner.result', 'colour_runner.runner']
IMPORT_CHECK = r"(?<![\w.])(?:colour_runner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLOUR_RUNNER_HELP = [
    "# colour_runner - مكتبة colour_runner للغة APL",
]

_COLOUR_RUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colour_runner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLOUR_RUNNER_CONSTS:
        return COLOUR_RUNNER_CONSTS[word]
    if word in COLOUR_RUNNER_FUNCS:
        return COLOUR_RUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLOUR_RUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLOUR_RUNNER_TOKEN.sub(_colour_runner_replace, text)
