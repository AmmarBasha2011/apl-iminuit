"""مولّد تلقائياً — مكتبة iminuit لـ APL.

مكتبة iminuit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iminuit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMINUIT_FUNCS = {
    "يمينويت_بدج_فورمات_بدج_فورمات": "iminuit.pdg_format.pdg_format",
    "يمينويت_تيبينج_جت": "iminuit.typing.Gt",
    "يمينويت_تيبينج_جي": "iminuit.typing.Ge",
    "يمينويت_تيبينج_كوست": "iminuit.typing.Cost",
    "يمينويت_تيبينج_كوست_فيكتور": "iminuit.typing.CostVector",
    "يمينويت_تيبينج_لت": "iminuit.typing.Lt",
    "يمينويت_تيبينج_لوس_فونكتيون": "iminuit.typing.LossFunction",
    "يمينويت_تيبينج_لي": "iminuit.typing.Le",
    "يمينويت_تيبينج_موديل": "iminuit.typing.Model",
    "يمينويت_تيبينج_موديل_جرادينت": "iminuit.typing.ModelGradient",
    "يمينويت_تيبينج_وسير_باوند": "iminuit.typing.UserBound",
    "يمينويت_تيبينج_ينتيرفال": "iminuit.typing.Interval",
    "يمينويت_كوست_بويسون_تشي_2": "iminuit.cost.poisson_chi2",
    "يمينويت_كوست_بينيد_NLL": "iminuit.cost.BinnedNLL",
    "يمينويت_كوست_بينيد_كوست": "iminuit.cost.BinnedCost",
    "يمينويت_كوست_بينيد_كوست_بريديكتيون": "iminuit.cost.BinnedCost.prediction",
    "يمينويت_كوست_بينيد_كوست_فيسواليز": "iminuit.cost.BinnedCost.visualize",
    "يمينويت_كوست_بينيد_كوست_ويث_موديل": "iminuit.cost.BinnedCostWithModel",
    "يمينويت_كوست_تشي_2": "iminuit.cost.chi2",
    "يمينويت_كوست_تيمبلات": "iminuit.cost.Template",
    "يمينويت_كوست_تيمبلات_بريديكتيون": "iminuit.cost.Template.prediction",
    "يمينويت_كوست_تيمبلات_تشي_2_جسك": "iminuit.cost.template_chi2_jsc",
    "يمينويت_كوست_تيمبلات_تشي_2_دا": "iminuit.cost.template_chi2_da",
    "يمينويت_كوست_تيمبلات_نل_اسي": "iminuit.cost.template_nll_asy",
    "يمينويت_كوست_سجل_ور_زيرو": "iminuit.cost.log_or_zero",
    "يمينويت_كوست_كوست": "iminuit.cost.Cost",
    "يمينويت_كوست_كوست_جراد": "iminuit.cost.Cost.grad",
    "يمينويت_كوست_كوست_مجموع": "iminuit.cost.CostSum",
    "يمينويت_كوست_كوست_مجموع_فيسواليز": "iminuit.cost.CostSum.visualize",
    "يمينويت_كوست_كونستانت": "iminuit.cost.Constant",
    "يمينويت_كوست_ليست_سكواريس": "iminuit.cost.LeastSquares",
    "يمينويت_كوست_ليست_سكواريس_بريديكتيون": "iminuit.cost.LeastSquares.prediction",
    "يمينويت_كوست_ليست_سكواريس_فيسواليز": "iminuit.cost.LeastSquares.visualize",
    "يمينويت_كوست_ماسكيد_كوست": "iminuit.cost.MaskedCost",
    "يمينويت_كوست_ماسكيد_كوست_ويث_بولس": "iminuit.cost.MaskedCostWithPulls",
    "يمينويت_كوست_ماسكيد_كوست_ويث_بولس_بولس": "iminuit.cost.MaskedCostWithPulls.pulls",
    "يمينويت_كوست_مولتينوميال_تشي_2": "iminuit.cost.multinomial_chi2",
    "يمينويت_كوست_نورمال_كونسترينت": "iminuit.cost.NormalConstraint",
    "يمينويت_كوست_نورمال_كونسترينت_فيسواليز": "iminuit.cost.NormalConstraint.visualize",
    "يمينويت_كوست_ونبينيد_NLL": "iminuit.cost.UnbinnedNLL",
    "يمينويت_كوست_ونبينيد_كوست": "iminuit.cost.UnbinnedCost",
    "يمينويت_كوست_ونبينيد_كوست_فيسواليز": "iminuit.cost.UnbinnedCost.visualize",
    "يمينويت_كوست_ونبينيد_كوست_فيشير_ينفورماتيون": "iminuit.cost.UnbinnedCost.fisher_information",
    "يمينويت_كوست_ونبينيد_كوست_كوفاريانك": "iminuit.cost.UnbinnedCost.covariance",
    "يمينويت_كوست_يكستينديد_بينيد_NLL": "iminuit.cost.ExtendedBinnedNLL",
    "يمينويت_كوست_يكستينديد_ونبينيد_NLL": "iminuit.cost.ExtendedUnbinnedNLL",
    "يمينويت_مينويت_مينويت": "iminuit.minuit.Minuit",
    "يمينويت_مينويت_مينويت_بروفيل": "iminuit.minuit.Minuit.profile",
    "يمينويت_مينويت_مينويت_دراو_بروفيل": "iminuit.minuit.Minuit.draw_profile",
    "يمينويت_مينويت_مينويت_دراو_كونتاور": "iminuit.minuit.Minuit.draw_contour",
    "يمينويت_مينويت_مينويت_دراو_منبروفيل": "iminuit.minuit.Minuit.draw_mnprofile",
    "يمينويت_مينويت_مينويت_دراو_منكونتاور": "iminuit.minuit.Minuit.draw_mncontour",
    "يمينويت_مينويت_مينويت_دراو_منماتريكس": "iminuit.minuit.Minuit.draw_mnmatrix",
    "يمينويت_مينويت_مينويت_ريسيت": "iminuit.minuit.Minuit.reset",
    "يمينويت_مينويت_مينويت_سكان": "iminuit.minuit.Minuit.scan",
    "يمينويت_مينويت_مينويت_سيبي": "iminuit.minuit.Minuit.scipy",
    "يمينويت_مينويت_مينويت_سيمبليكس": "iminuit.minuit.Minuit.simplex",
    "يمينويت_مينويت_مينويت_فيسواليز": "iminuit.minuit.Minuit.visualize",
    "يمينويت_مينويت_مينويت_فيكستو": "iminuit.minuit.Minuit.fixto",
    "يمينويت_مينويت_مينويت_كونتاور": "iminuit.minuit.Minuit.contour",
    "يمينويت_مينويت_مينويت_منبروفيل": "iminuit.minuit.Minuit.mnprofile",
    "يمينويت_مينويت_مينويت_منكونتاور": "iminuit.minuit.Minuit.mncontour",
    "يمينويت_مينويت_مينويت_ميجراد": "iminuit.minuit.Minuit.migrad",
    "يمينويت_مينويت_مينويت_مينوس": "iminuit.minuit.Minuit.minos",
    "يمينويت_مينويت_مينويت_هيس": "iminuit.minuit.Minuit.hesse",
    "يمينويت_مينويت_مينويت_ينتيراكتيف": "iminuit.minuit.Minuit.interactive",
    "يمينويت_وارنينجس_I_مينويت_وارنينج": "iminuit.warnings.IMinuitWarning",
    "يمينويت_وارنينجس_بيرفورمانك_وارنينج": "iminuit.warnings.PerformanceWarning",
    "يمينويت_وارنينجس_هيس_فيليد_وارنينج": "iminuit.warnings.HesseFailedWarning",
    "يمينويت_وارنينجس_وبتيونال_ديبيندينسي_وارنينج": "iminuit.warnings.OptionalDependencyWarning",
    "يمينويت_وارنينجس_يرورديف_الريدي_ضبط_وارنينج": "iminuit.warnings.ErrordefAlreadySetWarning",
    "يمينويت_وتيل_F_أدنى": "iminuit.util.FMin",
    "يمينويت_وتيل_M_خطأ": "iminuit.util.MError",
    "يمينويت_وتيل_M_يرورس": "iminuit.util.MErrors",
    "يمينويت_وتيل_بارام": "iminuit.util.Param",
    "يمينويت_وتيل_بارامس": "iminuit.util.Params",
    "يمينويت_وتيل_بارامس_إلى_تابل": "iminuit.util.Params.to_table",
    "يمينويت_وتيل_باسيك_عرض": "iminuit.util.BasicView",
    "يمينويت_وتيل_باسيك_عرض_إلى_قاموس": "iminuit.util.BasicView.to_dict",
    "يمينويت_وتيل_بروجريس_بار": "iminuit.util.ProgressBar",
    "يمينويت_وتيل_ثابت_عرض": "iminuit.util.FixedView",
    "يمينويت_وتيل_ج_2": "iminuit.util.g2",
    "يمينويت_وتيل_جرادينت": "iminuit.util.gradient",
    "يمينويت_وتيل_حد_عرض": "iminuit.util.LimitView",
    "يمينويت_وتيل_خطأ_عرض": "iminuit.util.ErrorView",
    "يمينويت_وتيل_ديسكريب": "iminuit.util.describe",
    "يمينويت_وتيل_قيمة_عرض": "iminuit.util.ValueView",
    "يمينويت_وتيل_ماتريكس": "iminuit.util.Matrix",
    "يمينويت_وتيل_ماتريكس_إلى_تابل": "iminuit.util.Matrix.to_table",
    "يمينويت_وتيل_ماتريكس_إلى_قاموس": "iminuit.util.Matrix.to_dict",
    "يمينويت_وتيل_ماتريكس_كوريلاتيون": "iminuit.util.Matrix.correlation",
    "يمينويت_وتيل_ماك_ويث_سيجناتور": "iminuit.util.make_with_signature",
    "يمينويت_وتيل_ميرج_سيجناتوريس": "iminuit.util.merge_signatures",
    "يمينويت_وتيل_هل_بوسيتيف_ديفينيت": "iminuit.util.is_positive_definite",
    "يمينويت_وتيل_هل_جوبيتير": "iminuit.util.is_jupyter",
    "يمينويت_وتيل_هل_مودول_افيلابل": "iminuit.util.is_module_available",
    "يمينويت_وتيل_هيسيان": "iminuit.util.hessian",
    "يمينويت_يبيويدجيت_ماك_ويدجيت": "iminuit.ipywidget.make_widget",
    "يمينويت_يكسبيريمينتال_يكسبانديد": "iminuit.experimental.expanded",
}

IMINUIT_CONSTS = {
    "يمينويت_كوست_تشيسكوار": "iminuit.cost.CHISQUARE",
    "يمينويت_كوست_نيجاتيف_LOG_ليكيليهود": "iminuit.cost.NEGATIVE_LOG_LIKELIHOOD",
    "يمينويت_مينويت_مينويت_LEAST_سكواريس": "iminuit.minuit.Minuit.LEAST_SQUARES",
    "يمينويت_مينويت_مينويت_ليكيليهود": "iminuit.minuit.Minuit.LIKELIHOOD",
}

IMPORT_MODULES = ['iminuit', 'iminuit.cost', 'iminuit.experimental', 'iminuit.ipywidget', 'iminuit.minimize', 'iminuit.minuit', 'iminuit.pdg_format', 'iminuit.typing', 'iminuit.util', 'iminuit.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:iminuit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMINUIT_HELP = [
    "# iminuit - مكتبة iminuit للغة APL",
]

_IMINUIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iminuit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMINUIT_CONSTS:
        return IMINUIT_CONSTS[word]
    if word in IMINUIT_FUNCS:
        return IMINUIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMINUIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMINUIT_TOKEN.sub(_iminuit_replace, text)
