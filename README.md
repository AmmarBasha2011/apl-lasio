# مكتبة lasio للغة APL

مكتبة lasio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lasio`.

## التثبيت

```
عمار مكتبة تحميل lasio
```

أو من داخل مشروعك:

```apl
استورد lasio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lasio`، فلازم تكون متسطبة:

```
pip install lasio
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لاسيو_أضف_تسجيل_ليفيل` | `lasio.add_logging_level` | دالة |
| `لاسيو_اقرأ` | `lasio.read` | دالة |
| `لاسيو_ديفاولتس_جلب_افتراضي_عناصر` | `lasio.defaults.get_default_items` | دالة |
| `لاسيو_ريدير_ادهوك_تيست_ينكودينج` | `lasio.reader.adhoc_test_encoding` | دالة |
| `لاسيو_ريدير_افتح_ملف` | `lasio.reader.open_file` | دالة |
| `لاسيو_ريدير_افتح_ويث_كوديكس` | `lasio.reader.open_with_codecs` | دالة |
| `لاسيو_ريدير_اقرأ_بيانات_سيكتيون_يتيراتيف_نورمال_ينجين` | `lasio.reader.read_data_section_iterative_normal_engine` | دالة |
| `لاسيو_ريدير_اقرأ_بيانات_سيكتيون_يتيراتيف_نومبي_ينجين` | `lasio.reader.read_data_section_iterative_numpy_engine` | دالة |
| `لاسيو_ريدير_اقرأ_سطر` | `lasio.reader.read_line` | دالة |
| `لاسيو_ريدير_اقرأ_هيدير_سطر` | `lasio.reader.read_header_line` | دالة |
| `لاسيو_ريدير_بارس_هيدير_عناصر_سيكتيون` | `lasio.reader.parse_header_items_section` | دالة |
| `لاسيو_ريدير_تشيك_فور_مسار_وبج` | `lasio.reader.check_for_path_obj` | دالة |
| `لاسيو_ريدير_جد_سيكتيونس_ين_ملف` | `lasio.reader.find_sections_in_file` | دالة |
| `لاسيو_ريدير_جلب_سوبستيتوتيونس` | `lasio.reader.get_substitutions` | دالة |
| `لاسيو_ريدير_جلب_ينكودينج` | `lasio.reader.get_encoding` | دالة |
| `لاسيو_ريدير_ديتيرمين_سيكتيون_نوع` | `lasio.reader.determine_section_type` | دالة |
| `لاسيو_ريدير_ديفين_سطر_سبليتير` | `lasio.reader.define_line_splitter` | دالة |
| `لاسيو_ريدير_سيكتيون_بارسير` | `lasio.reader.SectionParser` | دالة |
| `لاسيو_ريدير_سيكتيون_بارسير_بارامس` | `lasio.reader.SectionParser.params` | دالة |
| `لاسيو_ريدير_سيكتيون_بارسير_ستريب_براكيتس` | `lasio.reader.SectionParser.strip_brackets` | دالة |
| `لاسيو_ريدير_سيكتيون_بارسير_كورفيس` | `lasio.reader.SectionParser.curves` | دالة |
| `لاسيو_ريدير_سيكتيون_بارسير_ميتاداتا` | `lasio.reader.SectionParser.metadata` | دالة |
| `لاسيو_ريدير_سيكتيون_بارسير_نوم` | `lasio.reader.SectionParser.num` | دالة |
| `لاسيو_ريدير_كونفيجور_ميتاداتا_باتيرنس` | `lasio.reader.configure_metadata_patterns` | دالة |
| `لاسيو_ريدير_يدينتيفي_دتيبيس_فروم_بيانات` | `lasio.reader.identify_dtypes_from_data` | دالة |
| `لاسيو_ريدير_ينسبيكت_بيانات_سيكتيون` | `lasio.reader.inspect_data_section` | دالة |
| `لاسيو_كونفيرت_فيرسيون_جلب_كونفيرت_فيرسيون_بارسير` | `lasio.convert_version.get_convert_version_parser` | دالة |
| `لاسيو_كونفيرت_فيرسيون_كونفيرت_فيرسيون` | `lasio.convert_version.convert_version` | دالة |
| `لاسيو_لاس_JSON_ينكودير` | `lasio.las.JSONEncoder` | دالة |
| `لاسيو_لاس_JSON_ينكودير_افتراضي` | `lasio.las.JSONEncoder.default` | دالة |
| `لاسيو_لاس_LAS_ملف` | `lasio.las.LASFile` | دالة |
| `لاسيو_لاس_LAS_ملف_أدرج_كورف` | `lasio.las.LASFile.insert_curve` | دالة |
| `لاسيو_لاس_LAS_ملف_أدرج_كورف_عنصر` | `lasio.las.LASFile.insert_curve_item` | دالة |
| `لاسيو_لاس_LAS_ملف_ألحق_كورف` | `lasio.las.LASFile.append_curve` | دالة |
| `لاسيو_لاس_LAS_ملف_ألحق_كورف_عنصر` | `lasio.las.LASFile.append_curve_item` | دالة |
| `لاسيو_لاس_LAS_ملف_إلى_جسون` | `lasio.las.LASFile.to_json` | دالة |
| `لاسيو_لاس_LAS_ملف_إلى_كسف` | `lasio.las.LASFile.to_csv` | دالة |
| `لاسيو_لاس_LAS_ملف_إلى_يكسيل` | `lasio.las.LASFile.to_excel` | دالة |
| `لاسيو_لاس_LAS_ملف_احذف_كورف` | `lasio.las.LASFile.delete_curve` | دالة |
| `لاسيو_لاس_LAS_ملف_اقرأ` | `lasio.las.LASFile.read` | دالة |
| `لاسيو_لاس_LAS_ملف_اكتب` | `lasio.las.LASFile.write` | دالة |
| `لاسيو_لاس_LAS_ملف_جلب_كورف` | `lasio.las.LASFile.get_curve` | دالة |
| `لاسيو_لاس_LAS_ملف_حدّث_بدء_إيقاف_ستيب` | `lasio.las.LASFile.update_start_stop_step` | دالة |
| `لاسيو_لاس_LAS_ملف_حدّث_كورف` | `lasio.las.LASFile.update_curve` | دالة |
| `لاسيو_لاس_LAS_ملف_حدّث_ونيتس_فروم_فهرس_كورف` | `lasio.las.LASFile.update_units_from_index_curve` | دالة |
| `لاسيو_لاس_LAS_ملف_دف` | `lasio.las.LASFile.df` | دالة |
| `لاسيو_لاس_LAS_ملف_ريبلاك_كورف_عنصر` | `lasio.las.LASFile.replace_curve_item` | دالة |
| `لاسيو_لاس_LAS_ملف_ستاك_كورفيس` | `lasio.las.LASFile.stack_curves` | دالة |
| `لاسيو_لاس_LAS_ملف_ضبط_بيانات` | `lasio.las.LASFile.set_data` | دالة |
| `لاسيو_لاس_LAS_ملف_ضبط_بيانات_فروم_دف` | `lasio.las.LASFile.set_data_from_df` | دالة |
| `لاسيو_لاس_LAS_ملف_طابق_راو_سيكتيون` | `lasio.las.LASFile.match_raw_section` | دالة |
| `لاسيو_لاس_LAS_ملف_عناصر` | `lasio.las.LASFile.items` | دالة |
| `لاسيو_لاس_LAS_ملف_قيم` | `lasio.las.LASFile.values` | دالة |
| `لاسيو_لاس_LAS_ملف_مفاتيح` | `lasio.las.LASFile.keys` | دالة |
| `لاسيو_لاس_LAS_ملف_يتيرفالويس` | `lasio.las.LASFile.itervalues` | دالة |
| `لاسيو_لاس_LAS_ملف_يتيركيس` | `lasio.las.LASFile.iterkeys` | دالة |
| `لاسيو_لاس_LAS_ملف_يتيريتيمس` | `lasio.las.LASFile.iteritems` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر` | `lasio.las_items.SectionItems` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_أدرج` | `lasio.las_items.SectionItems.insert` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_ألحق` | `lasio.las_items.SectionItems.append` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_اسيجن_دوبليكات_سوفيكسيس` | `lasio.las_items.SectionItems.assign_duplicate_suffixes` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_جلب` | `lasio.las_items.SectionItems.get` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_ديكتفيو` | `lasio.las_items.SectionItems.dictview` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_ضبط_عنصر` | `lasio.las_items.SectionItems.set_item` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_ضبط_عنصر_قيمة` | `lasio.las_items.SectionItems.set_item_value` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_عناصر` | `lasio.las_items.SectionItems.items` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_قيم` | `lasio.las_items.SectionItems.values` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_مفاتيح` | `lasio.las_items.SectionItems.keys` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_منيمونيك_كومبار` | `lasio.las_items.SectionItems.mnemonic_compare` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_يتيرفالويس` | `lasio.las_items.SectionItems.itervalues` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_يتيركيس` | `lasio.las_items.SectionItems.iterkeys` | دالة |
| `لاسيو_لاس_عناصر_سيكتيون_عناصر_يتيريتيمس` | `lasio.las_items.SectionItems.iteritems` | دالة |
| `لاسيو_لاس_عناصر_كورف_عنصر` | `lasio.las_items.CurveItem` | دالة |
| `لاسيو_لاس_عناصر_هيدير_عنصر` | `lasio.las_items.HeaderItem` | دالة |
| `لاسيو_لاس_عناصر_هيدير_عنصر_ضبط_سيسيون_منيمونيك_فقط` | `lasio.las_items.HeaderItem.set_session_mnemonic_only` | دالة |
| `لاسيو_لاس_فيرسيون_فيرسيون` | `lasio.las_version.version` | دالة |
| `لاسيو_لاس_لاس` | `lasio.las.Las` | دالة |
| `لاسيو_وريتير_اكتب` | `lasio.writer.write` | دالة |
| `لاسيو_وريتير_جلب_سيكتيون_وردير_فونكتيون` | `lasio.writer.get_section_order_function` | دالة |
| `لاسيو_وريتير_جلب_سيكتيون_ويدثس` | `lasio.writer.get_section_widths` | دالة |
| `لاسيو_وريتير_جلب_فورماتير_فونكتيون` | `lasio.writer.get_formatter_function` | دالة |
| `لاسيو_وريتير_ستاندارديز_قيمة` | `lasio.writer.standardize_value` | دالة |
| `لاسيو_يكسامبليس_افتح` | `lasio.examples.open` | دالة |
| `لاسيو_يكسامبليس_افتح_جيثوب_يكسامبل` | `lasio.examples.open_github_example` | دالة |
| `لاسيو_يكسامبليس_افتح_لوكال_يكسامبل` | `lasio.examples.open_local_example` | دالة |
| `لاسيو_يكسامبليس_جلب_لوكال_يكسامبليس_مسار` | `lasio.examples.get_local_examples_path` | دالة |
| `لاسيو_يكسيبتيونس_LAS_بيانات_خطأ` | `lasio.exceptions.LASDataError` | دالة |
| `لاسيو_يكسيبتيونس_LAS_هيدير_خطأ` | `lasio.exceptions.LASHeaderError` | دالة |
| `لاسيو_يكسيبتيونس_LAS_ونكنون_ونيت_خطأ` | `lasio.exceptions.LASUnknownUnitError` | دالة |
