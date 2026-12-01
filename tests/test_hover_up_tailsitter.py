"""A tailsitter hovers nose-up (-x) even when flight.hover_pose is declared."""
from __future__ import annotations

import shutil

import yaml

from aircraft_platform.checks import validate
from aircraft_platform.design import DESIGNS_DIR, load_design


def _results(scorecard, check_id):
    return [(r.status, r.message, r.data) for t in scorecard.tiers for r in t.results if r.check_id == check_id]


def test_tailsitter_hover_pose_cruise_matches_no_pose(tmp_path):
    src = DESIGNS_DIR / "concept-b"
    dst = tmp_path / "concept-b"
    shutil.copytree(src, dst)
    base = validate(load_design(src), max_tier=3)
    data = yaml.safe_load((dst / "plane.yaml").read_text())
    data.setdefault("flight", {})["hover_pose"] = "cruise"
    (dst / "plane.yaml").write_text(yaml.safe_dump(data, sort_keys=False))
    posed = validate(load_design(dst), max_tier=3)
    for cid in ("T3.hover_tw", "T2.hover_moment"):
        want = _results(base, cid)
        assert want, cid
        got = [(st, m.replace(" at pose cruise", ""), d) for st, m, d in _results(posed, cid)]
        assert got == want, cid


def test_tiltwing_hover_tw_unchanged():
    """Non-tailsitter with a declared hover_pose: value recorded before the tailsitter change."""
    sc = validate(load_design(DESIGNS_DIR / "tiltwing-cakir"), max_tier=3)
    res = _results(sc, "T3.hover_tw")
    assert len(res) == 1
    status, msg, data = res[0]
    assert status == "PASS"
    assert data["thrust_to_weight"] == 1.581
    assert "at pose hover" in msg
