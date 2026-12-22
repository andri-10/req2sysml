"""Optional smoke test with a real LLM (never runs in CI). Enable with REQ2SYSML_REAL_LLM_TESTS=1."""

import os
from pathlib import Path

import pytest

from req2sysml.agent import run_pipeline
from req2sysml.config import load_settings

pytestmark = [pytest.mark.real_llm, pytest.mark.parser,
              pytest.mark.skipif(os.environ.get("REQ2SYSML_REAL_LLM_TESTS") != "1",
                                 reason="real LLM tests disabled (set REQ2SYSML_REAL_LLM_TESTS=1)")]


def test_real_llm_smart_classroom(tmp_path, validator):
    state = run_pipeline(Path(__file__).parents[2] / "examples" / "smart_classroom" / "requirements.md",
                         tmp_path, load_settings(), strategy="agentic", validator=validator)
    assert state.stage == "done"
    assert state.requirements and len(state.requirements.requirements) >= 15
