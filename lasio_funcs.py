"""مولّد تلقائياً — مكتبة lasio لـ APL.

مكتبة lasio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lasio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LASIO_FUNCS = {
    "لاسيو_أضف_تسجيل_ليفيل": "lasio.add_logging_level",
    "لاسيو_اقرأ": "lasio.read",
    "لاسيو_ديفاولتس_جلب_افتراضي_عناصر": "lasio.defaults.get_default_items",
    "لاسيو_ريدير_ادهوك_تيست_ينكودينج": "lasio.reader.adhoc_test_encoding",
    "لاسيو_ريدير_افتح_ملف": "lasio.reader.open_file",
    "لاسيو_ريدير_افتح_ويث_كوديكس": "lasio.reader.open_with_codecs",
    "لاسيو_ريدير_اقرأ_بيانات_سيكتيون_يتيراتيف_نورمال_ينجين": "lasio.reader.read_data_section_iterative_normal_engine",
    "لاسيو_ريدير_اقرأ_بيانات_سيكتيون_يتيراتيف_نومبي_ينجين": "lasio.reader.read_data_section_iterative_numpy_engine",
    "لاسيو_ريدير_اقرأ_سطر": "lasio.reader.read_line",
    "لاسيو_ريدير_اقرأ_هيدير_سطر": "lasio.reader.read_header_line",
    "لاسيو_ريدير_بارس_هيدير_عناصر_سيكتيون": "lasio.reader.parse_header_items_section",
    "لاسيو_ريدير_تشيك_فور_مسار_وبج": "lasio.reader.check_for_path_obj",
    "لاسيو_ريدير_جد_سيكتيونس_ين_ملف": "lasio.reader.find_sections_in_file",
    "لاسيو_ريدير_جلب_سوبستيتوتيونس": "lasio.reader.get_substitutions",
    "لاسيو_ريدير_جلب_ينكودينج": "lasio.reader.get_encoding",
    "لاسيو_ريدير_ديتيرمين_سيكتيون_نوع": "lasio.reader.determine_section_type",
    "لاسيو_ريدير_ديفين_سطر_سبليتير": "lasio.reader.define_line_splitter",
    "لاسيو_ريدير_سيكتيون_بارسير": "lasio.reader.SectionParser",
    "لاسيو_ريدير_سيكتيون_بارسير_بارامس": "lasio.reader.SectionParser.params",
    "لاسيو_ريدير_سيكتيون_بارسير_ستريب_براكيتس": "lasio.reader.SectionParser.strip_brackets",
    "لاسيو_ريدير_سيكتيون_بارسير_كورفيس": "lasio.reader.SectionParser.curves",
    "لاسيو_ريدير_سيكتيون_بارسير_ميتاداتا": "lasio.reader.SectionParser.metadata",
    "لاسيو_ريدير_سيكتيون_بارسير_نوم": "lasio.reader.SectionParser.num",
    "لاسيو_ريدير_كونفيجور_ميتاداتا_باتيرنس": "lasio.reader.configure_metadata_patterns",
    "لاسيو_ريدير_يدينتيفي_دتيبيس_فروم_بيانات": "lasio.reader.identify_dtypes_from_data",
    "لاسيو_ريدير_ينسبيكت_بيانات_سيكتيون": "lasio.reader.inspect_data_section",
    "لاسيو_كونفيرت_فيرسيون_جلب_كونفيرت_فيرسيون_بارسير": "lasio.convert_version.get_convert_version_parser",
    "لاسيو_كونفيرت_فيرسيون_كونفيرت_فيرسيون": "lasio.convert_version.convert_version",
    "لاسيو_لاس_JSON_ينكودير": "lasio.las.JSONEncoder",
    "لاسيو_لاس_JSON_ينكودير_افتراضي": "lasio.las.JSONEncoder.default",
    "لاسيو_لاس_LAS_ملف": "lasio.las.LASFile",
    "لاسيو_لاس_LAS_ملف_أدرج_كورف": "lasio.las.LASFile.insert_curve",
    "لاسيو_لاس_LAS_ملف_أدرج_كورف_عنصر": "lasio.las.LASFile.insert_curve_item",
    "لاسيو_لاس_LAS_ملف_ألحق_كورف": "lasio.las.LASFile.append_curve",
    "لاسيو_لاس_LAS_ملف_ألحق_كورف_عنصر": "lasio.las.LASFile.append_curve_item",
    "لاسيو_لاس_LAS_ملف_إلى_جسون": "lasio.las.LASFile.to_json",
    "لاسيو_لاس_LAS_ملف_إلى_كسف": "lasio.las.LASFile.to_csv",
    "لاسيو_لاس_LAS_ملف_إلى_يكسيل": "lasio.las.LASFile.to_excel",
    "لاسيو_لاس_LAS_ملف_احذف_كورف": "lasio.las.LASFile.delete_curve",
    "لاسيو_لاس_LAS_ملف_اقرأ": "lasio.las.LASFile.read",
    "لاسيو_لاس_LAS_ملف_اكتب": "lasio.las.LASFile.write",
    "لاسيو_لاس_LAS_ملف_جلب_كورف": "lasio.las.LASFile.get_curve",
    "لاسيو_لاس_LAS_ملف_حدّث_بدء_إيقاف_ستيب": "lasio.las.LASFile.update_start_stop_step",
    "لاسيو_لاس_LAS_ملف_حدّث_كورف": "lasio.las.LASFile.update_curve",
    "لاسيو_لاس_LAS_ملف_حدّث_ونيتس_فروم_فهرس_كورف": "lasio.las.LASFile.update_units_from_index_curve",
    "لاسيو_لاس_LAS_ملف_دف": "lasio.las.LASFile.df",
    "لاسيو_لاس_LAS_ملف_ريبلاك_كورف_عنصر": "lasio.las.LASFile.replace_curve_item",
    "لاسيو_لاس_LAS_ملف_ستاك_كورفيس": "lasio.las.LASFile.stack_curves",
    "لاسيو_لاس_LAS_ملف_ضبط_بيانات": "lasio.las.LASFile.set_data",
    "لاسيو_لاس_LAS_ملف_ضبط_بيانات_فروم_دف": "lasio.las.LASFile.set_data_from_df",
    "لاسيو_لاس_LAS_ملف_طابق_راو_سيكتيون": "lasio.las.LASFile.match_raw_section",
    "لاسيو_لاس_LAS_ملف_عناصر": "lasio.las.LASFile.items",
    "لاسيو_لاس_LAS_ملف_قيم": "lasio.las.LASFile.values",
    "لاسيو_لاس_LAS_ملف_مفاتيح": "lasio.las.LASFile.keys",
    "لاسيو_لاس_LAS_ملف_يتيرفالويس": "lasio.las.LASFile.itervalues",
    "لاسيو_لاس_LAS_ملف_يتيركيس": "lasio.las.LASFile.iterkeys",
    "لاسيو_لاس_LAS_ملف_يتيريتيمس": "lasio.las.LASFile.iteritems",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر": "lasio.las_items.SectionItems",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_أدرج": "lasio.las_items.SectionItems.insert",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_ألحق": "lasio.las_items.SectionItems.append",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_اسيجن_دوبليكات_سوفيكسيس": "lasio.las_items.SectionItems.assign_duplicate_suffixes",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_جلب": "lasio.las_items.SectionItems.get",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_ديكتفيو": "lasio.las_items.SectionItems.dictview",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_ضبط_عنصر": "lasio.las_items.SectionItems.set_item",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_ضبط_عنصر_قيمة": "lasio.las_items.SectionItems.set_item_value",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_عناصر": "lasio.las_items.SectionItems.items",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_قيم": "lasio.las_items.SectionItems.values",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_مفاتيح": "lasio.las_items.SectionItems.keys",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_منيمونيك_كومبار": "lasio.las_items.SectionItems.mnemonic_compare",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_يتيرفالويس": "lasio.las_items.SectionItems.itervalues",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_يتيركيس": "lasio.las_items.SectionItems.iterkeys",
    "لاسيو_لاس_عناصر_سيكتيون_عناصر_يتيريتيمس": "lasio.las_items.SectionItems.iteritems",
    "لاسيو_لاس_عناصر_كورف_عنصر": "lasio.las_items.CurveItem",
    "لاسيو_لاس_عناصر_هيدير_عنصر": "lasio.las_items.HeaderItem",
    "لاسيو_لاس_عناصر_هيدير_عنصر_ضبط_سيسيون_منيمونيك_فقط": "lasio.las_items.HeaderItem.set_session_mnemonic_only",
    "لاسيو_لاس_فيرسيون_فيرسيون": "lasio.las_version.version",
    "لاسيو_لاس_لاس": "lasio.las.Las",
    "لاسيو_وريتير_اكتب": "lasio.writer.write",
    "لاسيو_وريتير_جلب_سيكتيون_وردير_فونكتيون": "lasio.writer.get_section_order_function",
    "لاسيو_وريتير_جلب_سيكتيون_ويدثس": "lasio.writer.get_section_widths",
    "لاسيو_وريتير_جلب_فورماتير_فونكتيون": "lasio.writer.get_formatter_function",
    "لاسيو_وريتير_ستاندارديز_قيمة": "lasio.writer.standardize_value",
    "لاسيو_يكسامبليس_افتح": "lasio.examples.open",
    "لاسيو_يكسامبليس_افتح_جيثوب_يكسامبل": "lasio.examples.open_github_example",
    "لاسيو_يكسامبليس_افتح_لوكال_يكسامبل": "lasio.examples.open_local_example",
    "لاسيو_يكسامبليس_جلب_لوكال_يكسامبليس_مسار": "lasio.examples.get_local_examples_path",
    "لاسيو_يكسيبتيونس_LAS_بيانات_خطأ": "lasio.exceptions.LASDataError",
    "لاسيو_يكسيبتيونس_LAS_هيدير_خطأ": "lasio.exceptions.LASHeaderError",
    "لاسيو_يكسيبتيونس_LAS_ونكنون_ونيت_خطأ": "lasio.exceptions.LASUnknownUnitError",
}

LASIO_CONSTS = {
}

IMPORT_MODULES = ['lasio', 'lasio.convert_version', 'lasio.defaults', 'lasio.examples', 'lasio.exceptions', 'lasio.las', 'lasio.las_items', 'lasio.las_version', 'lasio.reader', 'lasio.writer']
IMPORT_CHECK = r"(?<![\w.])(?:lasio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LASIO_HELP = [
    "# lasio - مكتبة lasio للغة APL",
]

_LASIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lasio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LASIO_CONSTS:
        return LASIO_CONSTS[word]
    if word in LASIO_FUNCS:
        return LASIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LASIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LASIO_TOKEN.sub(_lasio_replace, text)
