Last updated: 2026-12-06

# مكتبة iminuit للغة APL

مكتبة iminuit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iminuit`.

## التثبيت

```
عمار مكتبة تحميل iminuit
```

أو من داخل مشروعك:

```apl
استورد iminuit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iminuit`، فلازم تكون متسطبة:

```
pip install iminuit
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 99، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمينويت_بدج_فورمات_بدج_فورمات` | `iminuit.pdg_format.pdg_format` | دالة |
| `يمينويت_تيبينج_جت` | `iminuit.typing.Gt` | دالة |
| `يمينويت_تيبينج_جي` | `iminuit.typing.Ge` | دالة |
| `يمينويت_تيبينج_كوست` | `iminuit.typing.Cost` | دالة |
| `يمينويت_تيبينج_كوست_فيكتور` | `iminuit.typing.CostVector` | دالة |
| `يمينويت_تيبينج_لت` | `iminuit.typing.Lt` | دالة |
| `يمينويت_تيبينج_لوس_فونكتيون` | `iminuit.typing.LossFunction` | دالة |
| `يمينويت_تيبينج_لي` | `iminuit.typing.Le` | دالة |
| `يمينويت_تيبينج_موديل` | `iminuit.typing.Model` | دالة |
| `يمينويت_تيبينج_موديل_جرادينت` | `iminuit.typing.ModelGradient` | دالة |
| `يمينويت_تيبينج_وسير_باوند` | `iminuit.typing.UserBound` | دالة |
| `يمينويت_تيبينج_ينتيرفال` | `iminuit.typing.Interval` | دالة |
| `يمينويت_كوست_بويسون_تشي_2` | `iminuit.cost.poisson_chi2` | دالة |
| `يمينويت_كوست_بينيد_NLL` | `iminuit.cost.BinnedNLL` | دالة |
| `يمينويت_كوست_بينيد_كوست` | `iminuit.cost.BinnedCost` | دالة |
| `يمينويت_كوست_بينيد_كوست_بريديكتيون` | `iminuit.cost.BinnedCost.prediction` | دالة |
| `يمينويت_كوست_بينيد_كوست_فيسواليز` | `iminuit.cost.BinnedCost.visualize` | دالة |
| `يمينويت_كوست_بينيد_كوست_ويث_موديل` | `iminuit.cost.BinnedCostWithModel` | دالة |
| `يمينويت_كوست_تشي_2` | `iminuit.cost.chi2` | دالة |
| `يمينويت_كوست_تيمبلات` | `iminuit.cost.Template` | دالة |
| `يمينويت_كوست_تيمبلات_بريديكتيون` | `iminuit.cost.Template.prediction` | دالة |
| `يمينويت_كوست_تيمبلات_تشي_2_جسك` | `iminuit.cost.template_chi2_jsc` | دالة |
| `يمينويت_كوست_تيمبلات_تشي_2_دا` | `iminuit.cost.template_chi2_da` | دالة |
| `يمينويت_كوست_تيمبلات_نل_اسي` | `iminuit.cost.template_nll_asy` | دالة |
| `يمينويت_كوست_سجل_ور_زيرو` | `iminuit.cost.log_or_zero` | دالة |
| `يمينويت_كوست_كوست` | `iminuit.cost.Cost` | دالة |
| `يمينويت_كوست_كوست_جراد` | `iminuit.cost.Cost.grad` | دالة |
| `يمينويت_كوست_كوست_مجموع` | `iminuit.cost.CostSum` | دالة |
| `يمينويت_كوست_كوست_مجموع_فيسواليز` | `iminuit.cost.CostSum.visualize` | دالة |
| `يمينويت_كوست_كونستانت` | `iminuit.cost.Constant` | دالة |
| `يمينويت_كوست_ليست_سكواريس` | `iminuit.cost.LeastSquares` | دالة |
| `يمينويت_كوست_ليست_سكواريس_بريديكتيون` | `iminuit.cost.LeastSquares.prediction` | دالة |
| `يمينويت_كوست_ليست_سكواريس_فيسواليز` | `iminuit.cost.LeastSquares.visualize` | دالة |
| `يمينويت_كوست_ماسكيد_كوست` | `iminuit.cost.MaskedCost` | دالة |
| `يمينويت_كوست_ماسكيد_كوست_ويث_بولس` | `iminuit.cost.MaskedCostWithPulls` | دالة |
| `يمينويت_كوست_ماسكيد_كوست_ويث_بولس_بولس` | `iminuit.cost.MaskedCostWithPulls.pulls` | دالة |
| `يمينويت_كوست_مولتينوميال_تشي_2` | `iminuit.cost.multinomial_chi2` | دالة |
| `يمينويت_كوست_نورمال_كونسترينت` | `iminuit.cost.NormalConstraint` | دالة |
| `يمينويت_كوست_نورمال_كونسترينت_فيسواليز` | `iminuit.cost.NormalConstraint.visualize` | دالة |
| `يمينويت_كوست_ونبينيد_NLL` | `iminuit.cost.UnbinnedNLL` | دالة |
| `يمينويت_كوست_ونبينيد_كوست` | `iminuit.cost.UnbinnedCost` | دالة |
| `يمينويت_كوست_ونبينيد_كوست_فيسواليز` | `iminuit.cost.UnbinnedCost.visualize` | دالة |
| `يمينويت_كوست_ونبينيد_كوست_فيشير_ينفورماتيون` | `iminuit.cost.UnbinnedCost.fisher_information` | دالة |
| `يمينويت_كوست_ونبينيد_كوست_كوفاريانك` | `iminuit.cost.UnbinnedCost.covariance` | دالة |
| `يمينويت_كوست_يكستينديد_بينيد_NLL` | `iminuit.cost.ExtendedBinnedNLL` | دالة |
| `يمينويت_كوست_يكستينديد_ونبينيد_NLL` | `iminuit.cost.ExtendedUnbinnedNLL` | دالة |
| `يمينويت_مينويت_مينويت` | `iminuit.minuit.Minuit` | دالة |
| `يمينويت_مينويت_مينويت_بروفيل` | `iminuit.minuit.Minuit.profile` | دالة |
| `يمينويت_مينويت_مينويت_دراو_بروفيل` | `iminuit.minuit.Minuit.draw_profile` | دالة |
| `يمينويت_مينويت_مينويت_دراو_كونتاور` | `iminuit.minuit.Minuit.draw_contour` | دالة |
| `يمينويت_مينويت_مينويت_دراو_منبروفيل` | `iminuit.minuit.Minuit.draw_mnprofile` | دالة |
| `يمينويت_مينويت_مينويت_دراو_منكونتاور` | `iminuit.minuit.Minuit.draw_mncontour` | دالة |
| `يمينويت_مينويت_مينويت_دراو_منماتريكس` | `iminuit.minuit.Minuit.draw_mnmatrix` | دالة |
| `يمينويت_مينويت_مينويت_ريسيت` | `iminuit.minuit.Minuit.reset` | دالة |
| `يمينويت_مينويت_مينويت_سكان` | `iminuit.minuit.Minuit.scan` | دالة |
| `يمينويت_مينويت_مينويت_سيبي` | `iminuit.minuit.Minuit.scipy` | دالة |
| `يمينويت_مينويت_مينويت_سيمبليكس` | `iminuit.minuit.Minuit.simplex` | دالة |
| `يمينويت_مينويت_مينويت_فيسواليز` | `iminuit.minuit.Minuit.visualize` | دالة |
| `يمينويت_مينويت_مينويت_فيكستو` | `iminuit.minuit.Minuit.fixto` | دالة |
| `يمينويت_مينويت_مينويت_كونتاور` | `iminuit.minuit.Minuit.contour` | دالة |
| `يمينويت_مينويت_مينويت_منبروفيل` | `iminuit.minuit.Minuit.mnprofile` | دالة |
| `يمينويت_مينويت_مينويت_منكونتاور` | `iminuit.minuit.Minuit.mncontour` | دالة |
| `يمينويت_مينويت_مينويت_ميجراد` | `iminuit.minuit.Minuit.migrad` | دالة |
| `يمينويت_مينويت_مينويت_مينوس` | `iminuit.minuit.Minuit.minos` | دالة |
| `يمينويت_مينويت_مينويت_هيس` | `iminuit.minuit.Minuit.hesse` | دالة |
| `يمينويت_مينويت_مينويت_ينتيراكتيف` | `iminuit.minuit.Minuit.interactive` | دالة |
| `يمينويت_وارنينجس_I_مينويت_وارنينج` | `iminuit.warnings.IMinuitWarning` | دالة |
| `يمينويت_وارنينجس_بيرفورمانك_وارنينج` | `iminuit.warnings.PerformanceWarning` | دالة |
| `يمينويت_وارنينجس_هيس_فيليد_وارنينج` | `iminuit.warnings.HesseFailedWarning` | دالة |
| `يمينويت_وارنينجس_وبتيونال_ديبيندينسي_وارنينج` | `iminuit.warnings.OptionalDependencyWarning` | دالة |
| `يمينويت_وارنينجس_يرورديف_الريدي_ضبط_وارنينج` | `iminuit.warnings.ErrordefAlreadySetWarning` | دالة |
| `يمينويت_وتيل_F_أدنى` | `iminuit.util.FMin` | دالة |
| `يمينويت_وتيل_M_خطأ` | `iminuit.util.MError` | دالة |
| `يمينويت_وتيل_M_يرورس` | `iminuit.util.MErrors` | دالة |
| `يمينويت_وتيل_بارام` | `iminuit.util.Param` | دالة |
| `يمينويت_وتيل_بارامس` | `iminuit.util.Params` | دالة |
| `يمينويت_وتيل_بارامس_إلى_تابل` | `iminuit.util.Params.to_table` | دالة |
| `يمينويت_وتيل_باسيك_عرض` | `iminuit.util.BasicView` | دالة |
| `يمينويت_وتيل_باسيك_عرض_إلى_قاموس` | `iminuit.util.BasicView.to_dict` | دالة |
| `يمينويت_وتيل_بروجريس_بار` | `iminuit.util.ProgressBar` | دالة |
| `يمينويت_وتيل_ثابت_عرض` | `iminuit.util.FixedView` | دالة |
| `يمينويت_وتيل_ج_2` | `iminuit.util.g2` | دالة |
| `يمينويت_وتيل_جرادينت` | `iminuit.util.gradient` | دالة |
| `يمينويت_وتيل_حد_عرض` | `iminuit.util.LimitView` | دالة |
| `يمينويت_وتيل_خطأ_عرض` | `iminuit.util.ErrorView` | دالة |
| `يمينويت_وتيل_ديسكريب` | `iminuit.util.describe` | دالة |
| `يمينويت_وتيل_قيمة_عرض` | `iminuit.util.ValueView` | دالة |
| `يمينويت_وتيل_ماتريكس` | `iminuit.util.Matrix` | دالة |
| `يمينويت_وتيل_ماتريكس_إلى_تابل` | `iminuit.util.Matrix.to_table` | دالة |
| `يمينويت_وتيل_ماتريكس_إلى_قاموس` | `iminuit.util.Matrix.to_dict` | دالة |
| `يمينويت_وتيل_ماتريكس_كوريلاتيون` | `iminuit.util.Matrix.correlation` | دالة |
| `يمينويت_وتيل_ماك_ويث_سيجناتور` | `iminuit.util.make_with_signature` | دالة |
| `يمينويت_وتيل_ميرج_سيجناتوريس` | `iminuit.util.merge_signatures` | دالة |
| `يمينويت_وتيل_هل_بوسيتيف_ديفينيت` | `iminuit.util.is_positive_definite` | دالة |
| `يمينويت_وتيل_هل_جوبيتير` | `iminuit.util.is_jupyter` | دالة |
| `يمينويت_وتيل_هل_مودول_افيلابل` | `iminuit.util.is_module_available` | دالة |
| `يمينويت_وتيل_هيسيان` | `iminuit.util.hessian` | دالة |
| `يمينويت_يبيويدجيت_ماك_ويدجيت` | `iminuit.ipywidget.make_widget` | دالة |
| `يمينويت_يكسبيريمينتال_يكسبانديد` | `iminuit.experimental.expanded` | دالة |
| `يمينويت_كوست_تشيسكوار` | `iminuit.cost.CHISQUARE` | ثابت |
| `يمينويت_كوست_نيجاتيف_LOG_ليكيليهود` | `iminuit.cost.NEGATIVE_LOG_LIKELIHOOD` | ثابت |
| `يمينويت_مينويت_مينويت_LEAST_سكواريس` | `iminuit.minuit.Minuit.LEAST_SQUARES` | ثابت |
| `يمينويت_مينويت_مينويت_ليكيليهود` | `iminuit.minuit.Minuit.LIKELIHOOD` | ثابت |
