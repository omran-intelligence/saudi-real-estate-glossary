"""Build glossary.csv and glossary.jsonl from the entries defined below.

All definitions are original wording. Source URLs point to the official body's
public site and are only set for sites verified to resolve (see verify_urls.py).
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent

# Official body -> verified public URL (empty when not verified to resolve).
BODY_URL = {
    "ZATCA": "https://www.zatca.gov.sa",
    "Balady": "https://balady.gov.sa",
    "MOMAH": "https://momah.gov.sa",
}

P, T, L, O, X, PL, R, F, PR = (
    "property types", "transactions", "leasing", "off-plan", "taxes",
    "planning and permits", "registry", "finance", "professions",
)

# (term_ar, term_en, transliteration, category, definition_en, definition_ar, official_body)
E = [
    # property types
    ("أرض خام", "Raw land", "ard kham", P, "Land with no subdivision plan and no infrastructure yet.", "أرض لم تُقسَّم ولم تُزوَّد بالبنية التحتية بعد.", ""),
    ("أرض مخططة", "Subdivided land", "ard mukhattata", P, "Land inside an approved subdivision plan, split into numbered plots.", "أرض ضمن مخطط معتمد ومقسمة إلى قطع مرقمة.", "MOMAH"),
    ("قطعة أرض", "Plot", "qit'at ard", P, "A single numbered parcel within a subdivision plan.", "جزء واحد مرقم من أرض داخل مخطط.", ""),
    ("فيلا", "Villa", "villa", P, "A detached or semi-detached house, usually on its own plot.", "منزل مستقل أو شبه مستقل يقوم عادة على قطعة خاصة به.", ""),
    ("دوبلكس", "Duplex", "dublex", P, "A home spread over two floors, often sharing a wall with a neighbour.", "وحدة سكنية من طابقين غالبا ما تشترك بجدار مع الجار.", ""),
    ("تاون هاوس", "Townhouse", "town house", P, "A row house joined to others on one or both sides.", "منزل ضمن صف من المنازل المتلاصقة من جانب أو جانبين.", ""),
    ("شقة", "Apartment", "shaqqa", P, "A self-contained home on one floor of a multi-unit building.", "وحدة سكنية مستقلة في طابق من مبنى متعدد الوحدات.", ""),
    ("عمارة سكنية", "Residential building", "imara sakaniyya", P, "A building made up mainly of apartments.", "مبنى يتكون أساسا من شقق سكنية.", ""),
    ("دور", "Floor unit", "dawr", P, "A whole floor of a house sold or rented as one home.", "طابق كامل من منزل يُباع أو يؤجر كوحدة واحدة.", ""),
    ("ملحق", "Roof annex", "mulhaq", P, "A small unit built on the roof of a house or building.", "وحدة صغيرة مبنية على سطح منزل أو مبنى.", ""),
    ("استراحة", "Rest house", "istiraha", P, "A walled leisure property with open space, used for gatherings.", "عقار ترفيهي مسور بمساحات مفتوحة يستخدم للتجمعات.", ""),
    ("مزرعة", "Farm", "mazra'a", P, "Agricultural land, sometimes with a house and wells.", "أرض زراعية قد تضم منزلا وآبارا.", ""),
    ("محل تجاري", "Shop", "mahal tijari", P, "A ground-level retail unit facing a street.", "وحدة تجارية في الدور الأرضي تطل على شارع.", ""),
    ("معرض", "Showroom", "ma'rad", P, "A large retail unit used to display goods such as cars or furniture.", "وحدة تجارية كبيرة لعرض البضائع مثل السيارات أو الأثاث.", ""),
    ("مكتب", "Office", "maktab", P, "Space used for business administration.", "مساحة تستخدم للأعمال الإدارية.", ""),
    ("مستودع", "Warehouse", "mustawda'", P, "A building for storing goods.", "مبنى لتخزين البضائع.", ""),
    ("مجمع سكني", "Residential compound", "mujamma' sakani", P, "A gated group of homes with shared services.", "مجموعة منازل مسورة بخدمات مشتركة.", ""),
    ("مجمع تجاري", "Shopping centre", "mujamma' tijari", P, "A building or group of buildings housing many shops.", "مبنى أو مجموعة مبان تضم محلات عديدة.", ""),
    ("برج", "Tower", "burj", P, "A high-rise building for homes, offices or both.", "مبنى مرتفع للسكن أو المكاتب أو كليهما.", ""),
    ("شقة مفروشة", "Furnished apartment", "shaqqa mafrusha", P, "An apartment rented with furniture, often for short stays.", "شقة تؤجر مع الأثاث، غالبا لإقامات قصيرة.", ""),
    ("وحدة فندقية", "Hotel unit", "wahda funduqiyya", P, "A room or suite in a licensed hospitality building.", "غرفة أو جناح في منشأة ضيافة مرخصة.", ""),
    ("مبنى متعدد الاستخدامات", "Mixed-use building", "mabna muta'addid al-istikhdamat", P, "A building combining homes, offices or shops.", "مبنى يجمع بين السكن والمكاتب أو المحلات.", ""),
    ("أرض تجارية", "Commercial land", "ard tijariyya", P, "Land zoned for commercial use.", "أرض مخصصة للاستخدام التجاري.", "MOMAH"),
    ("أرض سكنية", "Residential land", "ard sakaniyya", P, "Land zoned for housing.", "أرض مخصصة للسكن.", "MOMAH"),
    ("أرض صناعية", "Industrial land", "ard sina'iyya", P, "Land zoned for factories and workshops.", "أرض مخصصة للمصانع والورش.", ""),
    ("وحدة سكنية", "Housing unit", "wahda sakaniyya", P, "Any self-contained home, whatever its type.", "أي مسكن مستقل أيا كان نوعه.", ""),
    # transactions
    ("بيع", "Sale", "bay'", T, "Transfer of ownership of a property in exchange for a price.", "نقل ملكية عقار مقابل ثمن.", ""),
    ("شراء", "Purchase", "shira'", T, "Acquiring ownership of a property for a price.", "تملك عقار مقابل ثمن.", ""),
    ("إفراغ", "Title transfer", "ifragh", T, "The formal step that moves the deed from seller to buyer.", "الإجراء الرسمي لنقل الصك من البائع إلى المشتري.", ""),
    ("عربون", "Deposit", "'arbun", T, "An advance paid to hold a deal, usually lost if the buyer withdraws.", "مبلغ مقدم لحجز الصفقة يُفقد عادة إذا انسحب المشتري.", ""),
    ("سعي", "Brokerage fee", "sa'y", T, "The commission paid to a broker for closing a deal.", "العمولة المدفوعة للوسيط مقابل إتمام الصفقة.", ""),
    ("مزاد عقاري", "Property auction", "mazad 'aqari", T, "A sale where the property goes to the highest bidder.", "بيع يرسو فيه العقار على صاحب أعلى عرض.", ""),
    ("هبة", "Gift", "hiba", T, "Transfer of a property without payment.", "نقل ملكية عقار دون مقابل.", ""),
    ("إرث", "Inheritance", "irth", T, "Passing of a property to heirs after the owner's death.", "انتقال العقار إلى الورثة بعد وفاة المالك.", ""),
    ("قسمة", "Partition", "qisma", T, "Dividing a jointly owned property between co-owners.", "تقسيم عقار مشترك بين الشركاء.", ""),
    ("مبادلة", "Property swap", "mubadala", T, "Exchanging one property for another.", "استبدال عقار بعقار آخر.", ""),
    ("رهن", "Mortgage charge", "rahn", T, "A lien placed on a property to secure a debt.", "قيد على العقار لضمان دين.", ""),
    ("فك الرهن", "Release of charge", "fakk ar-rahn", T, "Removing a lien once the debt is paid.", "رفع القيد بعد سداد الدين.", ""),
    ("وكالة", "Power of attorney", "wakala", T, "Authority given to another person to act on one's behalf.", "تفويض شخص آخر للتصرف نيابة عن الموكل.", ""),
    ("عقد بيع", "Sale contract", "'aqd bay'", T, "The written agreement setting the terms of a sale.", "اتفاق مكتوب يحدد شروط البيع.", ""),
    ("ثمن البيع", "Sale price", "thaman al-bay'", T, "The amount agreed between buyer and seller.", "المبلغ المتفق عليه بين البائع والمشتري.", ""),
    ("صفقة", "Transaction", "safqa", T, "A completed property deal.", "عملية عقارية مكتملة.", ""),
    ("مساهمة عقارية", "Real estate contribution scheme", "musahama 'aqariyya", T, "Pooling money from several investors to buy and develop land.", "جمع أموال عدة مستثمرين لشراء أرض وتطويرها.", ""),
    ("حق الشفعة", "Pre-emption right", "haqq ash-shuf'a", T, "A co-owner's right to buy a share before an outsider.", "حق الشريك في شراء الحصة قبل الغير.", ""),
    ("تملك غير السعوديين", "Non-Saudi ownership", "tamalluk ghayr as-sa'udiyyin", T, "Rules allowing foreigners to own property in set conditions.", "قواعد تسمح لغير السعوديين بتملك العقار بشروط محددة.", ""),
    ("المعاملة العقارية", "Real estate dealing", "al-mu'amala al-'aqariyya", T, "Any legal act on a property: sale, lease, charge or gift.", "أي تصرف قانوني على عقار: بيع أو إيجار أو رهن أو هبة.", ""),
    ("بيع على الخريطة", "Off-plan sale", "bay' 'ala al-khareeta", T, "Selling units before they are built.", "بيع الوحدات قبل بنائها.", ""),
    ("تقييم", "Valuation", "taqyeem", T, "An expert estimate of a property's market value.", "تقدير خبير للقيمة السوقية للعقار.", ""),
    ("القيمة السوقية", "Market value", "al-qima as-suqiyya", T, "The price a property would likely fetch between willing parties.", "الثمن المرجح للعقار بين طرفين راغبين.", ""),
    # leasing
    ("إيجار", "Ejar", "ijar", L, "The national electronic platform where rental contracts are registered.", "المنصة الإلكترونية الوطنية لتوثيق عقود الإيجار.", ""),
    ("عقد إيجار موحد", "Unified lease contract", "'aqd ijar muwahhad", L, "The standard rental contract format registered on the Ejar platform.", "صيغة عقد الإيجار الموحدة الموثقة في منصة إيجار.", ""),
    ("مؤجر", "Landlord", "mu'ajjir", L, "The party who rents out a property.", "الطرف الذي يؤجر العقار.", ""),
    ("مستأجر", "Tenant", "musta'jir", L, "The party who rents a property.", "الطرف الذي يستأجر العقار.", ""),
    ("أجرة", "Rent", "ujra", L, "The amount paid by the tenant for use of the property.", "المبلغ الذي يدفعه المستأجر مقابل الانتفاع بالعقار.", ""),
    ("دفعة إيجار", "Rent instalment", "daf'at ijar", L, "One scheduled rent payment within a contract.", "دفعة واحدة مجدولة من الإيجار ضمن العقد.", ""),
    ("تجديد العقد", "Lease renewal", "tajdid al-'aqd", L, "Extending a lease for a new term.", "تمديد عقد الإيجار لمدة جديدة.", ""),
    ("إخلاء", "Eviction", "ikhla'", L, "Requiring a tenant to leave the property.", "إلزام المستأجر بمغادرة العقار.", ""),
    ("تأمين", "Security deposit", "ta'meen", L, "Money held by the landlord against damage or unpaid rent.", "مبلغ يحتفظ به المؤجر ضمانا للأضرار أو الأجرة غير المدفوعة.", ""),
    ("وسيط عقاري", "Real estate broker", "wasit 'aqari", L, "A licensed intermediary between parties to a deal.", "وسيط مرخص بين أطراف الصفقة.", ""),
    ("إيجار سكني", "Residential lease", "ijar sakani", L, "A lease of a home.", "عقد إيجار لمسكن.", ""),
    ("إيجار تجاري", "Commercial lease", "ijar tijari", L, "A lease of a shop, office or other business premises.", "عقد إيجار لمحل أو مكتب أو منشأة تجارية.", ""),
    ("سند تنفيذي", "Enforceable instrument", "sanad tanfidhi", L, "A document that can be enforced by court without a new lawsuit; registered leases have this status.", "مستند يمكن تنفيذه قضائيا دون دعوى جديدة، ومنه عقود الإيجار الموثقة.", ""),
    ("إيجار منتهي بالتمليك", "Rent-to-own", "ijar muntahi bit-tamleek", L, "A lease where ownership passes to the tenant at the end.", "إيجار تنتقل فيه الملكية إلى المستأجر في نهايته.", ""),
    ("مدة الإيجار", "Lease term", "muddat al-ijar", L, "The period covered by a lease contract.", "المدة التي يغطيها عقد الإيجار.", ""),
    ("الإيجار من الباطن", "Subletting", "al-ijar min al-batin", L, "A tenant renting the property on to a third party.", "تأجير المستأجر العقار لطرف ثالث.", ""),
    ("خدمات مشتركة", "Service charge", "khadamat mushtaraka", L, "Fees for shared building services such as cleaning and security.", "رسوم الخدمات المشتركة في المبنى كالنظافة والحراسة.", ""),
    ("شبكة إيجار", "Ejar network", "shabakat ijar", L, "Licensed brokerage offices authorised to register leases.", "مكاتب الوساطة المرخصة المخولة بتوثيق العقود.", ""),
    ("عائد إيجاري", "Rental yield", "'a'id ijari", L, "Annual rent as a share of the property's value.", "الإيجار السنوي كنسبة من قيمة العقار.", ""),
    ("إشغال", "Occupancy", "ishghal", L, "The share of units that are rented or in use.", "نسبة الوحدات المؤجرة أو المستخدمة.", ""),
    # off-plan
    ("وافي", "Wafi", "wafi", O, "The programme that licenses and supervises off-plan sales.", "البرنامج الذي يرخص البيع على الخريطة ويشرف عليه.", ""),
    ("حساب ضمان", "Escrow account", "hisab daman", O, "A bank account holding buyers' payments, released to the developer by stage of works.", "حساب بنكي تودع فيه دفعات المشترين ويُصرف للمطور حسب مراحل الإنجاز.", ""),
    ("مطور عقاري", "Real estate developer", "mutawwir 'aqari", O, "A company that plans, builds and sells property projects.", "شركة تخطط مشاريع عقارية وتبنيها وتبيعها.", ""),
    ("ترخيص البيع على الخريطة", "Off-plan sales licence", "tarkhees al-bay' 'ala al-khareeta", O, "Approval a developer needs before selling units not yet built.", "موافقة يحتاجها المطور قبل بيع وحدات لم تُبن بعد.", ""),
    ("مستشار هندسي", "Engineering consultant", "mustashar handasi", O, "An independent firm checking construction progress on an off-plan project.", "مكتب مستقل يتحقق من تقدم البناء في مشروع على الخريطة.", ""),
    ("محاسب قانوني", "Chartered accountant", "muhasib qanuni", O, "An auditor reviewing escrow payments and project accounts.", "مراجع يدقق صرف حساب الضمان وحسابات المشروع.", ""),
    ("نسبة الإنجاز", "Completion rate", "nisbat al-injaz", O, "How much of the construction work is finished.", "مقدار ما أُنجز من أعمال البناء.", ""),
    ("تاريخ التسليم", "Handover date", "tarikh at-tasleem", O, "The date the buyer is due to receive the unit.", "التاريخ المقرر لاستلام المشتري الوحدة.", ""),
    ("خطة الدفع", "Payment plan", "khittat ad-daf'", O, "The schedule of instalments due from an off-plan buyer.", "جدول الدفعات المستحقة على مشتري الوحدة على الخريطة.", ""),
    ("مشروع عقاري", "Real estate project", "mashru' 'aqari", O, "A planned development of units, land or buildings.", "تطوير مخطط لوحدات أو أراض أو مبان.", ""),
    ("الشراكة مع المطورين", "Developer partnership", "ash-sharaka ma'a al-mutawwirin", O, "Joint schemes where a landowner and a developer share a project.", "شراكة يتقاسم فيها مالك الأرض والمطور مشروعا.", ""),
    ("ضمان العيوب", "Defects warranty", "daman al-'uyub", O, "The developer's duty to fix building faults for a set period after handover.", "التزام المطور بإصلاح عيوب البناء لمدة محددة بعد التسليم.", ""),
    ("الأعمال الهيكلية", "Structural works", "al-a'mal al-haykaliyya", O, "The frame of a building: foundations, columns, slabs.", "هيكل المبنى: الأساسات والأعمدة والأسقف.", ""),
    ("التشطيب", "Finishing", "at-tashtib", O, "Interior and exterior works after the structure, such as tiling and paint.", "الأعمال الداخلية والخارجية بعد الهيكل كالبلاط والدهان.", ""),
    # taxes
    ("ضريبة التصرفات العقارية", "Real Estate Transaction Tax (RETT)", "dareebat at-tasarrufat al-'aqariyya", X, "A tax levied on the value of a property when it changes hands.", "ضريبة تفرض على قيمة العقار عند انتقال ملكيته.", "ZATCA"),
    ("رسوم الأراضي البيضاء", "White land fee", "rusum al-aradi al-bayda'", X, "An annual charge on undeveloped urban land to encourage building on it.", "رسم سنوي على الأراضي غير المطورة داخل المدن لحث ملاكها على تطويرها.", "MOMAH"),
    ("أرض بيضاء", "White land", "ard bayda'", X, "Vacant land inside a city limit that has not been developed.", "أرض فضاء داخل النطاق العمراني لم تُطور.", "MOMAH"),
    ("ضريبة القيمة المضافة", "Value added tax (VAT)", "dareebat al-qima al-mudafa", X, "A consumption tax on goods and services, applied to some real estate supplies.", "ضريبة استهلاك على السلع والخدمات تنطبق على بعض التوريدات العقارية.", "ZATCA"),
    ("الزكاة", "Zakat", "az-zakat", X, "An annual religious levy on eligible wealth, including property held for trade.", "فريضة سنوية على الأموال المستحقة ومنها العقار المعد للتجارة.", "ZATCA"),
    ("إعفاء المسكن الأول", "First home exemption", "i'fa' al-maskan al-awwal", X, "Relief from transaction tax on a citizen's first home up to a ceiling.", "إعفاء من ضريبة التصرفات على المسكن الأول للمواطن حتى سقف محدد.", ""),
    ("شهادة سداد الضريبة", "Tax payment certificate", "shahadat sadad ad-dareeba", X, "Proof the transaction tax was paid, needed before transfer.", "إثبات سداد ضريبة التصرفات المطلوب قبل الإفراغ.", "ZATCA"),
    ("وعاء الضريبة", "Tax base", "wi'a' ad-dareeba", X, "The value the tax is calculated on.", "القيمة التي تحسب عليها الضريبة.", ""),
    ("النطاق العمراني", "Urban boundary", "an-nitaq al-'umrani", X, "The official limit within which urban development is allowed.", "الحد الرسمي الذي يُسمح بالتنمية العمرانية داخله.", "MOMAH"),
    ("رسوم بلدية", "Municipal fees", "rusum baladiyya", X, "Charges paid to the municipality for permits and services.", "رسوم تدفع للبلدية مقابل الرخص والخدمات.", "Balady"),
    # planning and permits
    ("بلدي", "Balady", "baladi", PL, "The municipal e-services platform for building permits and licences.", "منصة الخدمات البلدية الإلكترونية لرخص البناء وغيرها.", "Balady"),
    ("رخصة بناء", "Building permit", "rukhsat bina'", PL, "Municipal approval required before construction starts.", "موافقة بلدية مطلوبة قبل بدء البناء.", "Balady"),
    ("شهادة إتمام البناء", "Completion certificate", "shahadat itmam al-bina'", PL, "Confirmation that a building was finished as permitted.", "إثبات أن المبنى أُنجز وفق الرخصة.", "Balady"),
    ("مخطط معتمد", "Approved plan", "mukhattat mu'tamad", PL, "A land subdivision plan approved by the municipality.", "مخطط تقسيم أراض اعتمدته البلدية.", "MOMAH"),
    ("اشتراطات البناء", "Building regulations", "ishtiratat al-bina'", PL, "Rules on height, setbacks and coverage for a plot.", "قواعد الارتفاع والارتدادات ونسبة البناء للقطعة.", "MOMAH"),
    ("ارتداد", "Setback", "irtidad", PL, "Required distance between a building and its plot boundary.", "المسافة الواجبة بين المبنى وحدود القطعة.", ""),
    ("نسبة البناء", "Site coverage", "nisbat al-bina'", PL, "Share of the plot that the building may cover.", "نسبة مساحة القطعة المسموح بالبناء عليها.", ""),
    ("معامل البناء", "Floor area ratio", "mu'amil al-bina'", PL, "Total built floor area allowed relative to plot area.", "إجمالي مساحة الطوابق المسموحة نسبة إلى مساحة الأرض.", ""),
    ("عدد الأدوار", "Number of floors", "'adad al-adwar", PL, "Maximum storeys allowed on a plot.", "أقصى عدد طوابق مسموح به على القطعة.", ""),
    ("استعمالات الأراضي", "Land use", "isti'malat al-aradi", PL, "The permitted purpose of land, such as housing, commerce or industry.", "الغرض المسموح للأرض كالسكن أو التجارة أو الصناعة.", "MOMAH"),
    ("تغيير الاستخدام", "Change of use", "taghyeer al-istikhdam", PL, "Approval to use land or a building for a different purpose.", "موافقة على استخدام أرض أو مبنى لغرض مختلف.", "Balady"),
    ("رخصة هدم", "Demolition permit", "rukhsat hadm", PL, "Approval needed to pull down a building.", "موافقة مطلوبة لهدم مبنى.", "Balady"),
    ("رخصة ترميم", "Renovation permit", "rukhsat tarmeem", PL, "Approval for repair or alteration works.", "موافقة على أعمال الإصلاح أو التعديل.", "Balady"),
    ("كروكي", "Site sketch", "kroki", PL, "A municipal drawing showing a plot's location and dimensions.", "رسم بلدي يوضح موقع القطعة وأبعادها.", "Balady"),
    ("قرار مساحي", "Survey report", "qarar masahi", PL, "An official survey fixing a plot's boundaries and area.", "مسح رسمي يحدد حدود القطعة ومساحتها.", ""),
    ("حي", "District", "hayy", PL, "A named neighbourhood within a city.", "منطقة سكنية مسماة داخل المدينة.", ""),
    ("بلدية", "Municipality", "baladiyya", PL, "The local authority managing permits and services.", "الجهة المحلية المسؤولة عن الرخص والخدمات.", "MOMAH"),
    ("أمانة", "City municipality", "amana", PL, "The main municipal authority of a large city or region.", "الجهة البلدية الرئيسية لمدينة كبرى أو منطقة.", "MOMAH"),
    ("المخطط الشامل", "Master plan", "al-mukhattat ash-shamil", PL, "A long-term plan setting how a city or area will grow.", "خطة طويلة المدى لنمو مدينة أو منطقة.", ""),
    ("البنية التحتية", "Infrastructure", "al-binya at-tahtiyya", PL, "Roads, water, power and drainage serving land.", "الطرق والمياه والكهرباء والصرف التي تخدم الأرض.", ""),
    ("كود البناء السعودي", "Saudi Building Code", "kod al-bina' as-sa'udi", PL, "The national set of technical rules for design and construction.", "مجموعة القواعد الفنية الوطنية للتصميم والبناء.", ""),
    ("رخصة الدفاع المدني", "Civil defence clearance", "rukhsat ad-difa' al-madani", PL, "Fire-safety approval for a building or business.", "موافقة السلامة من الحرائق لمبنى أو منشأة.", ""),
    # registry
    ("صك", "Title deed", "sakk", R, "The official document proving ownership of a property.", "المستند الرسمي الذي يثبت ملكية العقار.", ""),
    ("صك إلكتروني", "Electronic deed", "sakk iliktroni", R, "A title deed issued and stored digitally.", "صك ملكية يصدر ويحفظ رقميا.", ""),
    ("رقم الصك", "Deed number", "raqm as-sakk", R, "The unique identifier of a title deed.", "المعرف الفريد لصك الملكية.", ""),
    ("السجل العقاري", "Real estate register", "as-sijill al-'aqari", R, "The official register recording each property and the rights on it.", "السجل الرسمي الذي يقيد كل عقار والحقوق المترتبة عليه.", ""),
    ("الوحدة العقارية", "Real estate unit", "al-wahda al-'aqariyya", R, "A property as recorded in the register, with its own number.", "عقار مقيد في السجل برقم خاص به.", ""),
    ("الرقم العقاري", "Property number", "ar-raqm al-'aqari", R, "The unique number given to a property in the register.", "الرقم الفريد للعقار في السجل.", ""),
    ("تحديث الصك", "Deed update", "tahdeeth as-sakk", R, "Linking an old paper deed to the digital register.", "ربط صك ورقي قديم بالسجل الرقمي.", ""),
    ("كتابة العدل", "Notary", "kitabat al-'adl", R, "The office that authenticates property transfers and powers of attorney.", "الجهة التي توثق نقل الملكية والوكالات.", ""),
    ("الموثق", "Licensed notary", "al-muwaththiq", R, "A private licensed professional authorised to notarise deals.", "مهني خاص مرخص لتوثيق العقود.", ""),
    ("حجة استحكام", "Possession title", "hujjat istihkam", R, "A deed issued by court to prove ownership of land held without a deed.", "صك تصدره المحكمة لإثبات ملكية أرض لا صك لها.", ""),
    ("ملكية مشتركة", "Joint ownership", "milkiyya mushtaraka", R, "Ownership of one property by several people in shares.", "ملكية عقار واحد لعدة أشخاص بحصص.", ""),
    ("ملكية الوحدات", "Strata ownership", "milkiyyat al-wahadat", R, "Separate ownership of units in a building with shared common parts.", "ملكية مستقلة للوحدات في مبنى مع أجزاء مشتركة.", ""),
    ("اتحاد الملاك", "Owners' association", "ittihad al-mullak", R, "The body of unit owners managing a building's common parts.", "كيان ملاك الوحدات الذي يدير الأجزاء المشتركة.", ""),
    ("حدود العقار", "Property boundaries", "hudud al-'aqar", R, "The lines and neighbours marking the limits of a plot.", "الخطوط والجيران الذين يحددون نهايات القطعة.", ""),
    ("مساحة الصك", "Deed area", "masahat as-sakk", R, "The land area stated on the title deed.", "مساحة الأرض المذكورة في الصك.", ""),
    ("وقف", "Endowment (waqf)", "waqf", R, "Property dedicated permanently to a charitable or family purpose.", "عقار محبوس على غرض خيري أو أهلي بشكل دائم.", ""),
    ("إيقاف الصك", "Deed freeze", "iqaf as-sakk", R, "A block preventing any dealing on a deed, often by court order.", "منع أي تصرف على الصك غالبا بأمر قضائي.", ""),
    ("حق الانتفاع", "Usufruct", "haqq al-intifa'", R, "The right to use a property and its income without owning it.", "حق استعمال العقار والانتفاع بدخله دون تملكه.", ""),
    ("حق الارتفاق", "Easement", "haqq al-irtifaq", R, "A right over a neighbouring property, such as passage.", "حق على عقار مجاور كحق المرور.", ""),
    # finance
    ("تمويل عقاري", "Home finance", "tamweel 'aqari", F, "Bank or company funding to buy or build a property.", "تمويل من بنك أو شركة لشراء عقار أو بنائه.", "SAMA"),
    ("صندوق التنمية العقارية", "Real Estate Development Fund (REDF)", "sunduq at-tanmiya al-'aqariyya", F, "The state fund supporting citizens' access to home finance.", "صندوق حكومي يدعم حصول المواطنين على تمويل المسكن.", ""),
    ("الدعم السكني", "Housing support", "ad-da'm as-sakani", F, "State help that lowers the cost of home finance for eligible citizens.", "دعم حكومي يخفض تكلفة تمويل المسكن للمستحقين.", ""),
    ("مرابحة", "Murabaha", "murabaha", F, "Islamic finance where the bank buys the property and resells it at a disclosed margin.", "تمويل إسلامي يشتري فيه البنك العقار ويبيعه بربح معلوم.", "SAMA"),
    ("إجارة", "Ijara", "ijara", F, "Islamic lease finance ending with transfer of ownership.", "تمويل إسلامي بالإيجار ينتهي بنقل الملكية.", "SAMA"),
    ("دفعة أولى", "Down payment", "daf'a ula", F, "The share of the price the buyer pays upfront.", "الجزء من الثمن الذي يدفعه المشتري مقدما.", ""),
    ("نسبة التمويل إلى القيمة", "Loan-to-value ratio", "nisbat at-tamweel ila al-qima", F, "Finance amount as a share of property value.", "مبلغ التمويل كنسبة من قيمة العقار.", "SAMA"),
    ("القسط الشهري", "Monthly instalment", "al-qist ash-shahri", F, "The regular monthly repayment on a finance.", "الدفعة الشهرية المنتظمة لسداد التمويل.", ""),
    ("هامش الربح", "Profit rate", "hamish ar-ribh", F, "The cost of Islamic finance expressed as a rate.", "تكلفة التمويل الإسلامي معبرا عنها بنسبة.", ""),
    ("إعادة التمويل", "Refinancing", "i'adat at-tamweel", F, "Replacing an existing finance with a new one.", "استبدال تمويل قائم بتمويل جديد.", ""),
    ("صندوق استثمار عقاري متداول", "REIT", "sunduq istithmar 'aqari mutadawal", F, "A listed fund that owns income-producing property and distributes most of its income.", "صندوق مدرج يملك عقارات مدرة للدخل ويوزع معظم دخله.", ""),
    ("الشركة السعودية لإعادة التمويل العقاري", "Saudi Real Estate Refinance Company", "ash-sharika as-sa'udiyya li-i'adat at-tamweel al-'aqari", F, "A state-owned company buying home loans from lenders to free up capital.", "شركة حكومية تشتري قروض المساكن من الممولين لتوفير السيولة.", ""),
    ("التمويل للبناء الذاتي", "Self-build finance", "at-tamweel lil-bina' adh-dhati", F, "Finance for citizens building a home on their own land.", "تمويل للمواطن الذي يبني مسكنه على أرضه.", ""),
    ("قدرة السداد", "Repayment capacity", "qudrat as-sadad", F, "How much a borrower can repay from income.", "المبلغ الذي يستطيع المقترض سداده من دخله.", "SAMA"),
    ("الضمان العقاري", "Property collateral", "ad-daman al-'aqari", F, "A property pledged to secure a finance.", "عقار مرهون لضمان التمويل.", ""),
    ("دعم الدفعة الأولى", "Down payment support", "da'm ad-daf'a al-ula", F, "State help covering part of the upfront payment.", "دعم حكومي يغطي جزءا من الدفعة المقدمة.", ""),
    ("التمويل على الخريطة", "Off-plan finance", "at-tamweel 'ala al-khareeta", F, "Finance for buying a unit before it is built.", "تمويل لشراء وحدة قبل بنائها.", ""),
    ("الصناديق العقارية", "Real estate funds", "as-sanadiq al-'aqariyya", F, "Pooled investment vehicles holding property.", "أوعية استثمارية جماعية تملك عقارات.", ""),
    ("الطرح العام", "Public offering", "at-tarh al-'amm", F, "Selling shares or fund units to the public.", "بيع أسهم أو وحدات صندوق للجمهور.", ""),
    # professions
    ("مقيم معتمد", "Accredited valuer", "muqayyim mu'tamad", PR, "A licensed professional who values property.", "مهني مرخص يقيّم العقارات.", ""),
    ("مكتب عقار", "Real estate office", "maktab 'aqar", PR, "A licensed agency handling sales and leasing.", "منشأة مرخصة تمارس البيع والتأجير.", ""),
    ("رخصة فال", "FAL licence", "rukhsat fal", PR, "The licence required to practise brokerage and property marketing.", "الرخصة المطلوبة لممارسة الوساطة والتسويق العقاري.", ""),
    ("مسوق عقاري", "Property marketer", "musawwiq 'aqari", PR, "A person who advertises properties for sale or rent.", "شخص يعلن عن العقارات للبيع أو الإيجار.", ""),
    ("مدير أملاك", "Property manager", "mudeer amlak", PR, "A professional running buildings on behalf of owners.", "مهني يدير المباني نيابة عن الملاك.", ""),
    ("مهندس معماري", "Architect", "muhandis mi'mari", PR, "A professional who designs buildings.", "مهني يصمم المباني.", ""),
    ("مقاول", "Contractor", "muqawil", PR, "A company carrying out construction works.", "شركة تنفذ أعمال البناء.", ""),
    ("مساح", "Surveyor", "massah", PR, "A professional who measures land and fixes boundaries.", "مهني يقيس الأراضي ويحدد حدودها.", ""),
    ("مستشار عقاري", "Real estate adviser", "mustashar 'aqari", PR, "An expert giving advice on property investment or development.", "خبير يقدم المشورة في الاستثمار أو التطوير العقاري.", ""),
    ("محكم عقاري", "Property arbitrator", "muhakkim 'aqari", PR, "A person settling property disputes outside court.", "شخص يفصل في النزاعات العقارية خارج المحكمة.", ""),
    ("مدير مشروع", "Project manager", "mudeer mashru'", PR, "A professional coordinating a development from design to handover.", "مهني ينسق التطوير من التصميم حتى التسليم.", ""),
    ("مدير مرافق", "Facility manager", "mudeer marafiq", PR, "A professional maintaining a building's systems and services.", "مهني يتولى صيانة أنظمة المبنى وخدماته.", ""),
    ("مستثمر عقاري", "Property investor", "mustathmir 'aqari", PR, "A person or firm buying property for income or gain.", "شخص أو شركة يشتري العقار للدخل أو الربح.", ""),
    ("مالك", "Owner", "malik", PR, "The person or entity holding title to a property.", "الشخص أو الجهة صاحبة الملكية.", ""),
]

FIELDS = ["id", "term_ar", "term_en", "transliteration", "category",
          "definition_en", "definition_ar", "official_body", "source_url"]


def rows():
    for i, (ar, en, tr, cat, den, dar, body) in enumerate(E, 1):
        yield {
            "id": f"sre-{i:03d}", "term_ar": ar, "term_en": en,
            "transliteration": tr, "category": cat, "definition_en": den,
            "definition_ar": dar, "official_body": body,
            "source_url": BODY_URL.get(body, ""),
        }


def main():
    data = list(rows())
    with open(HERE / "glossary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(data)
    with open(HERE / "glossary.jsonl", "w", encoding="utf-8") as f:
        for r in data:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(data)} entries")


if __name__ == "__main__":
    main()
