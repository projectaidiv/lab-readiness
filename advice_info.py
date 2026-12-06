"""نصايح التحضير للتدريب المعملي (مكتوبة يدويًا، مش ناتجة من الموديل — للأغراض التعليمية)."""

LEVELS = {
    "ready": {
        "ar": {
            "name": "جاهز",
            "summary": "أرقامك بتدل على استعداد كويس للنزول للتدريب المعملي. حافظ على الحضور والتركيز في الجانب العملي.",
            "plan": ["راجع قواعد السلامة الحيوية ومكافحة العدوى في المعمل قبل أول يوم.",
                     "اتأكد إنك عارف خطوات سحب العينات وتعريفها (بيانات المريض على الأنبوبة).",
                     "حضّر أسئلتك لمشرف المعمل عن الأجهزة وإجراءات العمل."],
        },
        "en": {
            "name": "Ready",
            "summary": "Your numbers suggest good readiness for lab training. Keep up your attendance and your focus on the practical side.",
            "plan": ["Review lab biosafety and infection-control rules before day one.",
                     "Make sure you know the steps of specimen collection and labelling (patient identifiers on the tube).",
                     "Prepare questions for your lab supervisor about the instruments and procedures."],
        },
    },
    "conditional": {
        "ar": {
            "name": "جاهز بشروط",
            "summary": "قريب من الجاهزية، بس لسه فيه شرط أو أكتر محتاج يتحسن. ركّز على النقاط اللي ظهرت في «إيه اللي ناقصني؟».",
            "plan": ["ابدأ بأضعف نقطة في القايمة اللي تحت.",
                     "اتفق مع مشرف العملي على حصص تعويض لو فاتك حاجة.",
                     "قيّم نفسك تاني بعد ما تحسّن الأرقام."],
        },
        "en": {
            "name": "Conditionally ready",
            "summary": "Close to ready, but one or more conditions still need to improve. Focus on the points listed under “What am I missing?”.",
            "plan": ["Start with the weakest point in the list below.",
                     "Agree with your practical supervisor on make-up sessions for anything you missed.",
                     "Re-check yourself after the numbers improve."],
        },
    },
    "needs_support": {
        "ar": {
            "name": "محتاج دعم قبل التدريب",
            "summary": "الأرقام الحالية بتقول إن الأفضل تاخد دعم قبل التدريب في المعمل، لأن التعامل مع عينات المرضى محتاج استعداد كويس. ده إرشاد مش حكم نهائي.",
            "plan": ["كلّم المنسق الأكاديمي أو مشرف التدريب وحدد خطة دعم.",
                     "اطلب حصص تقوية عملية قبل النزول.",
                     "ركّز الأول على الحضور والمهارات العملية الأساسية."],
        },
        "en": {
            "name": "Needs support before training",
            "summary": "The current numbers suggest getting support before lab training, since handling patient specimens needs solid preparation. This is guidance, not a final decision.",
            "plan": ["Talk to the academic coordinator or training supervisor and agree on a support plan.",
                     "Ask for extra practical sessions before starting.",
                     "Focus first on attendance and the basic practical skills."],
        },
    },
}

AREAS = {
    "attendance": {
        "ar": {"title": "الحضور",
               "items": ["الحضور العملي هو اللي بتتعلم فيه مهارات مبتتذاكرش من الكتاب (سحب العينات، التعامل مع الأجهزة).",
                         "عوّض الحصص العملية اللي فاتتك مع مشرف المعمل.",
                         "لو فيه ظروف بتمنعك من الحضور، بلّغ المنسق بدري."]},
        "en": {"title": "Attendance",
               "items": ["Practical sessions teach skills you cannot learn from a book (specimen collection, handling instruments).",
                         "Make up the practical sessions you missed with your lab supervisor.",
                         "If something prevents you from attending, tell the coordinator early."]},
    },
    "clinical": {
        "ar": {"title": "التدريب الإكلينيكي والمهارات المعملية",
               "items": ["السلامة الحيوية ومكافحة العدوى: غسل الأيدي، معدات الوقاية الشخصية، التخلص الآمن من الأدوات الحادة والنفايات.",
                         "سحب العينات وتعريفها: ترتيب الأنابيب وكتابة بيانات المريض صح.",
                         "أخطاء ما قبل التحليل: انحلال العينة، مضاد التجلط غير المناسب، التأخير في الفحص.",
                         "الأجهزة ومراقبة الجودة: المعايرة وعينات الضبط (QC).",
                         "توثيق النتائج وسرية بيانات المريض."]},
        "en": {"title": "Clinical training and lab skills",
               "items": ["Biosafety and infection control: hand hygiene, personal protective equipment, safe disposal of sharps and waste.",
                         "Specimen collection and labelling: order of draw and correct patient identifiers.",
                         "Pre-analytical errors: hemolysis, wrong anticoagulant, delays before testing.",
                         "Instruments and quality control: calibration and control samples (QC).",
                         "Result documentation and patient confidentiality."]},
    },
    "gpa": {
        "ar": {"title": "الجانب النظري (المعدل)",
               "items": ["راجع أساسيات أقسام المعمل: الهيماتولوجي، الكيمياء الحيوية الإكلينيكية، الميكروبيولوجي، المناعة، بنك الدم.",
                         "اربط النظري بالعملي: قبل كل حصة معمل راجع الفكرة النظرية للفحص.",
                         "ذاكر مع زمايلك وحل أسئلة سابقة في المواد الأضعف."]},
        "en": {"title": "Theory side (GPA)",
               "items": ["Review the basics of the lab disciplines: hematology, clinical chemistry, microbiology, immunology, blood bank.",
                         "Link theory to practice: before each lab session, review the theory behind the test.",
                         "Study with classmates and solve past questions in your weakest courses."]},
    },
}

YEAR_NOTE = {
    "y1": {"ar": "لو إنت في السنة الأولى: درجة التدريب غالبًا بتعكس العملي التمهيدي، فاعتبر النتيجة نظرة مبدئية.",
           "en": "If you are in the first year: the training score mostly reflects introductory practicals, so treat the result as a first look."},
}
