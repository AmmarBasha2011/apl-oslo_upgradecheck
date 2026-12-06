"""مولّد تلقائياً — مكتبة oslo_upgradecheck لـ APL.

مكتبة oslo_upgradecheck للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_upgradecheck، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_UPGRADECHECK_FUNCS = {
    "وسلو_وبجراديتشيك_كومون_تشيكس_تشيك_بوليسي_جسون": "oslo_upgradecheck.common_checks.check_policy_json",
    "وسلو_وبجراديتشيك_وبجراديتشيك_ريجيستير_كلي_خيارات": "oslo_upgradecheck.upgradecheck.register_cli_options",
    "وسلو_وبجراديتشيك_وبجراديتشيك_شغّل": "oslo_upgradecheck.upgradecheck.run",
    "وسلو_وبجراديتشيك_وبجراديتشيك_كود": "oslo_upgradecheck.upgradecheck.Code",
    "وسلو_وبجراديتشيك_وبجراديتشيك_مين": "oslo_upgradecheck.upgradecheck.main",
    "وسلو_وبجراديتشيك_وبجراديتشيك_نتيجة": "oslo_upgradecheck.upgradecheck.Result",
    "وسلو_وبجراديتشيك_وبجراديتشيك_وبجراد_كوماندس": "oslo_upgradecheck.upgradecheck.UpgradeCommands",
    "وسلو_وبجراديتشيك_وبجراديتشيك_وبجراد_كوماندس_تشيك": "oslo_upgradecheck.upgradecheck.UpgradeCommands.check",
}

OSLO_UPGRADECHECK_CONSTS = {
    "وسلو_وبجراديتشيك_وبجراديتشيك_كود_سوكسيس": "oslo_upgradecheck.upgradecheck.Code.SUCCESS",
    "وسلو_وبجراديتشيك_وبجراديتشيك_كود_فيلور": "oslo_upgradecheck.upgradecheck.Code.FAILURE",
    "وسلو_وبجراديتشيك_وبجراديتشيك_كود_وارنينج": "oslo_upgradecheck.upgradecheck.Code.WARNING",
}

IMPORT_MODULES = ['oslo_upgradecheck', 'oslo_upgradecheck.common_checks', 'oslo_upgradecheck.upgradecheck']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_upgradecheck)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_UPGRADECHECK_HELP = [
    "# oslo_upgradecheck - مكتبة oslo_upgradecheck للغة APL",
]

_OSLO_UPGRADECHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_upgradecheck_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_UPGRADECHECK_CONSTS:
        return OSLO_UPGRADECHECK_CONSTS[word]
    if word in OSLO_UPGRADECHECK_FUNCS:
        return OSLO_UPGRADECHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_UPGRADECHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_UPGRADECHECK_TOKEN.sub(_oslo_upgradecheck_replace, text)
