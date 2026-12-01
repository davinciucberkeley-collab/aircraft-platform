"""plane mesh: detailed parts from designs/<id>/cad/shapes.yaml."""
import math
from pathlib import Path

import trimesh
import yaml
from click.testing import CliRunner

from aircraft_platform.cad import build_parts
from aircraft_platform.cli import cli

BOX = [[0, 0], [10, 0], [10, 20], [0, 20]]
SQ = [[0, 0], [20, 0], [20, 20], [0, 20]]


def _spec(parts):
    return {"units": "mm", "parts": parts}


def _write(tmp_path, parts):
    d = tmp_path / "d"
    (d / "cad").mkdir(parents=True)
    (d / "cad" / "shapes.yaml").write_text(yaml.safe_dump(_spec(parts)))
    return d


def _vol(path):
    m = trimesh.load(path)
    return m.volume, m.is_watertight


def test_prism_volume(tmp_path):
    d = _write(tmp_path, {"box": {"bodies": [{"kind": "prism", "axis": "Z", "offset": 0, "depth": 30, "loops": [BOX]}]}})
    res = build_parts(d)
    assert len(res) == 1 and res[0].watertight
    v, wt = _vol(d / "meshes" / "box.stl")
    assert wt and abs(v - 6000) < 1


def test_cylindrical_cut(tmp_path):
    body = {"kind": "prism", "axis": "Z", "offset": 0, "depth": 30, "loops": [[[0, 0], [40, 0], [40, 40], [0, 40]]]}
    cut = {"kind": "revolve", "axis": "Z", "center": [20, 20, -5], "profile": [[0, 0], [0, 5], [40, 5], [40, 0]],
           "position": [0, 0, 0]}
    d = _write(tmp_path, {"p": {"bodies": [body], "cuts": [cut]}})
    build_parts(d)
    v, wt = _vol(d / "meshes" / "p.stl")
    expect = 40 * 40 * 30 - math.pi * 25 * 30
    assert wt and abs(v - expect) < 0.02 * expect and v < 48000 - 2000


def test_loft_volume(tmp_path):
    body = {"kind": "loft", "axis": "Y", "sections": [[0, SQ], [50, SQ]]}
    d = _write(tmp_path, {"l": {"position": [5, 5, 5], "rotation_deg": [0, 0, 90], "bodies": [body]}})
    build_parts(d)
    v, wt = _vol(d / "meshes" / "l.stl")
    assert wt and abs(v - 20 * 20 * 50) < 1


def test_cli(tmp_path):
    d = _write(tmp_path, {"a": {"bodies": [{"kind": "prism", "axis": "Z", "offset": 0, "depth": 30, "loops": [BOX]}]},
                          "b": {"bodies": [{"kind": "prism", "axis": "X", "offset": 0, "depth": 3, "loops": [BOX]}]}})
    r = CliRunner().invoke(cli, ["mesh", str(d)])
    assert r.exit_code == 0, r.output
    assert (d / "meshes" / "a.stl").exists() and (d / "meshes" / "b.stl").exists()
    assert "a" in r.output and "yes" in r.output
    (d / "meshes" / "a.stl").unlink()
    r = CliRunner().invoke(cli, ["mesh", str(d), "--part", "a"])
    assert r.exit_code == 0 and (d / "meshes" / "a.stl").exists() and not r.output.count("b.stl")
    (d / "cad" / "shapes.yaml").write_text("parts:\n  a:\n    bodies: [{kind: cone}]\n")
    assert CliRunner().invoke(cli, ["mesh", str(d)]).exit_code == 1
    (d / "cad" / "shapes.yaml").write_text("parts: [1, 2")
    assert CliRunner().invoke(cli, ["mesh", str(d)]).exit_code == 1
