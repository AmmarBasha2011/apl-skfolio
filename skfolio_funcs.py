"""مولّد تلقائياً — مكتبة skfolio لـ APL.

مكتبة skfolio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skfolio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SKFOLIO_FUNCS = {
    "سكفوليو_أساس_أساس_اسيت_بانيل_ترانسفورمير": "skfolio.base.BaseAssetPanelTransformer",
    "سكفوليو_أساس_أساس_اسيت_بانيل_ترانسفورمير_فيت_ترانسفورم": "skfolio.base.BaseAssetPanelTransformer.fit_transform",
    "سكفوليو_أساس_أساس_كومبوسيتيون": "skfolio.base.BaseComposition",
    "سكفوليو_وتيلس_إحصاءات_CS_ويغتينج": "skfolio.utils.stats.CSWeighting",
    "سكفوليو_وتيلس_إحصاءات_N_بينس_ميثود": "skfolio.utils.stats.NBinsMethod",
    "سكفوليو_وتيلس_إحصاءات_اسيرت_هل_ديستانك": "skfolio.utils.stats.assert_is_distance",
    "سكفوليو_وتيلس_إحصاءات_اسيرت_هل_سكوار": "skfolio.utils.stats.assert_is_square",
    "سكفوليو_وتيلس_إحصاءات_اسيرت_هل_متماثل": "skfolio.utils.stats.assert_is_symmetric",
    "سكفوليو_وتيلس_إحصاءات_راند_ويغتس": "skfolio.utils.stats.rand_weights",
    "سكفوليو_وتيلس_إحصاءات_راند_ويغتس_ديريتشليت": "skfolio.utils.stats.rand_weights_dirichlet",
    "سكفوليو_وتيلس_إحصاءات_ساف_تشوليسكي": "skfolio.utils.stats.safe_cholesky",
    "سكفوليو_وتيلس_إحصاءات_ساف_ديفيد": "skfolio.utils.stats.safe_divide",
    "سكفوليو_وتيلس_إحصاءات_سكواريد_ستاندارديزيد_يوكليدين_ديست": "skfolio.utils.stats.squared_standardized_euclidean_dist",
    "سكفوليو_وتيلس_إحصاءات_سكواريد_ماهالانوبيس_ديست": "skfolio.utils.stats.squared_mahalanobis_dist",
    "سكفوليو_وتيلس_إحصاءات_سيميتريز": "skfolio.utils.stats.symmetrize",
    "سكفوليو_وتيلس_إحصاءات_عينة_فريد_سوبسيتس": "skfolio.utils.stats.sample_unique_subsets",
    "سكفوليو_وتيلس_إحصاءات_كس_بيرسون_كوريلاتيون": "skfolio.utils.stats.cs_pearson_correlation",
    "سكفوليو_وتيلس_إحصاءات_كس_رانك": "skfolio.utils.stats.cs_rank",
    "سكفوليو_وتيلس_إحصاءات_كس_سبيرمان_كوريلاتيون": "skfolio.utils.stats.cs_spearman_correlation",
    "سكفوليو_وتيلس_إحصاءات_كور_إلى_كوف": "skfolio.utils.stats.corr_to_cov",
    "سكفوليو_وتيلس_إحصاءات_كوريلاتيون_ميثود": "skfolio.utils.stats.CorrelationMethod",
    "سكفوليو_وتيلس_إحصاءات_كوف_إلى_كور": "skfolio.utils.stats.cov_to_corr",
    "سكفوليو_وتيلس_إحصاءات_كوف_نيريست": "skfolio.utils.stats.cov_nearest",
    "سكفوليو_وتيلس_إحصاءات_كومبوت_وبتيمال_ن_كلوستيرس": "skfolio.utils.stats.compute_optimal_n_clusters",
    "سكفوليو_وتيلس_إحصاءات_كومبيناتيون_حسب_فهرس": "skfolio.utils.stats.combination_by_index",
    "سكفوليو_وتيلس_إحصاءات_كوموتاتيون_ماتريكس": "skfolio.utils.stats.commutation_matrix",
    "سكفوليو_وتيلس_إحصاءات_متماثل_ستيب_وب_ماتريكس": "skfolio.utils.stats.symmetric_step_up_matrix",
    "سكفوليو_وتيلس_إحصاءات_مولتيبلي_حسب_ينفيرس": "skfolio.utils.stats.multiply_by_inverse",
    "سكفوليو_وتيلس_إحصاءات_مينيميز_ريلاتيف_ويغت_ديفياتيون": "skfolio.utils.stats.minimize_relative_weight_deviation",
    "سكفوليو_وتيلس_إحصاءات_ن_بينس_فريدمان": "skfolio.utils.stats.n_bins_freedman",
    "سكفوليو_وتيلس_إحصاءات_ن_بينس_كنوث": "skfolio.utils.stats.n_bins_knuth",
    "سكفوليو_وتيلس_إحصاءات_هل_بوسيتيف_ديفينيت": "skfolio.utils.stats.is_positive_definite",
    "سكفوليو_وتيلس_إحصاءات_هل_بوسيتيف_سيميديفينيت": "skfolio.utils.stats.is_positive_semidefinite",
    "سكفوليو_وتيلس_إحصاءات_هل_تشوليسكي_ديك": "skfolio.utils.stats.is_cholesky_dec",
    "سكفوليو_وتيلس_إحصاءات_ينفيرس_فولاتيليتي_ويغتس": "skfolio.utils.stats.inverse_volatility_weights",
    "سكفوليو_وتيلس_إحصاءات_ينفيرس_مولتيبلي": "skfolio.utils.stats.inverse_multiply",
    "سكفوليو_وتيلس_بوتستراب_ستاتيوناري_بوتستراب": "skfolio.utils.bootstrap.stationary_bootstrap",
    "سكفوليو_وتيلس_بوتستراب_وبتيمال_بلوك_حجم": "skfolio.utils.bootstrap.optimal_block_size",
    "سكفوليو_وتيلس_تولس_ابلي_نافذة_حجم": "skfolio.utils.tools.apply_window_size",
    "سكفوليو_وتيلس_تولس_ارجس_ناميس": "skfolio.utils.tools.args_names",
    "سكفوليو_وتيلس_تولس_استدعاء_اسيت_بانيل_ترانسفورم": "skfolio.utils.tools.call_asset_panel_transform",
    "سكفوليو_وتيلس_تولس_افتراضي_اسيت_ناميس": "skfolio.utils.tools.default_asset_names",
    "سكفوليو_وتيلس_تولس_اوتو_ينوم": "skfolio.utils.tools.AutoEnum",
    "سكفوليو_وتيلس_تولس_اوتو_ينوم_يملك": "skfolio.utils.tools.AutoEnum.has",
    "سكفوليو_وتيلس_تولس_بيسيكتيون": "skfolio.utils.tools.bisection",
    "سكفوليو_وتيلس_تولس_تشيك_يستيماتور": "skfolio.utils.tools.check_estimator",
    "سكفوليو_وتيلس_تولس_جلب_فيتور_ناميس": "skfolio.utils.tools.get_feature_names",
    "سكفوليو_وتيلس_تولس_ديدوبليكات_ناميس": "skfolio.utils.tools.deduplicate_names",
    "سكفوليو_وتيلس_تولس_ذاكرة_مؤقتة_ميثود": "skfolio.utils.tools.cache_method",
    "سكفوليو_وتيلس_تولس_ساف_قسّم": "skfolio.utils.tools.safe_split",
    "سكفوليو_وتيلس_تولس_ساف_ينديكسينج": "skfolio.utils.tools.safe_indexing",
    "سكفوليو_وتيلس_تولس_فاليدات_ينبوت_قائمة": "skfolio.utils.tools.validate_input_list",
    "سكفوليو_وتيلس_تولس_فورمات_ميسور": "skfolio.utils.tools.format_measure",
    "سكفوليو_وتيلس_تولس_فيت_اند_بريديكت": "skfolio.utils.tools.fit_and_predict",
    "سكفوليو_وتيلس_تولس_فيت_سينجل_يستيماتور": "skfolio.utils.tools.fit_single_estimator",
    "سكفوليو_وتيلس_تولس_مخزّن_بروبيرتي_سلوتس": "skfolio.utils.tools.cached_property_slots",
    "سكفوليو_وتيلس_تولس_هالف_ليف_إلى_ديكي_عامل": "skfolio.utils.tools.half_life_to_decay_factor",
    "سكفوليو_وتيلس_تولس_وبتيمال_راوندينج_ديسيمالس": "skfolio.utils.tools.optimal_rounding_decimals",
    "سكفوليو_وتيلس_تولس_ينبوت_إلى_اري": "skfolio.utils.tools.input_to_array",
    "سكفوليو_وتيلس_سورتينج_دومينات": "skfolio.utils.sorting.dominate",
    "سكفوليو_وتيلس_سورتينج_نون_دوميناتيد_رتّب": "skfolio.utils.sorting.non_dominated_sort",
    "سكفوليو_وتيلس_سورتينج_نون_دينوميناتيد_رتّب": "skfolio.utils.sorting.non_denominated_sort",
    "سكفوليو_وتيلس_فاليداتيون_فاليدات_اسيت_بانيل": "skfolio.utils.validation.validate_asset_panel",
    "سكفوليو_وتيلس_فاليداتيون_فاليدات_كروس_سيكتيونال_بيانات": "skfolio.utils.validation.validate_cross_sectional_data",
    "سكفوليو_وتيلس_فيجور_بلوت_كد_ديستريبوتيونس": "skfolio.utils.figure.plot_kde_distributions",
    "سكفوليو_وتيلس_فيجور_فورمات_بلوت_لابيل": "skfolio.utils.figure.format_plot_label",
    "سكفوليو_وتيلس_فيجور_فورمات_بلوت_لابيلس": "skfolio.utils.figure.format_plot_labels",
    "سكفوليو_وتيلس_فيجور_فورمات_بيريود": "skfolio.utils.figure.format_period",
    "سكفوليو_وتيلس_فيجور_كد_تراك": "skfolio.utils.figure.kde_trace",
    "سكفوليو_وتيلس_يكواتيونس_جمّع_كارديناليتيس_إلى_ماتريكس": "skfolio.utils.equations.group_cardinalities_to_matrix",
    "سكفوليو_وتيلس_يكواتيونس_يكواتيونس_إلى_ماتريكس": "skfolio.utils.equations.equations_to_matrix",
    "سكفوليو_يكسيبتيونس_جمّع_نوت_فاوند_خطأ": "skfolio.exceptions.GroupNotFoundError",
    "سكفوليو_يكسيبتيونس_دوبليكات_جراوبس_خطأ": "skfolio.exceptions.DuplicateGroupsError",
    "سكفوليو_يكسيبتيونس_سكفوليو_خطأ": "skfolio.exceptions.SkfolioError",
    "سكفوليو_يكسيبتيونس_سولفير_خطأ": "skfolio.exceptions.SolverError",
    "سكفوليو_يكسيبتيونس_عامل_نوت_فاوند_خطأ": "skfolio.exceptions.FactorNotFoundError",
    "سكفوليو_يكسيبتيونس_كونفيكس_وبتيميزاتيون_خطأ": "skfolio.exceptions.ConvexOptimizationError",
    "سكفوليو_يكسيبتيونس_نون_بوسيتيف_فاريانك_خطأ": "skfolio.exceptions.NonPositiveVarianceError",
    "سكفوليو_يكسيبتيونس_وبتيميزاتيون_خطأ": "skfolio.exceptions.OptimizationError",
    "سكفوليو_يكسيبتيونس_يكواتيون_إلى_ماتريكس_خطأ": "skfolio.exceptions.EquationToMatrixError",
}

SKFOLIO_CONSTS = {
    "سكفوليو_تيبينج_TYPE_تشيكينج": "skfolio.typing.TYPE_CHECKING",
    "سكفوليو_ديستريبوتيون_كوبولا_ونيفورم_مارجينال_يبسيلون": "skfolio.distribution.copula.UNIFORM_MARGINAL_EPSILON",
    "سكفوليو_كونتينيرس_ميسينج_كاتيجوري_CODE": "skfolio.containers.MISSING_CATEGORY_CODE",
    "سكفوليو_وبتيميزاتيون_TYPE_تشيكينج": "skfolio.optimization.TYPE_CHECKING",
    "سكفوليو_وبتيميزاتيون_كلوستير_TYPE_تشيكينج": "skfolio.optimization.cluster.TYPE_CHECKING",
    "سكفوليو_وبتيميزاتيون_كلوستير_هيرارتشيكال_TYPE_تشيكينج": "skfolio.optimization.cluster.hierarchical.TYPE_CHECKING",
    "سكفوليو_وتيلس_إحصاءات_CS_ويغتينج_بينتشمارك": "skfolio.utils.stats.CSWeighting.BENCHMARK",
    "سكفوليو_وتيلس_إحصاءات_CS_ويغتينج_ريجريسيون": "skfolio.utils.stats.CSWeighting.REGRESSION",
    "سكفوليو_وتيلس_إحصاءات_CS_ويغتينج_يدينتيتي": "skfolio.utils.stats.CSWeighting.IDENTITY",
    "سكفوليو_وتيلس_إحصاءات_CS_ويغتينج_ينفيرس_IDIO_فاريانك": "skfolio.utils.stats.CSWeighting.INVERSE_IDIO_VARIANCE",
    "سكفوليو_وتيلس_إحصاءات_N_بينس_ميثود_KNUTH": "skfolio.utils.stats.NBinsMethod.KNUTH",
    "سكفوليو_وتيلس_إحصاءات_N_بينس_ميثود_فريدمان": "skfolio.utils.stats.NBinsMethod.FREEDMAN",
    "سكفوليو_وتيلس_إحصاءات_كوريلاتيون_ميثود_بيرسون": "skfolio.utils.stats.CorrelationMethod.PEARSON",
    "سكفوليو_وتيلس_إحصاءات_كوريلاتيون_ميثود_سبيرمان": "skfolio.utils.stats.CorrelationMethod.SPEARMAN",
    "سكفوليو_وتيلس_فاليداتيون_TYPE_تشيكينج": "skfolio.utils.validation.TYPE_CHECKING",
}

IMPORT_MODULES = ['skfolio', 'skfolio.base', 'skfolio.containers', 'skfolio.distribution.copula', 'skfolio.exceptions', 'skfolio.optimization', 'skfolio.optimization.cluster', 'skfolio.optimization.cluster.hierarchical', 'skfolio.typing', 'skfolio.utils.bootstrap', 'skfolio.utils.equations', 'skfolio.utils.figure', 'skfolio.utils.sorting', 'skfolio.utils.stats', 'skfolio.utils.tools', 'skfolio.utils.validation']
IMPORT_CHECK = r"(?<![\w.])(?:skfolio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SKFOLIO_HELP = [
    "# skfolio - مكتبة skfolio للغة APL",
]

_SKFOLIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _skfolio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SKFOLIO_CONSTS:
        return SKFOLIO_CONSTS[word]
    if word in SKFOLIO_FUNCS:
        return SKFOLIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SKFOLIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SKFOLIO_TOKEN.sub(_skfolio_replace, text)
