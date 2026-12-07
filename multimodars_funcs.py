"""مولّد تلقائياً — مكتبة multimodars لـ APL.

مكتبة multimodars للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multimodars، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIMODARS_FUNCS = {
    "مولتيمودارس_كتا_إنشاء_وال_ميش": "multimodars.ccta.create_wall_mesh",
    "مولتيمودارس_كتا_بوستبروسيسينج_بوستبروسيس_ستيتشيد_ميش": "multimodars.ccta.postprocessing.postprocess_stitched_mesh",
    "مولتيمودارس_كتا_بوستبروسيسينج_فيكس_اند_ريميش_ستيتشيد_ميش": "multimodars.ccta.postprocessing.fix_and_remesh_stitched_mesh",
    "مولتيمودارس_كتا_بوستبروسيسينج_فيل_رينج_عند_فيسيل_وال": "multimodars.ccta.postprocessing.fill_ring_on_vessel_wall",
    "مولتيمودارس_كتا_بوستبروسيسينج_مانوال_هول_فيل": "multimodars.ccta.postprocessing.manual_hole_fill",
    "مولتيمودارس_كتا_ديبوج_بلوتس_بلوت_باونداري_يدجيس": "multimodars.ccta.debug_plots.plot_boundary_edges",
    "مولتيمودارس_كتا_ديبوج_بلوتس_بلوت_ريسولتس_مفتاح": "multimodars.ccta.debug_plots.plot_results_key",
    "مولتيمودارس_كتا_ديبوج_بلوتس_بلوت_سينتيرلين_برانتشيس": "multimodars.ccta.debug_plots.plot_centerline_branches",
    "مولتيمودارس_كتا_ديبوج_بلوتس_بلوت_سينتيرلين_يدجيس": "multimodars.ccta.debug_plots.plot_centerline_edges",
    "مولتيمودارس_كتا_ديبوج_بلوتس_بلوت_شارب_انجليس": "multimodars.ccta.debug_plots.plot_sharp_angles",
    "مولتيمودارس_كتا_ديبوج_بلوتس_بلوت_فيسيل_تري": "multimodars.ccta.debug_plots.plot_vessel_tree",
    "مولتيمودارس_كتا_ديبوج_بلوتس_كومبار_سينتيرلين_سكالينج": "multimodars.ccta.debug_plots.compare_centerline_scaling",
    "مولتيمودارس_كتا_ديسكريتيزاتيون_طبّق_جد_شارب_انجليس": "multimodars.ccta.discretization_map.find_sharp_angles",
    "مولتيمودارس_كتا_ديسكريتيزاتيون_طبّق_ديسكريتيز_فيسيل_تري": "multimodars.ccta.discretization_map.discretize_vessel_tree",
    "مولتيمودارس_كتا_ديسكريتيزاتيون_طبّق_لابيل_برانتشيس_زوج": "multimodars.ccta.discretization_map.label_branches_pair",
    "مولتيمودارس_كتا_ستيتش": "multimodars.ccta.stitch",
    "مولتيمودارس_كتا_ستيتشينج_باونداري_افتح_باونداري_يدجيس": "multimodars.ccta.stitching.boundary.open_boundary_edges",
    "مولتيمودارس_كتا_ستيتشينج_باونداري_كلين_افتح_باونداري": "multimodars.ccta.stitching.boundary.clean_open_boundary",
    "مولتيمودارس_كتا_ستيتشينج_باونداري_وردير_باونداري_رينجس": "multimodars.ccta.stitching.boundary.order_boundary_rings",
    "مولتيمودارس_كتا_ستيتشينج_باونداري_وردير_بوينتس_قائمة": "multimodars.ccta.stitching.boundary.order_points_list",
    "مولتيمودارس_كتا_ستيتشينج_سيد_برانتشيس_ريكونيكت_سيد_برانتشيس": "multimodars.ccta.stitching.side_branches.reconnect_side_branches",
    "مولتيمودارس_كتا_ستيتشينج_سيد_برانتشيس_ريكونيكت_سيد_برانتشيس_ريبورت": "multimodars.ccta.stitching.side_branches.reconnect_side_branches_report",
    "مولتيمودارس_كتا_ستيتشينج_سيد_برانتشيس_ريكونيكتيون": "multimodars.ccta.stitching.side_branches.Reconnection",
    "مولتيمودارس_كتا_ستيتشينج_سيد_برانتشيس_سيد_برانتش_تارجيتس": "multimodars.ccta.stitching.side_branches.side_branch_targets",
    "مولتيمودارس_كتا_ستيتشينج_كور_ستيتش_كتا_إلى_ينترافاسكولار": "multimodars.ccta.stitching.core.stitch_ccta_to_intravascular",
    "مولتيمودارس_كتا_ستيتشينج_كور_ستيتش_كوت_تارجيتس": "multimodars.ccta.stitching.core.stitch_cut_targets",
    "مولتيمودارس_كتا_ستيتشينج_نهاية_كوتس_كوت_كلين_نهاية": "multimodars.ccta.stitching.end_cuts.cut_clean_ends",
    "مولتيمودارس_كتا_ستيتشينج_نهاية_كوتس_نهاية_تارجيت": "multimodars.ccta.stitching.end_cuts.end_target",
    "مولتيمودارس_كتا_سكال": "multimodars.ccta.scale",
    "مولتيمودارس_كتا_سكالينج_تزامن_تري_إلى_ميش": "multimodars.ccta.scaling.sync_tree_to_mesh",
    "مولتيمودارس_كتا_سكالينج_تزامن_ريسولتس_إلى_ميش": "multimodars.ccta.scaling.sync_results_to_mesh",
    "مولتيمودارس_كتا_سكالينج_جد_اورتا_سكالينج": "multimodars.ccta.scaling.find_aorta_scaling",
    "مولتيمودارس_كتا_سكالينج_جد_اورتيك_وال_سكالينج": "multimodars.ccta.scaling.find_aortic_wall_scaling",
    "مولتيمودارس_كتا_سكالينج_جد_ديستال_اند_بروكسيمال_سكالينج": "multimodars.ccta.scaling.find_distal_and_proximal_scaling",
    "مولتيمودارس_كتا_سكالينج_سكال_ريجيون_سينتيرلين_مورفينج": "multimodars.ccta.scaling.scale_region_centerline_morphing",
    "مولتيمودارس_كتا_سينتيرلين_بريب_بريبار_سينتيرلين": "multimodars.ccta.centerline_prep.prepare_centerline",
    "مولتيمودارس_كتا_سينتيرلين_بريب_حمّل_سينتيرلين": "multimodars.ccta.centerline_prep.load_centerline",
    "مولتيمودارس_كتا_لابيل": "multimodars.ccta.label",
    "مولتيمودارس_كتا_لابيلينج_كور_لابيل_انومالاوس_ريجيون": "multimodars.ccta.labeling.core.label_anomalous_region",
    "مولتيمودارس_كتا_لابيلينج_كور_لابيل_برانتشيس": "multimodars.ccta.labeling.core.label_branches",
    "مولتيمودارس_كتا_لابيلينج_كور_لابيل_جيوميتري": "multimodars.ccta.labeling.core.label_geometry",
    "مولتيمودارس_كتا_ميش_ريجيونس_احذف_برانتش": "multimodars.ccta.mesh_regions.remove_branch",
    "مولتيمودارس_كتا_ميش_ريجيونس_احذف_لابيليد_بوينتس_فروم_ميش": "multimodars.ccta.mesh_regions.remove_labeled_points_from_mesh",
    "مولتيمودارس_كتا_ميش_ريجيونس_كوت_عند_شريحة": "multimodars.ccta.mesh_regions.cut_at_slice",
    "مولتيمودارس_كتا_ميش_ريجيونس_كيب_لابيليد_بوينتس_فروم_ميش": "multimodars.ccta.mesh_regions.keep_labeled_points_from_mesh",
    "مولتيمودارس_كتا_ميش_ريجيونس_يكستراكت_ريجيون_ويث_بوردير_فاسيس": "multimodars.ccta.mesh_regions.extract_region_with_border_faces",
    "مولتيمودارس_مولتيمودارس_إلى_وبج": "multimodars.multimodars.to_obj",
    "مولتيمودارس_مولتيمودارس_احذف_وكلوديد_بوينتس": "multimodars.multimodars.remove_occluded_points",
    "مولتيمودارس_مولتيمودارس_ادجوست_راديوس_سينتيرلين_مورفينج": "multimodars.multimodars.adjust_radius_centerline_morphing",
    "مولتيمودارس_مولتيمودارس_اقرأ_سينتيرلين_فتب": "multimodars.multimodars.read_centerline_vtp",
    "مولتيمودارس_مولتيمودارس_اكتب_سينتيرلين_فتب": "multimodars.multimodars.write_centerline_vtp",
    "مولتيمودارس_مولتيمودارس_اليجن_ثري_بوينت": "multimodars.multimodars.align_three_point",
    "مولتيمودارس_مولتيمودارس_اليجن_كومبينيد": "multimodars.multimodars.align_combined",
    "مولتيمودارس_مولتيمودارس_اليجن_مانوال": "multimodars.multimodars.align_manual",
    "مولتيمودارس_مولتيمودارس_بويلد_ادجاسينسي_طبّق": "multimodars.multimodars.build_adjacency_map",
    "مولتيمودارس_مولتيمودارس_جد_اورتيك_بوينتس": "multimodars.multimodars.find_aortic_points",
    "مولتيمودارس_مولتيمودارس_جد_اورتيك_سكالينج": "multimodars.multimodars.find_aortic_scaling",
    "مولتيمودارس_مولتيمودارس_جد_اورتيك_وال_سكالينج": "multimodars.multimodars.find_aortic_wall_scaling",
    "مولتيمودارس_مولتيمودارس_جد_بروكسيمال_ديستال_سكالينج": "multimodars.multimodars.find_proximal_distal_scaling",
    "مولتيمودارس_مولتيمودارس_جد_بوينتس_حسب_كل_ريجيون": "multimodars.multimodars.find_points_by_cl_region",
    "مولتيمودارس_مولتيمودارس_جد_سينتيرلين_باونديد_بوينتس": "multimodars.multimodars.find_centerline_bounded_points",
    "مولتيمودارس_مولتيمودارس_ديسكريتيز_فيسيل": "multimodars.multimodars.discretize_vessel",
    "مولتيمودارس_مولتيمودارس_ديسكريتيز_فيسيل_تري": "multimodars.multimodars.discretize_vessel_tree",
    "مولتيمودارس_مولتيمودارس_فروم_اري_داوبليبير": "multimodars.multimodars.from_array_doublepair",
    "مولتيمودارس_مولتيمودارس_فروم_اري_سينجل": "multimodars.multimodars.from_array_single",
    "مولتيمودارس_مولتيمودارس_فروم_اري_سينجليبير": "multimodars.multimodars.from_array_singlepair",
    "مولتيمودارس_مولتيمودارس_فروم_اري_فول": "multimodars.multimodars.from_array_full",
    "مولتيمودارس_مولتيمودارس_فروم_ملف_داوبليبير": "multimodars.multimodars.from_file_doublepair",
    "مولتيمودارس_مولتيمودارس_فروم_ملف_سينجل": "multimodars.multimodars.from_file_single",
    "مولتيمودارس_مولتيمودارس_فروم_ملف_سينجليبير": "multimodars.multimodars.from_file_singlepair",
    "مولتيمودارس_مولتيمودارس_فروم_ملف_فول": "multimodars.multimodars.from_file_full",
    "مولتيمودارس_مولتيمودارس_فيكس_ميش_ويندينج": "multimodars.multimodars.fix_mesh_winding",
    "مولتيمودارس_مولتيمودارس_فيل_هوليس_فان": "multimodars.multimodars.fill_holes_fan",
    "مولتيمودارس_مولتيمودارس_فينال_ريكلاسيفيكاتيون": "multimodars.multimodars.final_reclassification",
    "مولتيمودارس_مولتيمودارس_كلين_اوتلير_بوينتس": "multimodars.multimodars.clean_outlier_points",
    "مولتيمودارس_مولتيمودارس_كوت_ميش_عند_كونتاور": "multimodars.multimodars.cut_mesh_at_contour",
    "مولتيمودارس_مولتيمودارس_كيب_لارجيست_كونيكتيد_كومبونينت": "multimodars.multimodars.keep_largest_connected_component",
    "مولتيمودارس_يو_اقرأ_جيوميتريكال_اقرأ_ميش": "multimodars.io.read_geometrical.read_mesh",
    "مولتيمودارس_يو_اكتب_جيوميتريس_سينتيرلين_إلى_وبج": "multimodars.io.write_geometries.centerline_to_obj",
    "مولتيمودارس_يو_اكتب_جيوميتريس_يكسبورت_سيكتيون_ستل": "multimodars.io.write_geometries.export_section_stl",
}

MULTIMODARS_CONSTS = {
    "مولتيمودارس_كتا_TYPE_تشيكينج": "multimodars.ccta.TYPE_CHECKING",
    "مولتيمودارس_كتا_ديبوج_بلوتس_TYPE_تشيكينج": "multimodars.ccta.debug_plots.TYPE_CHECKING",
    "مولتيمودارس_كتا_ستيتشينج_باونداري_باونداري_RING_بريفيكس": "multimodars.ccta.stitching.boundary.BOUNDARY_RING_PREFIX",
    "مولتيمودارس_كتا_ستيتشينج_سيد_برانتشيس_TYPE_تشيكينج": "multimodars.ccta.stitching.side_branches.TYPE_CHECKING",
    "مولتيمودارس_كتا_ستيتشينج_نهاية_كوتس_TYPE_تشيكينج": "multimodars.ccta.stitching.end_cuts.TYPE_CHECKING",
    "مولتيمودارس_كتا_ستيتشينج_نهاية_كوتس_باونداري_RING_بريفيكس": "multimodars.ccta.stitching.end_cuts.BOUNDARY_RING_PREFIX",
    "مولتيمودارس_كتا_ميش_ريجيونس_TYPE_تشيكينج": "multimodars.ccta.mesh_regions.TYPE_CHECKING",
    "مولتيمودارس_كتا_ميش_ريجيونس_باونداري_RING_بريفيكس": "multimodars.ccta.mesh_regions.BOUNDARY_RING_PREFIX",
}

IMPORT_MODULES = ['multimodars', 'multimodars.ccta', 'multimodars.ccta.centerline_prep', 'multimodars.ccta.debug_plots', 'multimodars.ccta.discretization_map', 'multimodars.ccta.labeling.core', 'multimodars.ccta.mesh_regions', 'multimodars.ccta.postprocessing', 'multimodars.ccta.scaling', 'multimodars.ccta.stitching.boundary', 'multimodars.ccta.stitching.core', 'multimodars.ccta.stitching.end_cuts', 'multimodars.ccta.stitching.side_branches', 'multimodars.io.read_geometrical', 'multimodars.io.write_geometries', 'multimodars.multimodars']
IMPORT_CHECK = r"(?<![\w.])(?:multimodars)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIMODARS_HELP = [
    "# multimodars - مكتبة multimodars للغة APL",
]

_MULTIMODARS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multimodars_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIMODARS_CONSTS:
        return MULTIMODARS_CONSTS[word]
    if word in MULTIMODARS_FUNCS:
        return MULTIMODARS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIMODARS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIMODARS_TOKEN.sub(_multimodars_replace, text)
