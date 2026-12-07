"""مولّد تلقائياً — مكتبة suntimes لـ APL.

مكتبة suntimes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية suntimes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUNTIMES_FUNCS = {
    "سونتيميس_سونتيميس_أيام_سنة": "suntimes.suntimes.days_year",
    "سونتيميس_سونتيميس_ثوانٍ_إلى_هم": "suntimes.suntimes.seconds_to_hhmm",
    "سونتيميس_سونتيميس_راوند_فراكتيون_يوم_إلى_HM": "suntimes.suntimes.round_fractionDay_toHM",
    "سونتيميس_سونتيميس_راوند_وقت": "suntimes.suntimes.roundTime",
    "سونتيميس_سونتيميس_سون_تيميس": "suntimes.suntimes.SunTimes",
    "سونتيميس_سونتيميس_سون_تيميس_J_ريس_ضبط_جريج": "suntimes.suntimes.SunTimes.J_rise_set_greg",
    "سونتيميس_سونتيميس_سون_تيميس_جلب_وميجا_0": "suntimes.suntimes.SunTimes.getOmega0",
    "سونتيميس_سونتيميس_سون_تيميس_دوراتيونتوبل": "suntimes.suntimes.SunTimes.durationtuple",
    "سونتيميس_سونتيميس_سون_تيميس_دوراتيونديلتا": "suntimes.suntimes.SunTimes.durationdelta",
    "سونتيميس_سونتيميس_سون_تيميس_دوراتيونفيربوس": "suntimes.suntimes.SunTimes.durationverbose",
    "سونتيميس_سونتيميس_سون_تيميس_ديكليناتيون_سون": "suntimes.suntimes.SunTimes.declination_sun",
    "سونتيميس_سونتيميس_سون_تيميس_ريسيلوكال": "suntimes.suntimes.SunTimes.riselocal",
    "سونتيميس_سونتيميس_سون_تيميس_ريسيوتك": "suntimes.suntimes.SunTimes.riseutc",
    "سونتيميس_سونتيميس_سون_تيميس_ريسيوهير": "suntimes.suntimes.SunTimes.risewhere",
    "سونتيميس_سونتيميس_سون_تيميس_ساعة_انجل": "suntimes.suntimes.SunTimes.hour_angle",
    "سونتيميس_سونتيميس_سون_تيميس_سولار_ترانسيت": "suntimes.suntimes.SunTimes.solar_transit",
    "سونتيميس_سونتيميس_سون_تيميس_سولار_متوسط_انومالي": "suntimes.suntimes.SunTimes.solar_mean_anomaly",
    "سونتيميس_سونتيميس_سون_تيميس_سيتلوكال": "suntimes.suntimes.SunTimes.setlocal",
    "سونتيميس_سونتيميس_سون_تيميس_سيتوتك": "suntimes.suntimes.SunTimes.setutc",
    "سونتيميس_سونتيميس_سون_تيميس_سيتوهير": "suntimes.suntimes.SunTimes.setwhere",
    "سونتيميس_سونتيميس_سون_تيميس_متوسط_سولار_نون": "suntimes.suntimes.SunTimes.mean_solar_noon",
    "سونتيميس_سونتيميس_سون_تيميس_مريس": "suntimes.suntimes.SunTimes.mrise",
    "سونتيميس_سونتيميس_سون_تيميس_مسيت": "suntimes.suntimes.SunTimes.mset",
    "سونتيميس_سونتيميس_سون_تيميس_هريس": "suntimes.suntimes.SunTimes.hrise",
    "سونتيميس_سونتيميس_سون_تيميس_هسيت": "suntimes.suntimes.SunTimes.hset",
    "سونتيميس_سونتيميس_سون_تيميس_يكليبتيك_لونجيتود": "suntimes.suntimes.SunTimes.ecliptic_longitude",
    "سونتيميس_سونتيميس_سون_تيميس_يكواتيون_سينتير": "suntimes.suntimes.SunTimes.equation_center",
    "سونتيميس_سونتيميس_سون_فيليس": "suntimes.suntimes.SunFiles",
    "سونتيميس_سونتيميس_سون_فيليس_PDPN_داتيس": "suntimes.suntimes.SunFiles.PDPN_dates",
    "سونتيميس_سونتيميس_سون_فيليس_PDPN_طول": "suntimes.suntimes.SunFiles.PDPN_length",
    "سونتيميس_سونتيميس_سون_فيليس_جلب_جسون": "suntimes.suntimes.SunFiles.get_json",
    "سونتيميس_سونتيميس_سون_فيليس_جلب_كسف": "suntimes.suntimes.SunFiles.get_csv",
    "سونتيميس_سونتيميس_سون_فيليس_دوراتيون_أيام_سنة": "suntimes.suntimes.SunFiles.duration_days_year",
    "سونتيميس_سونتيميس_سون_فيليس_ريجيستير_جسون": "suntimes.suntimes.SunFiles.register_json",
    "سونتيميس_سونتيميس_سون_فيليس_ريجيستير_كسف": "suntimes.suntimes.SunFiles.register_csv",
    "سونتيميس_سونتيميس_سون_فيليس_ريس_أيام_سنة_فراكتيون_وتك": "suntimes.suntimes.SunFiles.rise_days_year_fraction_utc",
    "سونتيميس_سونتيميس_سون_فيليس_ريس_أيام_سنة_لوكال": "suntimes.suntimes.SunFiles.rise_days_year_local",
    "سونتيميس_سونتيميس_سون_فيليس_ريس_أيام_سنة_وتك": "suntimes.suntimes.SunFiles.rise_days_year_utc",
    "سونتيميس_سونتيميس_سون_فيليس_ريس_أيام_سنة_يلسيوهير": "suntimes.suntimes.SunFiles.rise_days_year_elsewhere",
    "سونتيميس_سونتيميس_سون_فيليس_ضبط_أيام_سنة_فراكتيون_وتك": "suntimes.suntimes.SunFiles.set_days_year_fraction_utc",
    "سونتيميس_سونتيميس_سون_فيليس_ضبط_أيام_سنة_لوكال": "suntimes.suntimes.SunFiles.set_days_year_local",
    "سونتيميس_سونتيميس_سون_فيليس_ضبط_أيام_سنة_وتك": "suntimes.suntimes.SunFiles.set_days_year_utc",
    "سونتيميس_سونتيميس_سون_فيليس_ضبط_أيام_سنة_يلسيوهير": "suntimes.suntimes.SunFiles.set_days_year_elsewhere",
    "سونتيميس_سونتيميس_طول_سنة": "suntimes.suntimes.len_year",
    "سونتيميس_سونتيميس_طول_شهر": "suntimes.suntimes.length_month",
    "سونتيميس_سونتيميس_فراكتيون_يوم_إلى_همس": "suntimes.suntimes.fraction_day_to_hms",
    "سونتيميس_سونتيميس_هل_ليب_سنة": "suntimes.suntimes.is_leap_year",
    "سونتيميس_سونتيميس_همس_إلى_فراكتيون_يوم": "suntimes.suntimes.hms_to_fraction_day",
}

SUNTIMES_CONSTS = {
    "سونتيميس_سونتيميس_MEAN_M0": "suntimes.suntimes.MEAN_M0",
    "سونتيميس_سونتيميس_MEAN_M1": "suntimes.suntimes.MEAN_M1",
    "سونتيميس_سونتيميس_TIME_0": "suntimes.suntimes.TIME_0",
    "سونتيميس_سونتيميس_TIME_1": "suntimes.suntimes.TIME_1",
    "سونتيميس_سونتيميس_بيريهيليون_ارجومينت": "suntimes.suntimes.PERIHELION_ARGUMENT",
    "سونتيميس_سونتيميس_جوليان_DAYS_2000": "suntimes.suntimes.JULIAN_DAYS_2000",
    "سونتيميس_سونتيميس_جوليان_DAYS_LEAP": "suntimes.suntimes.JULIAN_DAYS_LEAP",
    "سونتيميس_سونتيميس_سينتير_C0": "suntimes.suntimes.CENTER_C0",
    "سونتيميس_سونتيميس_سينتير_C1": "suntimes.suntimes.CENTER_C1",
    "سونتيميس_سونتيميس_سينتير_C2": "suntimes.suntimes.CENTER_C2",
    "سونتيميس_سونتيميس_كوريكتيون_ريفراكتيون": "suntimes.suntimes.CORRECTION_REFRACTION",
    "سونتيميس_سونتيميس_كوريكتيون_يليفاتيون": "suntimes.suntimes.CORRECTION_ELEVATION",
    "سونتيميس_سونتيميس_وبليكويتي": "suntimes.suntimes.OBLIQUITY",
}

IMPORT_MODULES = ['suntimes', 'suntimes.suntimes']
IMPORT_CHECK = r"(?<![\w.])(?:suntimes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUNTIMES_HELP = [
    "# suntimes - مكتبة suntimes للغة APL",
]

_SUNTIMES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _suntimes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUNTIMES_CONSTS:
        return SUNTIMES_CONSTS[word]
    if word in SUNTIMES_FUNCS:
        return SUNTIMES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUNTIMES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUNTIMES_TOKEN.sub(_suntimes_replace, text)
