Last updated: 2026-12-06

# مكتبة pyiges للغة APL

مكتبة pyiges للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyiges`.

## التثبيت

```
عمار مكتبة تحميل pyiges
```

أو من داخل مشروعك:

```apl
استورد pyiges
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyiges`، فلازم تكون متسطبة:

```
pip install pyiges
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجيس_تشيك_يمبورتس_اسيرت_فول_مودول_فاريانت` | `pyiges.check_imports.assert_full_module_variant` | دالة |
| `بيجيس_جيوميتري_بارس_عشري` | `pyiges.geometry.parse_float` | دالة |
| `بيجيس_جيوميتري_بوينت` | `pyiges.geometry.Point` | دالة |
| `بيجيس_جيوميتري_بوينت_إلى_فتك` | `pyiges.geometry.Point.to_vtk` | دالة |
| `بيجيس_جيوميتري_ترانسفورماتيون` | `pyiges.geometry.Transformation` | دالة |
| `بيجيس_جيوميتري_ترانسفورماتيون_إلى_افين` | `pyiges.geometry.Transformation.to_affine` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك` | `pyiges.geometry.RationalBSplineSurface` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك_إلى_جيومدل` | `pyiges.geometry.RationalBSplineSurface.to_geomdl` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك_إلى_فتك` | `pyiges.geometry.RationalBSplineSurface.to_vtk` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_سورفاك_كونترول_بوينتس` | `pyiges.geometry.RationalBSplineSurface.control_points` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_كورف` | `pyiges.geometry.RationalBSplineCurve` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_كورف_إلى_جيومدل` | `pyiges.geometry.RationalBSplineCurve.to_geomdl` | دالة |
| `بيجيس_جيوميتري_راتيونال_B_سبلين_كورف_إلى_فتك` | `pyiges.geometry.RationalBSplineCurve.to_vtk` | دالة |
| `بيجيس_جيوميتري_سطر` | `pyiges.geometry.Line` | دالة |
| `بيجيس_جيوميتري_سطر_إلى_فتك` | `pyiges.geometry.Line.to_vtk` | دالة |
| `بيجيس_جيوميتري_سيركولار_ارك` | `pyiges.geometry.CircularArc` | دالة |
| `بيجيس_جيوميتري_سيركولار_ارك_إلى_فتك` | `pyiges.geometry.CircularArc.to_vtk` | دالة |
| `بيجيس_جيوميتري_فاك` | `pyiges.geometry.Face` | دالة |
| `بيجيس_جيوميتري_فيرتيكس_قائمة` | `pyiges.geometry.VertexList` | دالة |
| `بيجيس_جيوميتري_كونيك_ارك` | `pyiges.geometry.ConicArc` | دالة |
| `بيجيس_جيوميتري_كونيك_ارك_إلى_فتك` | `pyiges.geometry.ConicArc.to_vtk` | دالة |
| `بيجيس_جيوميتري_لوب` | `pyiges.geometry.Loop` | دالة |
| `بيجيس_جيوميتري_لوب_كورفيس` | `pyiges.geometry.Loop.curves` | دالة |
| `بيجيس_جيوميتري_يدج_قائمة` | `pyiges.geometry.EdgeList` | دالة |
| `بيجيس_ريدير_اقرأ_اس_ميش` | `pyiges.reader.read_as_mesh` | دالة |
| `بيجيس_يجيس_اقرأ` | `pyiges.iges.read` | دالة |
| `بيجيس_يجيس_يجيس` | `pyiges.iges.Iges` | دالة |
| `بيجيس_يجيس_يجيس_أسطر` | `pyiges.iges.Iges.lines` | دالة |
| `بيجيس_يجيس_يجيس_إلى_فتك` | `pyiges.iges.Iges.to_vtk` | دالة |
| `بيجيس_يجيس_يجيس_بسبلين_سورفاسيس` | `pyiges.iges.Iges.bspline_surfaces` | دالة |
| `بيجيس_يجيس_يجيس_بسبلينيس` | `pyiges.iges.Iges.bsplines` | دالة |
| `بيجيس_يجيس_يجيس_بوينتس` | `pyiges.iges.Iges.points` | دالة |
| `بيجيس_يجيس_يجيس_سيركولار_اركس` | `pyiges.iges.Iges.circular_arcs` | دالة |
| `بيجيس_يجيس_يجيس_فاسيس` | `pyiges.iges.Iges.faces` | دالة |
| `بيجيس_يجيس_يجيس_فروم_بوينتير` | `pyiges.iges.Iges.from_pointer` | دالة |
| `بيجيس_يجيس_يجيس_فيرتيكس_ليستس` | `pyiges.iges.Iges.vertex_lists` | دالة |
| `بيجيس_يجيس_يجيس_كونيك_اركس` | `pyiges.iges.Iges.conic_arcs` | دالة |
| `بيجيس_يجيس_يجيس_لوبس` | `pyiges.iges.Iges.loops` | دالة |
| `بيجيس_يجيس_يجيس_يدج_ليستس` | `pyiges.iges.Iges.edge_lists` | دالة |
| `بيجيس_يجيس_يجيس_ينتيتيس` | `pyiges.iges.Iges.entities` | دالة |
| `بيجيس_ينتيتي_ينتيتي` | `pyiges.entity.Entity` | دالة |
| `بيجيس_ينتيتي_ينتيتي_أضف_سيكتيون` | `pyiges.entity.Entity.add_section` | دالة |
