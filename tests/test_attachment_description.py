"""Schema 0.5: optional attachment.description (free text); 0.5 files may use every earlier feature."""
from __future__ import annotations

import copy

from aircraft_platform.checks import tier0_schema
from aircraft_platform.design import DESIGNS_DIR, FAIL, PASS, Design, load_design

from test_point_mass import pm_design

DESC = "tesa 4952 foam tape, 25 mm pad"


def _with_description(version: str) -> dict:
    data = pm_design(version=version)
    data["attachments"][0]["description"] = DESC
    return data


def test_description_passes_at_v05():
    rep = tier0_schema(Design(data=_with_description("0.5"), path=None))
    assert rep.status == PASS


def test_description_needs_v05():
    rep = tier0_schema(Design(data=_with_description("0.4"), path=None))
    msgs = [r.message for r in rep.results if r.check_id == "T0.version" and r.status == FAIL]
    assert 'attachment.description needs schema_version "0.5"' in msgs


def test_malformed_version_fails_without_exception():
    data = pm_design(version="0.4")
    data["schema_version"] = "v0.5"
    rep = tier0_schema(Design(data=data, path=None))
    fails = {r.check_id for r in rep.results if r.status == FAIL}
    assert "T0.schema" in fails
    assert "T0.version" in fails


def test_v05_accepts_earlier_features():
    data = copy.deepcopy(load_design(DESIGNS_DIR / "concept-b" / "plane.yaml").data)
    data["schema_version"] = "0.5"
    rep = tier0_schema(Design(data=data, path=None))
    assert rep.status == PASS, [r.message for r in rep.results if r.status == FAIL]
