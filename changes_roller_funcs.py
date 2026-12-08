"""مولّد تلقائياً — مكتبة changes_roller لـ APL.

مكتبة roller للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية roller، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHANGES_ROLLER_FUNCS = {
    "رولير_إعداد_إعداد_بارسير": "roller.config.ConfigParser",
    "رولير_إعداد_إعداد_بارسير_بارس": "roller.config.ConfigParser.parse",
    "رولير_إعداد_سيريس_إعداد": "roller.config.SeriesConfig",
    "رولير_ريبورتير_ريبورتير": "roller.reporter.Reporter",
    "رولير_ريبورتير_ريبورتير_أضف_نتيجة": "roller.reporter.Reporter.add_result",
    "رولير_ريبورتير_ريبورتير_برينت_ريبو_بدء": "roller.reporter.Reporter.print_repo_start",
    "رولير_ريبورتير_ريبورتير_برينت_ستيب": "roller.reporter.Reporter.print_step",
    "رولير_ريبورتير_ريبورتير_برينت_سوماري": "roller.reporter.Reporter.print_summary",
    "رولير_ريبورتير_ريبورتير_برينت_هيدير": "roller.reporter.Reporter.print_header",
    "رولير_ريبورتير_ستاتوس": "roller.reporter.Status",
    "رولير_ريبوسيتوري_ريبوسيتوري": "roller.repository.Repository",
    "رولير_ريبوسيتوري_ريبوسيتوري_إنشاء_برانتش": "roller.repository.Repository.create_branch",
    "رولير_ريبوسيتوري_ريبوسيتوري_برانتش_يكسيستس": "roller.repository.Repository.branch_exists",
    "رولير_ريبوسيتوري_ريبوسيتوري_برانتش_يكسيستس_لوكالي": "roller.repository.Repository.branch_exists_locally",
    "رولير_ريبوسيتوري_ريبوسيتوري_تشيكاوت_برانتش": "roller.repository.Repository.checkout_branch",
    "رولير_ريبوسيتوري_ريبوسيتوري_جلب_كورينت_برانتش": "roller.repository.Repository.get_current_branch",
    "رولير_ريبوسيتوري_ريبوسيتوري_خطأ": "roller.repository.RepositoryError",
    "رولير_ريبوسيتوري_ريبوسيتوري_ستاج_كل": "roller.repository.Repository.stage_all",
    "رولير_ريبوسيتوري_ريبوسيتوري_سوبميت_ريفيو": "roller.repository.Repository.submit_review",
    "رولير_ريبوسيتوري_ريبوسيتوري_سيتوب_ريفيو": "roller.repository.Repository.setup_review",
    "رولير_ريبوسيتوري_ريبوسيتوري_شغّل_كوماند": "roller.repository.Repository.run_command",
    "رولير_ريبوسيتوري_ريبوسيتوري_كلون": "roller.repository.Repository.clone",
    "رولير_ريبوسيتوري_ريبوسيتوري_كوميت": "roller.repository.Repository.commit",
    "رولير_ريبوسيتوري_ريبوسيتوري_يملك_تشانجيس": "roller.repository.Repository.has_changes",
    "رولير_ريبوسيتوري_ريبوسيتوري_يملك_ونكوميتيد_تشانجيس": "roller.repository.Repository.has_uncommitted_changes",
    "رولير_وركسباك_وركسباك": "roller.workspace.Workspace",
    "رولير_وركسباك_وركسباك_إنشاء": "roller.workspace.Workspace.create",
    "رولير_وركسباك_وركسباك_جلب_ريبو_مسار": "roller.workspace.Workspace.get_repo_path",
    "رولير_وركسباك_وركسباك_كلينوب": "roller.workspace.Workspace.cleanup",
    "رولير_يكسيكوتور_باتش_يكسيكوتور": "roller.executor.PatchExecutor",
    "رولير_يكسيكوتور_باتش_يكسيكوتور_يكسيكوت": "roller.executor.PatchExecutor.execute",
}

CHANGES_ROLLER_CONSTS = {
}

IMPORT_MODULES = ['roller', 'roller.config', 'roller.executor', 'roller.reporter', 'roller.repository', 'roller.workspace']
IMPORT_CHECK = r"(?<![\w.])(?:roller)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHANGES_ROLLER_HELP = [
    "# changes_roller - مكتبة roller للغة APL",
]

_CHANGES_ROLLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _changes_roller_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHANGES_ROLLER_CONSTS:
        return CHANGES_ROLLER_CONSTS[word]
    if word in CHANGES_ROLLER_FUNCS:
        return CHANGES_ROLLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHANGES_ROLLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHANGES_ROLLER_TOKEN.sub(_changes_roller_replace, text)
