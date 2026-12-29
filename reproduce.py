"""Run with python reproduce.py to print GeoJSON for a HATCH with two holes."""
from pathlib import Path

import ezdxf
from ezdxf.addons.drawing import Frontend, RenderContext
from ezdxf.addons.drawing.json import GeoJSONBackend

source = Path(__file__).with_name("holes.dxf")
if not source.exists():
    doc = ezdxf.new("R2000")
    hatch = doc.modelspace().add_hatch()
    hatch.paths.add_polyline_path([(0, 0), (12, 0), (12, 8), (0, 8)], flags=1)
    hatch.paths.add_polyline_path([(1, 1), (5, 1), (5, 7), (1, 7)], flags=0)
    hatch.paths.add_polyline_path([(7, 2), (11, 2), (11, 6), (7, 6)], flags=0)
    doc.saveas(source)

doc = ezdxf.readfile(source)
backend = GeoJSONBackend()
Frontend(RenderContext(doc), backend).draw_layout(doc.modelspace())
print(backend.get_string())
