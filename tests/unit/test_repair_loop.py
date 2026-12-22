from req2sysml.llm.mock import MockLLMClient
from req2sysml.repair import RepairLoop

from .fakes import FakeValidator


def rule(text):
    return [] if "FIXED" in text else ["broken"]


def fence(s):
    return f"```sysml\n{s}\n```"


def test_valid_model_needs_no_repair():
    out = RepairLoop(MockLLMClient({}), FakeValidator(rule)).run("FIXED")
    assert out.stop_reason == "valid" and out.repairs_used == 0 and len(out.attempts) == 1


def test_successful_repair_and_persistence(tmp_path):
    saved = []

    def persist(i, model, result):
        p = tmp_path / f"v{i}.sysml"
        p.write_text(model)
        saved.append(i)
        return str(p), None

    client = MockLLMClient({"repair": [fence("still bad <'R1'>"), fence("FIXED <'R1'>")]})
    out = RepairLoop(client, FakeValidator(rule), max_repairs=5, persist=persist, required_ids=["R1"]).run(
        "bad <'R1'>")
    assert out.stop_reason == "valid" and out.repairs_used == 2
    assert saved == [0, 1, 2]
    assert [a.valid for a in out.attempts] == [False, False, True]
    assert "repair attempt 1 of 5" in client.calls[0][1]


def test_iteration_limit_is_respected():
    n = {"i": 0}

    def responder(system, messages):
        n["i"] += 1
        return fence(f"bad variant {n['i']}")

    v = FakeValidator(lambda t: [f"err {t}"])  # different errors each time -> no early stop
    out = RepairLoop(MockLLMClient({"repair": responder}), v, max_repairs=3).run("bad")
    assert out.stop_reason == "max_repairs_reached" and out.repairs_used == 3 and len(out.attempts) == 4


def test_unchanged_output_stops_loop():
    out = RepairLoop(MockLLMClient({"repair": [fence("bad")]}), FakeValidator(rule), max_repairs=5).run("bad")
    assert out.stop_reason == "unchanged_output" and out.repairs_used == 1


def test_repeated_errors_stop_loop():
    n = {"i": 0}

    def responder(system, messages):
        n["i"] += 1
        return fence(f"bad {n['i']}")

    out = RepairLoop(MockLLMClient({"repair": responder}), FakeValidator(rule), max_repairs=5, patience=2).run("bad")
    assert out.stop_reason == "repeated_errors" and out.repairs_used == 2


def test_lost_requirement_ids_are_recorded():
    client = MockLLMClient({"repair": [fence("FIXED without ids")]})
    out = RepairLoop(client, FakeValidator(rule), required_ids=["R1"]).run("bad <'R1'>")
    assert out.attempts[-1].lost_requirement_ids == ["R1"]


def test_repair_disabled():
    out = RepairLoop(MockLLMClient({}), FakeValidator(rule), max_repairs=0).run("bad")
    assert out.stop_reason == "repair_disabled"


def test_llm_failure_is_reported_honestly():
    out = RepairLoop(MockLLMClient({}), FakeValidator(rule), max_repairs=2).run("bad")
    assert out.stop_reason == "llm_error" and not out.validation.valid
