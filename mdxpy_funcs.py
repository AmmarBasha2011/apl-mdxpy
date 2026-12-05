"""مولّد تلقائياً — مكتبة mdxpy لـ APL.

مكتبة mdxpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdxpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDXPY_FUNCS = {
    "مدكسبي_مدكس_آخر_تشيلد_هيرارتشي_ضبط": "mdxpy.mdx.LastChildHierarchySet",
    "مدكسبي_مدكس_آخر_تشيلد_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.LastChildHierarchySet.to_mdx",
    "مدكسبي_مدكس_أول_تشيلد_هيرارتشي_ضبط": "mdxpy.mdx.FirstChildHierarchySet",
    "مدكسبي_مدكس_أول_تشيلد_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.FirstChildHierarchySet.to_mdx",
    "مدكسبي_مدكس_اتحاد_هيرارتشي_ضبط": "mdxpy.mdx.UnionHierarchySet",
    "مدكسبي_مدكس_اتحاد_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.UnionHierarchySet.to_mdx",
    "مدكسبي_مدكس_افتراضي_ميمبير_هيرارتشي_ضبط": "mdxpy.mdx.DefaultMemberHierarchySet",
    "مدكسبي_مدكس_افتراضي_ميمبير_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.DefaultMemberHierarchySet.to_mdx",
    "مدكسبي_مدكس_انسيستور_هيرارتشي_ضبط": "mdxpy.mdx.AncestorHierarchySet",
    "مدكسبي_مدكس_انسيستور_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.AncestorHierarchySet.to_mdx",
    "مدكسبي_مدكس_انسيستورس_هيرارتشي_ضبط": "mdxpy.mdx.AncestorsHierarchySet",
    "مدكسبي_مدكس_انسيستورس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.AncestorsHierarchySet.to_mdx",
    "مدكسبي_مدكس_بارينت_هيرارتشي_ضبط": "mdxpy.mdx.ParentHierarchySet",
    "مدكسبي_مدكس_بارينت_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.ParentHierarchySet.to_mdx",
    "مدكسبي_مدكس_بوتوم_عدد_هيرارتشي_ضبط": "mdxpy.mdx.BottomCountHierarchySet",
    "مدكسبي_مدكس_بوتوم_عدد_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.BottomCountHierarchySet.to_mdx",
    "مدكسبي_مدكس_تشيلدرين_هيرارتشي_ضبط": "mdxpy.mdx.ChildrenHierarchySet",
    "مدكسبي_مدكس_تشيلدرين_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.ChildrenHierarchySet.to_mdx",
    "مدكسبي_مدكس_تم_1_دريل_دون_ميمبير_ضبط": "mdxpy.mdx.Tm1DrillDownMemberSet",
    "مدكسبي_مدكس_تم_1_دريل_دون_ميمبير_ضبط_إلى_مدكس": "mdxpy.mdx.Tm1DrillDownMemberSet.to_mdx",
    "مدكسبي_مدكس_تم_1_رتّب_هيرارتشي_ضبط": "mdxpy.mdx.Tm1SortHierarchySet",
    "مدكسبي_مدكس_تم_1_رتّب_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.Tm1SortHierarchySet.to_mdx",
    "مدكسبي_مدكس_تم_1_سوبسيت_إلى_ضبط_هيرارتشي_ضبط": "mdxpy.mdx.Tm1SubsetToSetHierarchySet",
    "مدكسبي_مدكس_تم_1_سوبسيت_إلى_ضبط_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.Tm1SubsetToSetHierarchySet.to_mdx",
    "مدكسبي_مدكس_تم_1_سوبسيت_كل_هيرارتشي_ضبط": "mdxpy.mdx.Tm1SubsetAllHierarchySet",
    "مدكسبي_مدكس_تم_1_سوبسيت_كل_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.Tm1SubsetAllHierarchySet.to_mdx",
    "مدكسبي_مدكس_تم_1_صفّي_حسب_باتيرن": "mdxpy.mdx.Tm1FilterByPattern",
    "مدكسبي_مدكس_تم_1_صفّي_حسب_باتيرن_إلى_مدكس": "mdxpy.mdx.Tm1FilterByPattern.to_mdx",
    "مدكسبي_مدكس_تم_1_صفّي_حسب_ليفيل_هيرارتشي_ضبط": "mdxpy.mdx.Tm1FilterByLevelHierarchySet",
    "مدكسبي_مدكس_تم_1_صفّي_حسب_ليفيل_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.Tm1FilterByLevelHierarchySet.to_mdx",
    "مدكسبي_مدكس_تم_1_صفّي_حسب_يليمينت_نوع_هيرارتشي_ضبط": "mdxpy.mdx.Tm1FilterByElementTypeHierarchySet",
    "مدكسبي_مدكس_تم_1_صفّي_حسب_يليمينت_نوع_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.Tm1FilterByElementTypeHierarchySet.to_mdx",
    "مدكسبي_مدكس_توب_عدد_هيرارتشي_ضبط": "mdxpy.mdx.TopCountHierarchySet",
    "مدكسبي_مدكس_توب_عدد_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.TopCountHierarchySet.to_mdx",
    "مدكسبي_مدكس_توبليس_ضبط": "mdxpy.mdx.TuplesSet",
    "مدكسبي_مدكس_توبليس_ضبط_إلى_مدكس": "mdxpy.mdx.TuplesSet.to_mdx",
    "مدكسبي_مدكس_جينيرات_اتريبوت_إلى_ميمبير_ضبط": "mdxpy.mdx.GenerateAttributeToMemberSet",
    "مدكسبي_مدكس_جينيرات_اتريبوت_إلى_ميمبير_ضبط_إلى_مدكس": "mdxpy.mdx.GenerateAttributeToMemberSet.to_mdx",
    "مدكسبي_مدكس_دريل_دون_ليفيل_هيرارتشي_ضبط": "mdxpy.mdx.DrillDownLevelHierarchySet",
    "مدكسبي_مدكس_دريل_دون_ليفيل_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.DrillDownLevelHierarchySet.to_mdx",
    "مدكسبي_مدكس_ديسك_علم": "mdxpy.mdx.DescFlag",
    "مدكسبي_مدكس_ديسيندانتس_هيرارتشي_ضبط": "mdxpy.mdx.DescendantsHierarchySet",
    "مدكسبي_مدكس_ديسيندانتس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.DescendantsHierarchySet.to_mdx",
    "مدكسبي_مدكس_ديمينسيون_بروبيرتي": "mdxpy.mdx.DimensionProperty",
    "مدكسبي_مدكس_ديمينسيون_بروبيرتي_فروم_فريد_اسم": "mdxpy.mdx.DimensionProperty.from_unique_name",
    "مدكسبي_مدكس_ديمينسيون_بروبيرتي_من": "mdxpy.mdx.DimensionProperty.of",
    "مدكسبي_مدكس_ذيل_هيرارتشي_ضبط": "mdxpy.mdx.TailHierarchySet",
    "مدكسبي_مدكس_ذيل_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.TailHierarchySet.to_mdx",
    "مدكسبي_مدكس_رأس_هيرارتشي_ضبط": "mdxpy.mdx.HeadHierarchySet",
    "مدكسبي_مدكس_رأس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.HeadHierarchySet.to_mdx",
    "مدكسبي_مدكس_سوبسيت_هيرارتشي_ضبط": "mdxpy.mdx.SubsetHierarchySet",
    "مدكسبي_مدكس_سوبسيت_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.SubsetHierarchySet.to_mdx",
    "مدكسبي_مدكس_صفّي_حسب_اتريبوت_هيرارتشي_ضبط": "mdxpy.mdx.FilterByAttributeHierarchySet",
    "مدكسبي_مدكس_صفّي_حسب_اتريبوت_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.FilterByAttributeHierarchySet.to_mdx",
    "مدكسبي_مدكس_صفّي_حسب_سيل_قيمة_هيرارتشي_ضبط": "mdxpy.mdx.FilterByCellValueHierarchySet",
    "مدكسبي_مدكس_صفّي_حسب_سيل_قيمة_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.FilterByCellValueHierarchySet.to_mdx",
    "مدكسبي_مدكس_صفّي_حسب_ينستر": "mdxpy.mdx.FilterByInstr",
    "مدكسبي_مدكس_صفّي_حسب_ينستر_إلى_مدكس": "mdxpy.mdx.FilterByInstr.to_mdx",
    "مدكسبي_مدكس_كالكولاتيد_ميمبير": "mdxpy.mdx.CalculatedMember",
    "مدكسبي_مدكس_كالكولاتيد_ميمبير_إلى_مدكس": "mdxpy.mdx.CalculatedMember.to_mdx",
    "مدكسبي_مدكس_كالكولاتيد_ميمبير_افج": "mdxpy.mdx.CalculatedMember.avg",
    "مدكسبي_مدكس_كالكولاتيد_ميمبير_لوكوب": "mdxpy.mdx.CalculatedMember.lookup",
    "مدكسبي_مدكس_كالكولاتيد_ميمبير_لوكوب_اتريبوت": "mdxpy.mdx.CalculatedMember.lookup_attribute",
    "مدكسبي_مدكس_كالكولاتيد_ميمبير_مجموع": "mdxpy.mdx.CalculatedMember.sum",
    "مدكسبي_مدكس_كروس_اربط_مدكس_ضبط": "mdxpy.mdx.CrossJoinMdxSet",
    "مدكسبي_مدكس_كروس_اربط_مدكس_ضبط_إلى_مدكس": "mdxpy.mdx.CrossJoinMdxSet.to_mdx",
    "مدكسبي_مدكس_كل_C_يليمينتس_هيرارتشي_ضبط": "mdxpy.mdx.AllCElementsHierarchySet",
    "مدكسبي_مدكس_كل_C_يليمينتس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.AllCElementsHierarchySet.to_mdx",
    "مدكسبي_مدكس_كل_ليف_يليمينتس_هيرارتشي_ضبط": "mdxpy.mdx.AllLeafElementsHierarchySet",
    "مدكسبي_مدكس_كل_ليف_يليمينتس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.AllLeafElementsHierarchySet.to_mdx",
    "مدكسبي_مدكس_كل_ميمبيرس_هيرارتشي_ضبط": "mdxpy.mdx.AllMembersHierarchySet",
    "مدكسبي_مدكس_كل_ميمبيرس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.AllMembersHierarchySet.to_mdx",
    "مدكسبي_مدكس_ليفيل_اسم_يكسبريسيون": "mdxpy.mdx.LevelNameExpression",
    "مدكسبي_مدكس_ليفيل_اسم_يكسبريسيون_إلى_مدكس": "mdxpy.mdx.LevelNameExpression.to_mdx",
    "مدكسبي_مدكس_ليفيل_رقم_يكسبريسيون": "mdxpy.mdx.LevelNumberExpression",
    "مدكسبي_مدكس_ليفيل_رقم_يكسبريسيون_إلى_مدكس": "mdxpy.mdx.LevelNumberExpression.to_mdx",
    "مدكسبي_مدكس_مدكس_اكسيس": "mdxpy.mdx.MdxAxis",
    "مدكسبي_مدكس_مدكس_اكسيس_أضف_صف": "mdxpy.mdx.MdxAxis.add_tuple",
    "مدكسبي_مدكس_مدكس_اكسيس_أضف_ضبط": "mdxpy.mdx.MdxAxis.add_set",
    "مدكسبي_مدكس_مدكس_اكسيس_إلى_مدكس": "mdxpy.mdx.MdxAxis.to_mdx",
    "مدكسبي_مدكس_مدكس_اكسيس_توبليس_إلى_مدكس": "mdxpy.mdx.MdxAxis.tuples_to_mdx",
    "مدكسبي_مدكس_مدكس_اكسيس_ديم_سيتس_إلى_مدكس": "mdxpy.mdx.MdxAxis.dim_sets_to_mdx",
    "مدكسبي_مدكس_مدكس_اكسيس_ضبط_نون_يمبتي": "mdxpy.mdx.MdxAxis.set_non_empty",
    "مدكسبي_مدكس_مدكس_اكسيس_هل_يمبتي": "mdxpy.mdx.MdxAxis.is_empty",
    "مدكسبي_مدكس_مدكس_اكسيس_يمبتي": "mdxpy.mdx.MdxAxis.empty",
    "مدكسبي_مدكس_مدكس_بروبيرتيس_صف": "mdxpy.mdx.MdxPropertiesTuple",
    "مدكسبي_مدكس_مدكس_بروبيرتيس_صف_أضف_ميمبير": "mdxpy.mdx.MdxPropertiesTuple.add_member",
    "مدكسبي_مدكس_مدكس_بروبيرتيس_صف_إلى_مدكس": "mdxpy.mdx.MdxPropertiesTuple.to_mdx",
    "مدكسبي_مدكس_مدكس_بروبيرتيس_صف_من": "mdxpy.mdx.MdxPropertiesTuple.of",
    "مدكسبي_مدكس_مدكس_بروبيرتيس_صف_هل_يمبتي": "mdxpy.mdx.MdxPropertiesTuple.is_empty",
    "مدكسبي_مدكس_مدكس_بروبيرتيس_صف_يمبتي": "mdxpy.mdx.MdxPropertiesTuple.empty",
    "مدكسبي_مدكس_مدكس_بويلدير": "mdxpy.mdx.MdxBuilder",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_بروبيرتيس": "mdxpy.mdx.MdxBuilder.add_properties",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_بروبيرتيس_إلى_رو_اكسيس": "mdxpy.mdx.MdxBuilder.add_properties_to_row_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_بروبيرتيس_إلى_كولومن_اكسيس": "mdxpy.mdx.MdxBuilder.add_properties_to_column_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ضبط_إلى_اكسيس": "mdxpy.mdx.MdxBuilder.add_set_to_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ضبط_إلى_رو_اكسيس": "mdxpy.mdx.MdxBuilder.add_set_to_row_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ضبط_إلى_كولومن_اكسيس": "mdxpy.mdx.MdxBuilder.add_set_to_column_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ميمبير_إلى_بروبيرتيس": "mdxpy.mdx.MdxBuilder.add_member_to_properties",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ميمبير_إلى_وهير": "mdxpy.mdx.MdxBuilder.add_member_to_where",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ميمبير_صف_إلى_اكسيس": "mdxpy.mdx.MdxBuilder.add_member_tuple_to_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ميمبير_صف_إلى_روس": "mdxpy.mdx.MdxBuilder.add_member_tuple_to_rows",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_ميمبير_صف_إلى_كولومنس": "mdxpy.mdx.MdxBuilder.add_member_tuple_to_columns",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_هيرارتشي_ضبط_إلى_اكسيس": "mdxpy.mdx.MdxBuilder.add_hierarchy_set_to_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_هيرارتشي_ضبط_إلى_رو_اكسيس": "mdxpy.mdx.MdxBuilder.add_hierarchy_set_to_row_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_هيرارتشي_ضبط_إلى_كولومن_اكسيس": "mdxpy.mdx.MdxBuilder.add_hierarchy_set_to_column_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_أضف_يمبتي_ضبط_إلى_اكسيس": "mdxpy.mdx.MdxBuilder.add_empty_set_to_axis",
    "مدكسبي_مدكس_مدكس_بويلدير_إلى_كليبورد": "mdxpy.mdx.MdxBuilder.to_clipboard",
    "مدكسبي_مدكس_مدكس_بويلدير_إلى_مدكس": "mdxpy.mdx.MdxBuilder.to_mdx",
    "مدكسبي_مدكس_مدكس_بويلدير_تم_1_يجنور_باد_توبليس": "mdxpy.mdx.MdxBuilder.tm1_ignore_bad_tuples",
    "مدكسبي_مدكس_مدكس_بويلدير_روس_نون_يمبتي": "mdxpy.mdx.MdxBuilder.rows_non_empty",
    "مدكسبي_مدكس_مدكس_بويلدير_فروم_كوب": "mdxpy.mdx.MdxBuilder.from_cube",
    "مدكسبي_مدكس_مدكس_بويلدير_كولومنس_نون_يمبتي": "mdxpy.mdx.MdxBuilder.columns_non_empty",
    "مدكسبي_مدكس_مدكس_بويلدير_نون_يمبتي": "mdxpy.mdx.MdxBuilder.non_empty",
    "مدكسبي_مدكس_مدكس_بويلدير_وهير": "mdxpy.mdx.MdxBuilder.where",
    "مدكسبي_مدكس_مدكس_بويلدير_ويث_ميمبير": "mdxpy.mdx.MdxBuilder.with_member",
    "مدكسبي_مدكس_مدكس_صف": "mdxpy.mdx.MdxTuple",
    "مدكسبي_مدكس_مدكس_صف_أضف_ميمبير": "mdxpy.mdx.MdxTuple.add_member",
    "مدكسبي_مدكس_مدكس_صف_إلى_مدكس": "mdxpy.mdx.MdxTuple.to_mdx",
    "مدكسبي_مدكس_مدكس_صف_من": "mdxpy.mdx.MdxTuple.of",
    "مدكسبي_مدكس_مدكس_صف_هل_يمبتي": "mdxpy.mdx.MdxTuple.is_empty",
    "مدكسبي_مدكس_مدكس_صف_يمبتي": "mdxpy.mdx.MdxTuple.empty",
    "مدكسبي_مدكس_مدكس_ضبط": "mdxpy.mdx.MdxSet",
    "مدكسبي_مدكس_مدكس_ضبط_إلى_مدكس": "mdxpy.mdx.MdxSet.to_mdx",
    "مدكسبي_مدكس_مدكس_ضبط_توبليس": "mdxpy.mdx.MdxSet.tuples",
    "مدكسبي_مدكس_مدكس_ضبط_كروس_جوينس": "mdxpy.mdx.MdxSet.cross_joins",
    "مدكسبي_مدكس_مدكس_ضبط_ونيونس": "mdxpy.mdx.MdxSet.unions",
    "مدكسبي_مدكس_مدكس_ليفيل_يكسبريسيون": "mdxpy.mdx.MdxLevelExpression",
    "مدكسبي_مدكس_مدكس_ليفيل_يكسبريسيون_إلى_مدكس": "mdxpy.mdx.MdxLevelExpression.to_mdx",
    "مدكسبي_مدكس_مدكس_ليفيل_يكسبريسيون_ليفيل_اسم": "mdxpy.mdx.MdxLevelExpression.level_name",
    "مدكسبي_مدكس_مدكس_ليفيل_يكسبريسيون_ليفيل_رقم": "mdxpy.mdx.MdxLevelExpression.level_number",
    "مدكسبي_مدكس_مدكس_ليفيل_يكسبريسيون_ميمبير_ليفيل": "mdxpy.mdx.MdxLevelExpression.member_level",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط": "mdxpy.mdx.MdxHierarchySet",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_آخر_تشيلد": "mdxpy.mdx.MdxHierarchySet.last_child",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_أول_تشيلد": "mdxpy.mdx.MdxHierarchySet.first_child",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_إلى_كليبورد": "mdxpy.mdx.MdxHierarchySet.to_clipboard",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.MdxHierarchySet.to_mdx",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_اتحاد": "mdxpy.mdx.MdxHierarchySet.union",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_افتراضي_ميمبير": "mdxpy.mdx.MdxHierarchySet.default_member",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_انسيستور": "mdxpy.mdx.MdxHierarchySet.ancestor",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_انسيستورس": "mdxpy.mdx.MdxHierarchySet.ancestors",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_بارينت": "mdxpy.mdx.MdxHierarchySet.parent",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_بوتوم_عدد": "mdxpy.mdx.MdxHierarchySet.bottom_count",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_تشيلدرين": "mdxpy.mdx.MdxHierarchySet.children",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_تم_1_دريل_دون_ميمبير": "mdxpy.mdx.MdxHierarchySet.tm1_drill_down_member",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_تم_1_ديمينسيون_سوبسيت_إلى_ضبط": "mdxpy.mdx.MdxHierarchySet.tm1_dimension_subset_to_set",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_تم_1_رتّب": "mdxpy.mdx.MdxHierarchySet.tm1_sort",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_تم_1_سوبسيت_إلى_ضبط": "mdxpy.mdx.MdxHierarchySet.tm1_subset_to_set",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_تم_1_سوبسيت_كل": "mdxpy.mdx.MdxHierarchySet.tm1_subset_all",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_توب_عدد": "mdxpy.mdx.MdxHierarchySet.top_count",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_جينيرات_اتريبوت_إلى_ميمبير": "mdxpy.mdx.MdxHierarchySet.generate_attribute_to_member",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_دريل_دون_ليفيل": "mdxpy.mdx.MdxHierarchySet.drill_down_level",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_ديسيندانتس": "mdxpy.mdx.MdxHierarchySet.descendants",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_ذيل": "mdxpy.mdx.MdxHierarchySet.tail",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_رأس": "mdxpy.mdx.MdxHierarchySet.head",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_سوبسيت": "mdxpy.mdx.MdxHierarchySet.subset",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_صفّي_حسب_اتريبوت": "mdxpy.mdx.MdxHierarchySet.filter_by_attribute",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_صفّي_حسب_باتيرن": "mdxpy.mdx.MdxHierarchySet.filter_by_pattern",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_صفّي_حسب_سيل_قيمة": "mdxpy.mdx.MdxHierarchySet.filter_by_cell_value",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_صفّي_حسب_ليفيل": "mdxpy.mdx.MdxHierarchySet.filter_by_level",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_صفّي_حسب_يليمينت_نوع": "mdxpy.mdx.MdxHierarchySet.filter_by_element_type",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_صفّي_حسب_ينستر": "mdxpy.mdx.MdxHierarchySet.filter_by_instr",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_فروم_نص": "mdxpy.mdx.MdxHierarchySet.from_str",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_كل_كونسوليداتيونس": "mdxpy.mdx.MdxHierarchySet.all_consolidations",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_كل_ليفيس": "mdxpy.mdx.MdxHierarchySet.all_leaves",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_كل_ميمبيرس": "mdxpy.mdx.MdxHierarchySet.all_members",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_مدى": "mdxpy.mdx.MdxHierarchySet.range",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_ميمبير": "mdxpy.mdx.MdxHierarchySet.member",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_ميمبيرس": "mdxpy.mdx.MdxHierarchySet.members",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_هيرارتشيز": "mdxpy.mdx.MdxHierarchySet.hierarchize",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_وردير": "mdxpy.mdx.MdxHierarchySet.order",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_وردير_حسب_اتريبوت": "mdxpy.mdx.MdxHierarchySet.order_by_attribute",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_ونيونس": "mdxpy.mdx.MdxHierarchySet.unions",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_يكسيبت": "mdxpy.mdx.MdxHierarchySet.except_",
    "مدكسبي_مدكس_مدكس_هيرارتشي_ضبط_ينتيرسيكت": "mdxpy.mdx.MdxHierarchySet.intersect",
    "مدكسبي_مدكس_مدى_هيرارتشي_ضبط": "mdxpy.mdx.RangeHierarchySet",
    "مدكسبي_مدكس_مدى_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.RangeHierarchySet.to_mdx",
    "مدكسبي_مدكس_مولتي_اتحاد_ضبط": "mdxpy.mdx.MultiUnionSet",
    "مدكسبي_مدكس_مولتي_اتحاد_ضبط_إلى_مدكس": "mdxpy.mdx.MultiUnionSet.to_mdx",
    "مدكسبي_مدكس_مولتي_اتحاد_هيرارتشي_ضبط": "mdxpy.mdx.MultiUnionHierarchySet",
    "مدكسبي_مدكس_مولتي_اتحاد_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.MultiUnionHierarchySet.to_mdx",
    "مدكسبي_مدكس_ميمبير": "mdxpy.mdx.Member",
    "مدكسبي_مدكس_ميمبير_بويلد_فريد_اسم": "mdxpy.mdx.Member.build_unique_name",
    "مدكسبي_مدكس_ميمبير_ديمينسيون_اسم_فروم_فريد_اسم": "mdxpy.mdx.Member.dimension_name_from_unique_name",
    "مدكسبي_مدكس_ميمبير_فروم_فريد_اسم": "mdxpy.mdx.Member.from_unique_name",
    "مدكسبي_مدكس_ميمبير_ليفيل_يكسبريسيون": "mdxpy.mdx.MemberLevelExpression",
    "مدكسبي_مدكس_ميمبير_ليفيل_يكسبريسيون_إلى_مدكس": "mdxpy.mdx.MemberLevelExpression.to_mdx",
    "مدكسبي_مدكس_ميمبير_من": "mdxpy.mdx.Member.of",
    "مدكسبي_مدكس_ميمبير_هيرارتشي_اسم_فروم_فريد_اسم": "mdxpy.mdx.Member.hierarchy_name_from_unique_name",
    "مدكسبي_مدكس_ميمبير_يليمينت_اسم_فروم_فريد_اسم": "mdxpy.mdx.Member.element_name_from_unique_name",
    "مدكسبي_مدكس_نص_هيرارتشي_ضبط": "mdxpy.mdx.StrHierarchySet",
    "مدكسبي_مدكس_نص_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.StrHierarchySet.to_mdx",
    "مدكسبي_مدكس_نورماليز": "mdxpy.mdx.normalize",
    "مدكسبي_مدكس_هيرارتشيز_ضبط": "mdxpy.mdx.HierarchizeSet",
    "مدكسبي_مدكس_هيرارتشيز_ضبط_إلى_مدكس": "mdxpy.mdx.HierarchizeSet.to_mdx",
    "مدكسبي_مدكس_وردير": "mdxpy.mdx.Order",
    "مدكسبي_مدكس_وردير_حسب_اتريبوت_قيمة_هيرارتشي_ضبط": "mdxpy.mdx.OrderByAttributeValueHierarchySet",
    "مدكسبي_مدكس_وردير_حسب_اتريبوت_قيمة_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.OrderByAttributeValueHierarchySet.to_mdx",
    "مدكسبي_مدكس_وردير_حسب_سيل_قيمة_هيرارتشي_ضبط": "mdxpy.mdx.OrderByCellValueHierarchySet",
    "مدكسبي_مدكس_وردير_حسب_سيل_قيمة_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.OrderByCellValueHierarchySet.to_mdx",
    "مدكسبي_مدكس_يكسيبت_هيرارتشي_ضبط": "mdxpy.mdx.ExceptHierarchySet",
    "مدكسبي_مدكس_يكسيبت_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.ExceptHierarchySet.to_mdx",
    "مدكسبي_مدكس_يليمينت_نوع": "mdxpy.mdx.ElementType",
    "مدكسبي_مدكس_يليمينتس_هيرارتشي_ضبط": "mdxpy.mdx.ElementsHierarchySet",
    "مدكسبي_مدكس_يليمينتس_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.ElementsHierarchySet.to_mdx",
    "مدكسبي_مدكس_ينتيرسيكت_هيرارتشي_ضبط": "mdxpy.mdx.IntersectHierarchySet",
    "مدكسبي_مدكس_ينتيرسيكت_هيرارتشي_ضبط_إلى_مدكس": "mdxpy.mdx.IntersectHierarchySet.to_mdx",
}

MDXPY_CONSTS = {
    "مدكسبي_مدكس_ديمينسيون_بروبيرتي_SHORT_نوتاتيون": "mdxpy.mdx.DimensionProperty.SHORT_NOTATION",
    "مدكسبي_مدكس_ميمبير_SHORT_نوتاتيون": "mdxpy.mdx.Member.SHORT_NOTATION",
    "مدكسبي_مدكس_يليمينت_اتريبوت_بريفيكس": "mdxpy.mdx.ELEMENT_ATTRIBUTE_PREFIX",
}

IMPORT_MODULES = ['mdxpy', 'mdxpy.mdx']
IMPORT_CHECK = r"(?<![\w.])(?:mdxpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDXPY_HELP = [
    "# mdxpy - مكتبة mdxpy للغة APL",
]

_MDXPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdxpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDXPY_CONSTS:
        return MDXPY_CONSTS[word]
    if word in MDXPY_FUNCS:
        return MDXPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDXPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDXPY_TOKEN.sub(_mdxpy_replace, text)
