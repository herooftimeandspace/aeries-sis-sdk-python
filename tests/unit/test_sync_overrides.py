"""Contract overrides must match a parsed operation, or the sync fails.

An override keyed on an operation ID the parser no longer produces is
silently ignored. That happened to the alerts override when the upstream
article changed, so the SDK shipped `alerts.create_alerts` instead of the
intended `alerts.send`.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[2]


def load_sync_module() -> ModuleType:
    """Load `tools/sync_contracts.py`, which is a script rather than a package module."""

    path = ROOT / "tools" / "sync_contracts.py"
    spec = importlib.util.spec_from_file_location("sync_contracts", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_check_overrides_used_accepts_overrides_that_all_matched() -> None:
    """No error when every override key matched a parsed operation."""

    sync = load_sync_module()
    sync.check_overrides_used({"alerts.create_alerts": {}}, {"alerts.create_alerts", "other.op"})


def test_check_overrides_used_names_every_unmatched_key() -> None:
    """The error lists every stale key so a maintainer can fix them in one pass."""

    sync = load_sync_module()
    with pytest.raises(SystemExit, match=r"alerts\.get_alerts.*stale\.op"):
        sync.check_overrides_used(
            {"alerts.get_alerts": {}, "stale.op": {}, "kept.op": {}}, {"kept.op"}
        )


def test_committed_overrides_all_match_the_committed_contract() -> None:
    """Every committed override must have produced an operation in the committed contract."""

    overrides = json.loads((ROOT / "contracts" / "overrides" / "operations.json").read_text())
    contract_path = ROOT / "contracts" / "normalized" / "aeries_api_contract.json"
    contract = json.loads(contract_path.read_text())
    produced = {operation["operation_id"] for operation in contract["operations"]}
    for key, override in overrides.items():
        assert override.get("operation_id", key) in produced, key
