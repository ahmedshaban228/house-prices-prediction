"""Translations (English / Arabic) for the House Price Predictor app."""

DEFAULT_LANG = "en"   # غيّرها إلى "ar" لو عايز التطبيق يفتح عربي من البداية
DEFAULT_USD_EGP = 50.0  # سعر صرف افتراضي تقريبي — بيتعدّل من الشريط الجانبي

# ---------------------------------------------------------------- UI strings
UI = {
    "en": {
        "page_title": "House Price Predictor",
        "sidebar_title": "🏡 House Price AI",
        "sidebar_caption": "Machine Learning • Regression",
        "lang_button": "🌐 العربية",
        "navigate": "Navigate",
        "nav_predict": "Price Prediction",
        "nav_perf": "Model Performance",
        "nav_about": "About Project",
        "model_caption": "Model: Linear Regression",
        "dataset_caption": "Dataset: Ames Housing (train.csv)",
        "rate_label": "Exchange rate: 1 USD = ? EGP",
        "rate_help": "Editable. Used to convert the predicted price from USD to Egyptian pounds.",
        "hero_predict_title": "House Price Prediction",
        "hero_predict_sub": "Enter the property's details to estimate its sale price using a trained machine learning model.",
        "info_form": "The form starts with typical values from the training dataset. Change the fields to match the property.",
        "g_property": "Property & Location",
        "g_lot": "Lot & Land",
        "g_exterior": "Exterior & Materials",
        "g_basement": "Basement",
        "g_rooms": "Rooms & Interior",
        "g_garage": "Garage & Outdoor",
        "g_sale": "Construction & Sale",
        "g_other": "Other Details",
        "submit": "Predict House Price",
        "est_title": "Estimated Sale Price",
        "model_estimate": "Model estimate",
        "usd_name": "US Dollar (USD)",
        "egp_name": "Egyptian Pound (EGP)",
        "egp_unit": "EGP",
        "rate_used": "Converted at 1 USD = {rate:,.2f} EGP",
        "usd_note": "Price in the dataset currency",
        "disclaimer": "This is a model-based estimate, not a formal property valuation. Actual prices depend on market conditions and property inspection.",
        "egp_disclaimer": "The EGP figure is a direct currency conversion of the model's USD estimate. The model was trained on Ames, Iowa (USA) sales from 2006–2010, so it does not reflect Egyptian real-estate prices.",
        "perf_title": "Model Performance",
        "perf_sub": "Evaluation on a held-out validation set.",
        "m_r2": "Validation R²",
        "m_mae": "MAE",
        "m_rmse": "RMSE",
        "m_model": "Model",
        "m_split": "Validation setup",
        "m_rows": "Rows",
        "m_rows_val": "{val:,} validation / {train:,} training",
        "perf_caption": "Metrics are calculated after converting predictions back from log-price to the original SalePrice scale.",
        "perf_egp_caption": "≈ {egp:,.0f} EGP (at 1 USD = {rate:,.2f})",
        "about_title": "About the Project",
        "about_sub": "Ames Housing sale-price estimation.",
        "about_md": """
    This application uses a **Linear Regression** model trained on the supplied `train.csv` dataset.

    **Preprocessing follows the submitted notebook's approach:**
    - Missing-value imputation using median, zero, most-frequent, and `None` strategies.
    - IQR-based outlier capping, with the same excluded columns listed in the notebook.
    - One-hot encoding for categorical features (`drop='first'`, unknown categories ignored).
    - Log transformation for strongly skewed continuous features.
    - Standard scaling for continuous numeric features.
    - `log1p` transformation of `SalePrice` during model training.

    **Important:** preprocessing parameters are learned from training rows only and reused consistently for new predictions. The validation score is calculated on a held-out split; the final deployed model is then refitted on the full training dataset.
    """,
        "about_warn": "The app uses the supplied training dataset. The estimate should be treated as an analytical prediction, not a guaranteed market price.",
    },
    "ar": {
        "page_title": "التنبؤ بأسعار المنازل",
        "sidebar_title": "🏡 ذكاء أسعار المنازل",
        "sidebar_caption": "تعلّم الآلة • الانحدار",
        "lang_button": "🌐 English",
        "navigate": "التنقل",
        "nav_predict": "التنبؤ بالسعر",
        "nav_perf": "أداء النموذج",
        "nav_about": "عن المشروع",
        "model_caption": "النموذج: الانحدار الخطي (Linear Regression)",
        "dataset_caption": "البيانات: Ames Housing (train.csv)",
        "rate_label": "سعر الصرف: 1 دولار = ؟ جنيه",
        "rate_help": "قابل للتعديل. بيُستخدم لتحويل السعر المتوقع من الدولار إلى الجنيه المصري.",
        "hero_predict_title": "التنبؤ بسعر المنزل",
        "hero_predict_sub": "أدخل تفاصيل العقار لتقدير سعر بيعه باستخدام نموذج تعلّم آلة مُدرَّب.",
        "info_form": "النموذج بيبدأ بقيم نموذجية من بيانات التدريب. عدّل الحقول لتناسب العقار.",
        "g_property": "العقار والموقع",
        "g_lot": "الأرض والقطعة",
        "g_exterior": "الواجهة والمواد",
        "g_basement": "القبو (البدروم)",
        "g_rooms": "الغرف والتصميم الداخلي",
        "g_garage": "الجراج والمساحات الخارجية",
        "g_sale": "البناء والبيع",
        "g_other": "تفاصيل أخرى",
        "submit": "توقّع سعر المنزل",
        "est_title": "السعر التقديري للبيع",
        "model_estimate": "تقدير النموذج",
        "usd_name": "الدولار الأمريكي (USD)",
        "egp_name": "الجنيه المصري (EGP)",
        "egp_unit": "جنيه",
        "rate_used": "بسعر صرف 1 دولار = {rate:,.2f} جنيه",
        "usd_note": "السعر بعملة بيانات التدريب",
        "disclaimer": "هذا تقدير مبني على نموذج وليس تقييمًا عقاريًا رسميًا. الأسعار الفعلية تعتمد على ظروف السوق ومعاينة العقار.",
        "egp_disclaimer": "السعر بالجنيه هو تحويل مباشر لتقدير النموذج بالدولار. النموذج مُدرَّب على مبيعات مدينة إيمس (أيوا – أمريكا) في الفترة 2006–2010، فلا يعكس أسعار العقارات في مصر.",
        "perf_title": "أداء النموذج",
        "perf_sub": "التقييم على مجموعة تحقق (Validation) منفصلة.",
        "m_r2": "R² على بيانات التحقق",
        "m_mae": "متوسط الخطأ المطلق (MAE)",
        "m_rmse": "جذر متوسط مربع الخطأ (RMSE)",
        "m_model": "النموذج",
        "m_split": "طريقة التحقق",
        "m_rows": "عدد الصفوف",
        "m_rows_val": "{val:,} للتحقق / {train:,} للتدريب",
        "perf_caption": "المقاييس محسوبة بعد إعادة تحويل التوقعات من log-price إلى مقياس SalePrice الأصلي.",
        "perf_egp_caption": "≈ {egp:,.0f} جنيه (بسعر 1 دولار = {rate:,.2f})",
        "about_title": "عن المشروع",
        "about_sub": "تقدير أسعار بيع المنازل (Ames Housing).",
        "about_md": """
    يستخدم هذا التطبيق نموذج **الانحدار الخطي (Linear Regression)** المُدرَّب على ملف `train.csv`.

    **المعالجة المسبقة تتبع نهج الـ notebook المُقدَّم:**
    - تعويض القيم المفقودة بطرق: الوسيط، الصفر، الأكثر تكرارًا، و`None`.
    - تحديد القيم الشاذة بطريقة IQR (مع استثناء نفس الأعمدة المذكورة في الـ notebook).
    - ترميز الميزات الفئوية بـ One-Hot (`drop='first'` مع تجاهل الفئات غير المعروفة).
    - تحويل لوغاريتمي للميزات المستمرة شديدة الالتواء.
    - توحيد المقياس (Standard Scaling) للميزات العددية المستمرة.
    - تطبيق `log1p` على `SalePrice` أثناء تدريب النموذج.

    **مهم:** معاملات المعالجة المسبقة تُتعلَّم من صفوف التدريب فقط وتُستخدم بنفس الشكل مع التنبؤات الجديدة. درجة التحقق تُحسب على جزء منفصل، ثم يُعاد تدريب النموذج النهائي على كامل بيانات التدريب.
    """,
        "about_warn": "التطبيق يستخدم بيانات التدريب المرفقة. يجب اعتبار التقدير تنبؤًا تحليليًا وليس سعرًا سوقيًا مضمونًا.",
    },
}

# Values coming from the saved model bundle (English strings) -> Arabic
METRIC_TEXT_AR = {
    "Linear Regression": "الانحدار الخطي (Linear Regression)",
    "80% train / 20% validation; random_state=42": "80% تدريب / 20% تحقق؛ random_state=42",
}

# --------------------------------------------------------------- field labels (Arabic)
FIELD_AR = {
    "MSSubClass": "نوع المبنى (كود)", "MSZoning": "تصنيف المنطقة", "Neighborhood": "الحي",
    "BldgType": "نوع المبنى", "HouseStyle": "طراز المنزل", "OverallQual": "الجودة العامة (1-10)",
    "OverallCond": "الحالة العامة (1-9)", "Condition1": "الموقع المجاور (1)", "Condition2": "الموقع المجاور (2)",
    "LotFrontage": "عرض الواجهة على الشارع (قدم)", "LotArea": "مساحة الأرض (قدم²)",
    "Street": "نوع طريق الوصول", "Alley": "نوع الزقاق", "LotShape": "شكل الأرض",
    "LandContour": "تضاريس الأرض", "Utilities": "المرافق", "LotConfig": "موقع الأرض", "LandSlope": "ميل الأرض",
    "RoofStyle": "شكل السقف", "RoofMatl": "مادة السقف", "Exterior1st": "الكسوة الخارجية (1)",
    "Exterior2nd": "الكسوة الخارجية (2)", "MasVnrType": "نوع واجهة الطوب/الحجر",
    "MasVnrArea": "مساحة واجهة الطوب/الحجر (قدم²)", "ExterQual": "جودة الواجهة الخارجية",
    "ExterCond": "حالة الواجهة الخارجية", "Foundation": "نوع الأساس",
    "BsmtQual": "جودة القبو", "BsmtCond": "حالة القبو", "BsmtExposure": "تعرّض القبو للخارج",
    "BsmtFinType1": "تشطيب القبو (1)", "BsmtFinSF1": "مساحة التشطيب (1) (قدم²)",
    "BsmtFinType2": "تشطيب القبو (2)", "BsmtFinSF2": "مساحة التشطيب (2) (قدم²)",
    "BsmtUnfSF": "مساحة القبو غير المشطّبة (قدم²)", "TotalBsmtSF": "إجمالي مساحة القبو (قدم²)",
    "Heating": "نوع التدفئة", "HeatingQC": "جودة التدفئة", "CentralAir": "تكييف مركزي",
    "Electrical": "النظام الكهربائي",
    "1stFlrSF": "مساحة الدور الأول (قدم²)", "2ndFlrSF": "مساحة الدور الثاني (قدم²)",
    "LowQualFinSF": "مساحة التشطيب منخفض الجودة (قدم²)", "GrLivArea": "مساحة المعيشة فوق الأرض (قدم²)",
    "BsmtFullBath": "حمامات كاملة في القبو", "BsmtHalfBath": "حمامات نصفية في القبو",
    "FullBath": "حمامات كاملة", "HalfBath": "حمامات نصفية", "BedroomAbvGr": "غرف النوم (فوق الأرض)",
    "KitchenAbvGr": "عدد المطابخ", "KitchenQual": "جودة المطبخ", "TotRmsAbvGrd": "إجمالي الغرف فوق الأرض",
    "Functional": "الحالة الوظيفية للمنزل", "Fireplaces": "عدد المدافئ", "FireplaceQu": "جودة المدفأة",
    "GarageType": "نوع الجراج", "GarageYrBlt": "سنة بناء الجراج", "GarageFinish": "تشطيب الجراج",
    "GarageCars": "سعة الجراج (سيارات)", "GarageArea": "مساحة الجراج (قدم²)",
    "GarageQual": "جودة الجراج", "GarageCond": "حالة الجراج", "PavedDrive": "ممر السيارات",
    "WoodDeckSF": "مساحة الشرفة الخشبية (قدم²)", "OpenPorchSF": "مساحة الشرفة المفتوحة (قدم²)",
    "EnclosedPorch": "مساحة الشرفة المغلقة (قدم²)", "3SsnPorch": "مساحة شرفة الفصول الثلاثة (قدم²)",
    "ScreenPorch": "مساحة الشرفة المسقوفة بشبك (قدم²)", "PoolArea": "مساحة حمام السباحة (قدم²)",
    "PoolQC": "جودة حمام السباحة", "Fence": "نوع السور", "MiscFeature": "ميزة إضافية",
    "MiscVal": "قيمة الميزة الإضافية ($)", "YearBuilt": "سنة البناء", "YearRemodAdd": "سنة التجديد",
    "MoSold": "شهر البيع", "YrSold": "سنة البيع", "SaleType": "نوع البيع", "SaleCondition": "ظروف البيع",
}

# --------------------------------------------------------------- option labels (Arabic)
_QUALITY = {"Ex": "ممتاز", "Gd": "جيد", "TA": "متوسط", "Fa": "مقبول", "Po": "ضعيف"}
_CONDITION = {
    "Norm": "عادي", "Artery": "بجوار شارع رئيسي", "Feedr": "بجوار شارع فرعي",
    "PosA": "ملاصق لمعلم إيجابي (حديقة/منطقة خضراء)", "PosN": "قريب من معلم إيجابي (حديقة/منطقة خضراء)",
    "RRAn": "ملاصق لسكة حديد (شمال-جنوب)", "RRNn": "قريب من سكة حديد (شمال-جنوب)",
    "RRAe": "ملاصق لسكة حديد (شرق-غرب)", "RRNe": "قريب من سكة حديد (شرق-غرب)",
}
_EXTERIOR = {
    "AsbShng": "ألواح أسبستوس", "AsphShn": "ألواح أسفلت", "BrkComm": "طوب عادي", "Brk Cmn": "طوب عادي",
    "BrkFace": "طوب واجهات", "CBlock": "بلوك خرساني", "CemntBd": "ألواح أسمنتية", "CmentBd": "ألواح أسمنتية",
    "HdBoard": "ألواح خشب مضغوط", "ImStucc": "استوكو تقليد", "MetalSd": "ألواح معدنية",
    "Other": "أخرى", "Plywood": "خشب رقائقي", "Stone": "حجر", "Stucco": "استوكو (بياض)",
    "VinylSd": "فينيل", "Wd Sdng": "ألواح خشب", "WdShing": "خشب شينجل", "Wd Shng": "خشب شينجل",
}
_BSMT_FIN = {
    "GLQ": "جودة عالية (معيشة)", "ALQ": "جودة فوق المتوسط", "BLQ": "جودة تحت المتوسط",
    "Rec": "غرفة ترفيه", "LwQ": "جودة منخفضة", "Unf": "غير مشطّب",
}
_PAVING = {"Grvl": "حصى", "Pave": "مُعبّد"}

OPTION_AR = {
    "MSZoning": {"C (all)": "تجاري", "FV": "سكني - قرية عائمة", "RH": "سكني عالي الكثافة",
                 "RL": "سكني منخفض الكثافة", "RM": "سكني متوسط الكثافة"},
    "Street": _PAVING,
    "Alley": _PAVING,
    "LotShape": {"Reg": "منتظم", "IR1": "غير منتظم قليلًا", "IR2": "غير منتظم متوسط", "IR3": "غير منتظم جدًا"},
    "LandContour": {"Lvl": "مستوية", "Bnk": "منحدرة (Banked)", "HLS": "تل (Hillside)", "Low": "منخفضة"},
    "LotConfig": {"Inside": "داخلية", "Corner": "ناصية", "CulDSac": "شارع مسدود (Cul-de-sac)",
                  "FR2": "واجهتان على شارعين", "FR3": "ثلاث واجهات على شوارع"},
    "LandSlope": {"Gtl": "انحدار خفيف", "Mod": "انحدار متوسط", "Sev": "انحدار شديد"},
    "Neighborhood": {
        "Blmngtn": "بلومنجتون هايتس", "Blueste": "بلوستيم", "BrDale": "برايردايل", "BrkSide": "بروكسايد",
        "ClearCr": "كلير كريك", "CollgCr": "كوليدج كريك", "Crawfor": "كروفورد", "Edwards": "إدواردز",
        "Gilbert": "جيلبرت", "IDOTRR": "إيوا دوت والسكة الحديد", "MeadowV": "ميدو فيليدج", "Mitchel": "ميتشل",
        "NAmes": "شمال إيمس", "NPkVill": "نورث بارك فيلا", "NWAmes": "شمال غرب إيمس", "NoRidge": "نورثريدج",
        "NridgHt": "نورثريدج هايتس", "OldTown": "البلدة القديمة", "SWISU": "جنوب وغرب جامعة ولاية أيوا",
        "Sawyer": "سوير", "SawyerW": "غرب سوير", "Somerst": "سومرست", "StoneBr": "ستون بروك",
        "Timber": "تيمبر", "Veenker": "فينكر",
    },
    "Condition1": _CONDITION,
    "Condition2": _CONDITION,
    "BldgType": {"1Fam": "منزل لعائلة واحدة (منفصل)", "2fmCon": "محوَّل لعائلتين", "Duplex": "دوبلكس",
                 "TwnhsE": "تاون هاوس (وحدة طرفية)", "Twnhs": "تاون هاوس (وحدة داخلية)"},
    "HouseStyle": {"1Story": "دور واحد", "1.5Fin": "دور ونصف (العلوي مشطّب)", "1.5Unf": "دور ونصف (العلوي غير مشطّب)",
                   "2Story": "دوران", "2.5Fin": "دوران ونصف (مشطّب)", "2.5Unf": "دوران ونصف (غير مشطّب)",
                   "SFoyer": "مستويان منفصلان (Split Foyer)", "SLvl": "مستويات منفصلة (Split Level)"},
    "RoofStyle": {"Flat": "مسطح", "Gable": "جملون", "Gambrel": "جامبريل (شكل حظيرة)", "Hip": "رباعي الميول (Hip)",
                  "Mansard": "مانسارد", "Shed": "مائل (Shed)"},
    "RoofMatl": {"ClyTile": "قرميد طيني", "CompShg": "شينجل مركّب", "Membran": "غشاء", "Metal": "معدن",
                 "Roll": "لفائف", "Tar&Grv": "قار وحصى", "WdShake": "خشب (Shake)", "WdShngl": "خشب (Shingle)"},
    "Exterior1st": _EXTERIOR,
    "Exterior2nd": _EXTERIOR,
    "MasVnrType": {"BrkCmn": "طوب عادي", "BrkFace": "طوب واجهات", "Stone": "حجر"},
    "ExterQual": _QUALITY, "ExterCond": _QUALITY,
    "Foundation": {"BrkTil": "طوب/قرميد", "CBlock": "بلوك خرساني", "PConc": "خرسانة مصبوبة",
                   "Slab": "لبشة (Slab)", "Stone": "حجر", "Wood": "خشب"},
    "BsmtQual": _QUALITY, "BsmtCond": _QUALITY,
    "BsmtExposure": {"Gd": "تعرّض جيد", "Av": "تعرّض متوسط", "Mn": "تعرّض أدنى", "No": "لا يوجد"},
    "BsmtFinType1": _BSMT_FIN, "BsmtFinType2": _BSMT_FIN,
    "Heating": {"Floor": "تدفئة أرضية", "GasA": "غاز - هواء ساخن", "GasW": "غاز - ماء ساخن/بخار",
                "Grav": "تدفئة بالجاذبية", "OthW": "ماء ساخن/بخار (أخرى)", "Wall": "تدفئة جدارية"},
    "HeatingQC": _QUALITY,
    "CentralAir": {"Y": "نعم", "N": "لا"},
    "Electrical": {"SBrkr": "قواطع قياسية (أكثر من 60 أمبير)", "FuseA": "فيوزات (60 أمبير - جيدة)",
                   "FuseF": "فيوزات (60 أمبير - مقبولة)", "FuseP": "فيوزات (60 أمبير - ضعيفة)", "Mix": "مختلط"},
    "KitchenQual": _QUALITY,
    "Functional": {"Typ": "عادي (بدون عيوب)", "Min1": "عيوب بسيطة (1)", "Min2": "عيوب بسيطة (2)",
                   "Mod": "عيوب متوسطة", "Maj1": "عيوب كبيرة (1)", "Maj2": "عيوب كبيرة (2)", "Sev": "عيوب شديدة"},
    "FireplaceQu": _QUALITY,
    "GarageType": {"2Types": "أكثر من نوع", "Attchd": "ملحق بالمنزل", "Basment": "في القبو",
                   "BuiltIn": "مدمج بالمنزل", "CarPort": "مظلة سيارات", "Detchd": "منفصل عن المنزل"},
    "GarageFinish": {"Fin": "مشطّب", "RFn": "مشطّب جزئيًا", "Unf": "غير مشطّب"},
    "GarageQual": _QUALITY, "GarageCond": _QUALITY,
    "PavedDrive": {"Y": "مُعبّد", "P": "مُعبّد جزئيًا", "N": "غير مُعبّد"},
    "PoolQC": _QUALITY,
    "Fence": {"GdPrv": "خصوصية جيدة", "MnPrv": "خصوصية أدنى", "GdWo": "خشب جيد", "MnWw": "خشب/أسلاك أدنى"},
    "MiscFeature": {"Gar2": "جراج ثانٍ", "Othr": "أخرى", "Shed": "مخزن (Shed)", "TenC": "ملعب تنس"},
    "SaleType": {"WD": "عقد ضمان قانوني (تقليدي)", "CWD": "عقد ضمان - نقدي", "New": "منزل جديد",
                 "COD": "محكمة/تركة", "Con": "عقد بدفعة مقدمة 15%", "ConLw": "عقد بدفعة وفائدة منخفضتين",
                 "ConLI": "عقد بفائدة منخفضة", "ConLD": "عقد بدفعة مقدمة منخفضة", "Oth": "أخرى"},
    "SaleCondition": {"Normal": "عادي", "Abnorml": "غير عادي (حجز/بيع قصير)", "AdjLand": "شراء أرض مجاورة",
                      "Alloca": "تخصيص (وحدتان مرتبطتان)", "Family": "بيع بين أفراد العائلة",
                      "Partial": "منزل جديد (غير مكتمل وقت التقييم)"},
}


def t(lang: str, key: str, **kw) -> str:
    text = UI[lang][key]
    return text.format(**kw) if kw else text


def field_label(lang: str, col: str) -> str:
    if lang == "ar":
        return FIELD_AR.get(col, col.replace("_", " "))
    return col.replace("_", " ")


def option_label(lang: str, col: str, value) -> str:
    """Display text for a categorical option. The underlying value sent to the model never changes."""
    if lang == "ar":
        return OPTION_AR.get(col, {}).get(value, str(value))
    return str(value)
