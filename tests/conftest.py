from __future__ import annotations

import os
from pathlib import Path

import pytest

from req2sysml.config import ValidatorConfig
from req2sysml.validation import PilotToolchain

FIXTURES = Path(__file__).parent / "fixtures"
ROOT = Path(__file__).parent.parent


def _pilot_ready() -> bool:
    return PilotToolchain(ValidatorConfig(home=os.environ.get("REQ2SYSML_PILOT_HOME",
                                                             ValidatorConfig().home))).is_installed()


requires_parser = pytest.mark.skipif(not _pilot_ready(), reason="SysML v2 Pilot Implementation not installed "
                                                                "(run `req2sysml setup-parser`)")


@pytest.fixture(scope="session")
def validator():
    if not _pilot_ready():
        pytest.skip("SysML v2 Pilot Implementation not installed")
    from req2sysml.validation import PilotValidator

    cfg = ValidatorConfig(home=os.environ.get("REQ2SYSML_PILOT_HOME", ValidatorConfig().home))
    v = PilotValidator(cfg)
    yield v
    v.close()


@pytest.fixture
def sc_fixtures() -> dict[str, str]:
    d = FIXTURES / "smart_classroom"
    return {p.stem.replace(".response", ""): p.read_text(encoding="utf-8") for p in d.iterdir()}
