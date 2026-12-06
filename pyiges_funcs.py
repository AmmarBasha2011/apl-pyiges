"""مولّد تلقائياً — مكتبة pyiges لـ APL.

مكتبة pyiges للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyiges، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYIGES_FUNCS = {
    "بيجيس_تشيك_يمبورتس_اسيرت_فول_مودول_فاريانت": "pyiges.check_imports.assert_full_module_variant",
    "بيجيس_جيوميتري_بارس_عشري": "pyiges.geometry.parse_float",
    "بيجيس_جيوميتري_بوينت": "pyiges.geometry.Point",
    "بيجيس_جيوميتري_بوينت_إلى_فتك": "pyiges.geometry.Point.to_vtk",
    "بيجيس_جيوميتري_ترانسفورماتيون": "pyiges.geometry.Transformation",
    "بيجيس_جيوميتري_ترانسفورماتيون_إلى_افين": "pyiges.geometry.Transformation.to_affine",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك": "pyiges.geometry.RationalBSplineSurface",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك_إلى_جيومدل": "pyiges.geometry.RationalBSplineSurface.to_geomdl",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك_إلى_فتك": "pyiges.geometry.RationalBSplineSurface.to_vtk",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك_كونترول_بوينتس": "pyiges.geometry.RationalBSplineSurface.control_points",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_كورف": "pyiges.geometry.RationalBSplineCurve",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_كورف_إلى_جيومدل": "pyiges.geometry.RationalBSplineCurve.to_geomdl",
    "بيجيس_جيوميتري_راتيونال_B_سبلين_كورف_إلى_فتك": "pyiges.geometry.RationalBSplineCurve.to_vtk",
    "بيجيس_جيوميتري_سطر": "pyiges.geometry.Line",
    "بيجيس_جيوميتري_سطر_إلى_فتك": "pyiges.geometry.Line.to_vtk",
    "بيجيس_جيوميتري_سيركولار_ارك": "pyiges.geometry.CircularArc",
    "بيجيس_جيوميتري_سيركولار_ارك_إلى_فتك": "pyiges.geometry.CircularArc.to_vtk",
    "بيجيس_جيوميتري_فاك": "pyiges.geometry.Face",
    "بيجيس_جيوميتري_فيرتيكس_قائمة": "pyiges.geometry.VertexList",
    "بيجيس_جيوميتري_كونيك_ارك": "pyiges.geometry.ConicArc",
    "بيجيس_جيوميتري_كونيك_ارك_إلى_فتك": "pyiges.geometry.ConicArc.to_vtk",
    "بيجيس_جيوميتري_لوب": "pyiges.geometry.Loop",
    "بيجيس_جيوميتري_لوب_كورفيس": "pyiges.geometry.Loop.curves",
    "بيجيس_جيوميتري_يدج_قائمة": "pyiges.geometry.EdgeList",
    "بيجيس_ريدير_اقرأ_اس_ميش": "pyiges.reader.read_as_mesh",
    "بيجيس_يجيس_اقرأ": "pyiges.iges.read",
    "بيجيس_يجيس_يجيس": "pyiges.iges.Iges",
    "بيجيس_يجيس_يجيس_أسطر": "pyiges.iges.Iges.lines",
    "بيجيس_يجيس_يجيس_إلى_فتك": "pyiges.iges.Iges.to_vtk",
    "بيجيس_يجيس_يجيس_بسبلين_سورفاسيس": "pyiges.iges.Iges.bspline_surfaces",
    "بيجيس_يجيس_يجيس_بسبلينيس": "pyiges.iges.Iges.bsplines",
    "بيجيس_يجيس_يجيس_بوينتس": "pyiges.iges.Iges.points",
    "بيجيس_يجيس_يجيس_سيركولار_اركس": "pyiges.iges.Iges.circular_arcs",
    "بيجيس_يجيس_يجيس_فاسيس": "pyiges.iges.Iges.faces",
    "بيجيس_يجيس_يجيس_فروم_بوينتير": "pyiges.iges.Iges.from_pointer",
    "بيجيس_يجيس_يجيس_فيرتيكس_ليستس": "pyiges.iges.Iges.vertex_lists",
    "بيجيس_يجيس_يجيس_كونيك_اركس": "pyiges.iges.Iges.conic_arcs",
    "بيجيس_يجيس_يجيس_لوبس": "pyiges.iges.Iges.loops",
    "بيجيس_يجيس_يجيس_يدج_ليستس": "pyiges.iges.Iges.edge_lists",
    "بيجيس_يجيس_يجيس_ينتيتيس": "pyiges.iges.Iges.entities",
    "بيجيس_ينتيتي_ينتيتي": "pyiges.entity.Entity",
    "بيجيس_ينتيتي_ينتيتي_أضف_سيكتيون": "pyiges.entity.Entity.add_section",
}

PYIGES_CONSTS = {
}

IMPORT_MODULES = ['pyiges', 'pyiges.check_imports', 'pyiges.entity', 'pyiges.geometry', 'pyiges.iges', 'pyiges.reader']
IMPORT_CHECK = r"(?<![\w.])(?:pyiges)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYIGES_HELP = [
    "# pyiges - مكتبة pyiges للغة APL",
]

_PYIGES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyiges_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYIGES_CONSTS:
        return PYIGES_CONSTS[word]
    if word in PYIGES_FUNCS:
        return PYIGES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYIGES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYIGES_TOKEN.sub(_pyiges_replace, text)
