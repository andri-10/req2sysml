from req2sysml.evaluation.dataset import Reference
from req2sysml.evaluation.matching import (
    map_satisfier,
    match_component,
    match_requirements,
    normalize_id,
    tokens,
)
from req2sysml.evaluation.metrics import prf, score_model
from req2sysml.schemas import (
    ParsedRequirement,
    ParsedSatisfy,
    ParsedVerify,
    Requirement,
    RequirementSet,
    SemanticModel,
    ValidationResult,
)

REF = Reference.model_validate({
    "case_id": "c", "domain": "d", "title": "t", "split": "test", "source": "synthetic",
    "annotation_status": "provisional",
    "components": [{"key": "lighting_controller", "aliases": ["lighting controller", "light controller"]},
                   {"key": "presence_sensor", "aliases": ["presence sensor", "occupancy sensor"]}],
    "requirements": [
        {"id": "SC-F01", "text": "The system shall detect occupancy using presence sensors.", "type": "functional",
         "satisfied_by": ["presence_sensor"]},
        {"id": "SC-N01", "text": "The lights shall respond within 2 seconds.", "type": "non-functional",
         "subtype": "performance", "satisfied_by": ["lighting_controller"]},
        {"id": "SC-N08", "text": "The system should be easy to maintain.", "type": "non-functional",
         "subtype": "maintainability", "satisfied_by": ["lighting_controller"], "verifiable": False},
    ]})


def test_normalisation_and_tokens():
    assert normalize_id("SC_F01") == normalize_id("sc-f1")
    assert tokens("Model::lightingControllers") == ["lighting", "controller"]
    assert tokens("HVACController") == ["hvac", "controller"]


def test_requirement_matching_by_id_then_text():
    m = match_requirements([("sc_f01", "whatever"), ("R-002", "The lights shall respond within 2 s."),
                            ("R-003", "Completely unrelated sentence about apples.")], REF.requirements)
    assert m == {"sc_f01": "SC-F01", "R-002": "SC-N01"}


def test_component_matching_rules():
    assert match_component(["mainLightingController"], REF.components)[0] == "lighting_controller"
    assert match_component(["OccupancySensor"], REF.components)[0] == "presence_sensor"
    assert match_component(["coffeeMachine"], REF.components)[0] is None
    # parent fallback: nested part of the lighting controller
    assert map_satisfier("P::Sys::lightingController::dimmerChip", [], REF.components) == "lighting_controller"
    # the system of interest itself is never credited
    assert map_satisfier("P::LightingControllerSystem::coffeeMachine", [], REF.components) is None
    assert match_component(["gasAnalyser"], [*REF.components, type(REF.components[0])(key="gas_sensor", aliases=["gas sensor"])])[0] == "gas_sensor"


def test_prf_edge_cases():
    assert prf(0, 0, 5) == (None, 0.0, 0.0)
    assert prf(2, 4, 4) == (0.5, 0.5, 0.5)


def _scored(valid=True):
    pred = RequirementSet(document="d", requirements=[
        Requirement(id="SC-F01", original_text="detect occupancy", normalized_text="x", type="functional"),
        Requirement(id="SC-N01", original_text="respond 2s", normalized_text="x", type="functional"),
        Requirement(id="SC-N08", original_text="easy", normalized_text="x", type="non-functional",
                    subtype="maintainability"),
        Requirement(id="EXTRA", original_text="nothing like the reference", normalized_text="x", type="functional"),
    ])
    sm = SemanticModel(
        requirements=[ParsedRequirement(role="usage", short_name=i, qualified_name=f"P::{i}")
                      for i in ("SC-F01", "SC-N01", "SC-N08")],
        satisfy=[
            ParsedSatisfy(requirement="P::SC-F01", requirement_resolved=True, satisfied_by="P::S::occupancySensor",
                          satisfied_by_kind="PartUsage", satisfied_by_resolved=True),
            ParsedSatisfy(requirement="P::SC-N01", requirement_resolved=True, satisfied_by="P::S::occupancySensor",
                          satisfied_by_kind="PartUsage", satisfied_by_resolved=True),
            ParsedSatisfy(requirement="P::SC-N01", requirement_resolved=True, satisfied_by="P::S::lightCtl",
                          satisfied_by_kind="PartUsage", satisfied_by_types=["P::LightController"],
                          satisfied_by_resolved=True),
        ],
        verify=[ParsedVerify(verification_case="P::t", requirement=f"P::{i}", requirement_resolved=True)
                for i in ("SC-F01", "SC-N08")])
    res = ValidationResult(validator="t", valid=valid, syntax_ok=True, model=sm)
    return score_model("c", REF, pred, res)


def test_score_model_strict():
    s = _scored()
    assert s.extraction_precision == 0.75 and s.extraction_recall == 1.0
    assert abs(s.classification_accuracy - 2 / 3) < 1e-9
    assert s.sat["pred_pairs"] == 3 and s.sat["correct_pairs"] == 2
    assert abs(s.sat["recall"] - 2 / 3) < 1e-9
    assert s.incorrect_satisfy == 1
    # verification: SC-N08 is not verifiable -> 1 of 2 predicted correct; 1 of 2 verifiable hit
    assert s.ver["precision"] == 0.5 and s.ver["recall"] == 0.5
    assert abs(s.ver["coverage"] - 2 / 3) < 1e-9


def test_invalid_models_contribute_no_links_in_strict_view():
    s = _scored(valid=False)
    assert s.sat["pred_pairs"] == 0 and s.sat["recall"] == 0
    assert s.sat_parsed["pred_pairs"] == 3


def test_shared_alias_maps_to_all_components_listing_it():
    from req2sysml.evaluation.dataset import RefComponent
    from req2sysml.evaluation.matching import map_satisfier_all

    comps = [RefComponent(key="daylight_sensor", aliases=["daylight sensor", "environment sensor unit"]),
             RefComponent(key="co2_sensor", aliases=["co2 sensor", "environment sensor unit"]),
             RefComponent(key="lighting_controller", aliases=["lighting controller"])]
    assert map_satisfier_all("P::Sys::environmentSensorUnit", [], comps) == ["daylight_sensor", "co2_sensor"]
    assert map_satisfier_all("P::Sys::lightingController", [], comps) == ["lighting_controller"]
