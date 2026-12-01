"""Detailed parts: build one STL per component from designs/<id>/cad/shapes.yaml (millimetres).

The spec is converted to the metre-based component dicts that importers.dbf_geometry.part_mesh expects.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import yaml

from .importers.dbf_geometry import GeometryError, _place, body_mesh, part_mesh

MM = 1e-3
KINDS = ("prism", "revolve", "loft")


class CadError(Exception):
    pass


@dataclass
class PartResult:
    id: str
    volume_mm3: float
    path: Path


def _vec(v, name, default=(0.0, 0.0, 0.0)):
    if v is None:
        return list(default)
    if not isinstance(v, (list, tuple)) or len(v) != 3:
        raise CadError(f"{name} must be a list of 3 numbers")
    return [float(x) for x in v]


def _matrix(spec: dict) -> np.ndarray:
    """4x4: rotation X then Y then Z, translation in metres (the importer scales it back to mm)."""
    rx, ry, rz = (math.radians(a) for a in _vec(spec.get("rotation_deg"), "rotation_deg"))
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = Rz @ Ry @ Rx
    m[:3, 3] = np.asarray(_vec(spec.get("position"), "position")) * MM
    return m


def _pts(loop):
    return [[float(u) * MM, float(v) * MM] for u, v in loop]


def _body(b: dict) -> dict:
    """One body, mm -> the importer's metre dict."""
    if not isinstance(b, dict) or b.get("kind") not in KINDS:
        raise CadError(f"body kind must be one of {KINDS}, got {b.get('kind') if isinstance(b, dict) else b!r}")
    axis = b.get("axis")
    if axis not in ("X", "Y", "Z"):
        raise CadError(f"{b['kind']}: axis must be X, Y or Z")
    try:
        if b["kind"] == "prism":
            return {"kind": "prism", "axis": axis, "offset": float(b.get("offset", 0)) * MM,
                    "depth": float(b["depth"]) * MM, "loops": [_pts(l) for l in b["loops"]]}
        if b["kind"] == "revolve":
            return {"kind": "revolve", "axis": axis, "center": [c * MM for c in _vec(b.get("center"), "center")],
                    "profile": [[float(a) * MM, float(r) * MM] for a, r in b["profile"]]}
        return {"kind": "loft", "axis": axis, "smooth": bool(b.get("smooth", False)),
                "sections": [[float(o) * MM, _pts(loop)] for o, loop in b["sections"]]}
    except (KeyError, TypeError, ValueError) as e:
        raise CadError(f"{b['kind']}: bad or missing field ({e!r})") from e


def load_spec(design_dir) -> dict:
    p = Path(design_dir) / "cad" / "shapes.yaml"
    try:
        spec = yaml.safe_load(p.read_text())
    except (OSError, yaml.YAMLError) as e:
        raise CadError(f"cannot read {p}: {e}") from e
    if not isinstance(spec, dict) or not isinstance(spec.get("parts"), dict) or not spec["parts"]:
        raise CadError(f"{p}: needs a non-empty 'parts' mapping")
    if spec.get("units", "mm") != "mm":
        raise CadError(f"{p}: units must be mm")
    return spec


def part_component(part: dict) -> dict:
    if not isinstance(part, dict) or not part.get("bodies"):
        raise CadError("part needs a non-empty 'bodies' list")
    M = _matrix(part)
    return {"matrix": M,
            "bodies": [_body(b) for b in part["bodies"]],
            "cuts": [(_body(c), M @ _matrix(c)) for c in part.get("cuts") or []]}


def _check_cuts(comp: dict) -> None:
    """Every cut must build and overlap the part's bodies; part_mesh would skip one that doesn't, silently."""
    base, _ = part_mesh({"matrix": comp["matrix"], "bodies": comp["bodies"], "cuts": []})
    lo, hi = base.bounds
    for i, (shape, Mc) in enumerate(comp["cuts"]):
        try:
            c = _place(body_mesh(shape), Mc)
        except GeometryError as e:
            raise CadError(f"cut {i} ({shape['kind']}) does not build: {e}") from e
        if not (np.all(c.bounds[0] < hi) and np.all(c.bounds[1] > lo)):
            raise CadError(f"cut {i} ({shape['kind']}) does not intersect the part")


def build_parts(design_dir, only=None) -> list[PartResult]:
    """Build meshes/<id>.stl for every part (or those in `only`). Raises CadError on a bad spec or a failed build."""
    design_dir = Path(design_dir)
    parts = load_spec(design_dir)["parts"]
    ids = list(only) if only else list(parts)
    missing = [i for i in ids if i not in parts]
    if missing:
        raise CadError(f"no such part: {', '.join(missing)}")
    out = design_dir / "meshes"
    out.mkdir(exist_ok=True)
    results = []
    for pid in ids:
        try:
            comp = part_component(parts[pid])
            _check_cuts(comp)
            mesh, _ = part_mesh(comp)
        except Exception as e:  # noqa: BLE001 - spec and geometry errors both name the part
            raise CadError(f"{pid}: {e}") from e
        f = out / f"{pid}.stl"
        mesh.export(f)
        results.append(PartResult(pid, float(mesh.volume), f))
    return results
