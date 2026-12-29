"""Run python reproduce.py to write GeoJSON to stdout for the two outlines."""
from pathlib import Path
import ezdxf
from ezdxf.addons.drawing import Frontend, RenderContext
from ezdxf.addons.drawing.json import GeoJSONBackend

source = Path(__file__).with_name("outlines.dxf")
if not source.exists():
    doc = ezdxf.new("R2000")
    hatch = doc.modelspace().add_hatch()
    hatch.paths.add_polyline_path(
        [(0, 0), (12, 0), (12, 4), (4, 4), (4, 10), (0, 10)], flags=1
    )
    hatch.paths.add_polyline_path([(6, 6), (10, 6), (10, 9), (6, 9)], flags=1)
    doc.saveas(source)

doc = ezdxf.readfile(source)
backend = GeoJSONBackend()
Frontend(RenderContext(doc), backend).draw_layout(doc.modelspace())
print(backend.get_string())
