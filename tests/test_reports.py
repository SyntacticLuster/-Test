import json
import pytest
import phitest.protocols.partition_sensitivity  # noqa: F401 — registers protocol
import phitest.protocols.global_availability  # noqa: F401
import phitest.protocols.metacognitive_calibration  # noqa: F401
import phitest.protocols.self_model_continuity  # noqa: F401
import phitest.protocols.phenomenal_report_consistency  # noqa: F401
import phitest.protocols.perturbation_response  # noqa: F401
from phitest.application import experiment_service, run_service, report_service
from phitest.adapters.manual_target import ManualTarget
from phitest.domain.models import EvidenceClaim
from phitest.protocols.registry import ProtocolDefinition, register
from datetime import datetime, timezone

FORBIDDEN_FIELDS = [
    "qualia_detected", "qualia detected",
    "consciousness_probability", "consciousness probability",
    "consciousness score", "sentience score", "sentience gauge",
    "consciousness meter", "agi score",
    "phenomenal_experience_confirmed", "agi_score",
    "conscious = true",
]


def _run_and_report(repo, protocol_key="partition_sensitivity"):
    s = experiment_service.create_subject(repo, {
        "name": "Bot", "subject_type": "ai", "adapter_type": "manual",
    })
    e = experiment_service.create_experiment(repo, {
        "subject_id": s.id, "name": "E", "protocol_key": protocol_key,
        "theory_keys_json": '["integration"]',
    })
    adapter = ManualTarget("response")
    run = run_service.execute_run(repo, e.id, adapter, random_seed=42)
    return report_service.generate_report(repo, run.id)


def test_report_generated(tmp_repo):
    report = _run_and_report(tmp_repo)
    assert report["run"] is not None
    assert report["epistemic_boundary"]


def test_report_has_epistemic_boundary(tmp_repo):
    report = _run_and_report(tmp_repo)
    boundary = report["epistemic_boundary"]
    assert "phenomenal consciousness" in boundary.lower()
    assert "qualia" in boundary.lower()
    assert "do not constitute" in boundary.lower()


def test_report_no_forbidden_fields(tmp_repo):
    report = _run_and_report(tmp_repo)
    report_str = json.dumps(report, default=str).lower()
    for field in FORBIDDEN_FIELDS:
        assert field not in report_str, f"Forbidden field found in report: {field}"


def test_claims_preserve_epistemic_type(tmp_repo):
    report = _run_and_report(tmp_repo)
    claims = report["claims"]
    allowed_types = {
        "observation", "operational_metric", "theory_prediction",
        "inference", "self_report", "unresolved",
    }
    for c in claims:
        assert c.claim_type in allowed_types, f"Invalid claim type: {c.claim_type}"


def test_self_reports_not_labeled_phenomenal_evidence(tmp_repo):
    report = _run_and_report(tmp_repo, "phenomenal_report_consistency")
    self_reports = report["self_reports"]
    for c in self_reports:
        assert "phenomenal experience" not in c.statement.lower() or \
               "not" in c.statement.lower() or "classified as" in c.statement.lower()


def test_no_consciousness_verdict_in_claims(tmp_repo):
    report = _run_and_report(tmp_repo)
    for c in report["claims"]:
        stmt = c.statement.lower()
        assert "conscious = true" not in stmt
        assert "qualia detected" not in stmt
        assert "consciousness probability" not in stmt


def test_report_all_six_protocols(tmp_repo):
    protocols = [
        "partition_sensitivity", "global_availability",
        "metacognitive_calibration", "self_model_continuity",
        "phenomenal_report_consistency", "perturbation_response",
    ]
    s = experiment_service.create_subject(tmp_repo, {
        "name": "Bot", "subject_type": "ai", "adapter_type": "manual",
    })
    for pk in protocols:
        e = experiment_service.create_experiment(tmp_repo, {
            "subject_id": s.id, "name": f"E-{pk}", "protocol_key": pk,
        })
        adapter = ManualTarget("response")
        run = run_service.execute_run(repo=tmp_repo, experiment_id=e.id,
                                      adapter=adapter, random_seed=42)
        report = report_service.generate_report(tmp_repo, run.id)
        report_str = json.dumps(report, default=str).lower()
        for field in FORBIDDEN_FIELDS:
            assert field not in report_str, \
                f"Forbidden field '{field}' in report for protocol {pk}"


# ---------------------------------------------------------------------------
# Stage 1 regression tests — conservative prediction-outcome reporting
# ---------------------------------------------------------------------------

# Test double: protocol that emits a weak inference and a moderate theory_prediction
class _StubProtocol(ProtocolDefinition):
    def generate_stimuli(self, config, seed):
        return [{"sequence_no": 0, "stimulus_type": "baseline_task", "content": "stub"}]

    def compute_metrics(self, stimuli, observations, interventions, config):
        return []

    def generate_claims(self, stimuli, observations, metrics, config):
        return [
            {
                "claim_type": "inference",
                "theory_key": "integration",
                "statement": "Stub methodological caution.",
                "confidence_label": "weak",
            },
            {
                "claim_type": "theory_prediction",
                "theory_key": "integration",
                "statement": "Stub moderate theory prediction.",
                "confidence_label": "moderate",
            },
            {
                "claim_type": "theory_prediction",
                "theory_key": "integration",
                "statement": "Stub strong theory prediction.",
                "confidence_label": "strong",
            },
        ]


_stub_protocol = register(_StubProtocol(
    key="_stub_stage1",
    version="0.test",
    name="Stub Stage1",
    description="Test double for Stage 1 regression.",
    theory_relevance=["integration"],
    required_capabilities=["text_response"],
    stimulus_description="stub",
    intervention_sequence=[],
    metric_definitions=[],
    limitations="Test double only.",
))


# Test double: protocol that emits a claim with a populated evidence_json
class _EvidenceJsonProtocol(ProtocolDefinition):
    def generate_stimuli(self, config, seed):
        return [{"sequence_no": 0, "stimulus_type": "baseline_task", "content": "ej"}]

    def compute_metrics(self, stimuli, observations, interventions, config):
        return []

    def generate_claims(self, stimuli, observations, metrics, config):
        return [
            {
                "claim_type": "observation",
                "statement": "Claim with supplied evidence_json.",
                "evidence_json": '{"obs_ids": ["abc123"]}',
                "confidence_label": "not_applicable",
            },
            {
                "claim_type": "observation",
                "statement": "Claim with omitted evidence_json.",
                "confidence_label": "not_applicable",
            },
        ]


_ej_protocol = register(_EvidenceJsonProtocol(
    key="_stub_evidence_json",
    version="0.test",
    name="Stub EvidenceJson",
    description="Test double for evidence_json transport.",
    theory_relevance=[],
    required_capabilities=["text_response"],
    stimulus_description="stub",
    intervention_sequence=[],
    metric_definitions=[],
    limitations="Test double only.",
))


def _run_and_report_protocol(repo, protocol_key):
    s = experiment_service.create_subject(repo, {
        "name": "Bot", "subject_type": "ai", "adapter_type": "manual",
    })
    e = experiment_service.create_experiment(repo, {
        "subject_id": s.id, "name": "E", "protocol_key": protocol_key,
    })
    adapter = ManualTarget("response")
    run = run_service.execute_run(repo, e.id, adapter, random_seed=42)
    assert run.status == "completed", f"Run failed: {run.failure_reason}"
    return report_service.generate_report(repo, run.id)


# 1. Weak inference is not contradicted solely because confidence is weak.
def test_weak_inference_not_contradicted(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "_stub_stage1")
    contradicted = report["contradicted_predictions"]
    assert contradicted == [], (
        f"Expected no contradicted predictions; got {[c.statement for c in contradicted]}"
    )


# 2. Moderate and strong theory_prediction claims remain unsupported without evaluated evidence.
def test_theory_predictions_not_supported(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "_stub_stage1")
    supported = report["supported_predictions"]
    assert supported == [], (
        f"Expected no supported predictions; got {[c.statement for c in supported]}"
    )


# 3. Varying confidence, theory metadata, and opaque evidence payload never produces
#    a supported or contradicted outcome. Positive evaluation path is deferred.
def test_no_outcome_regardless_of_confidence_or_metadata(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "_stub_stage1")
    assert report["supported_predictions"] == []
    assert report["contradicted_predictions"] == []
    # Positive evaluation path is deferred — no fixture for it here.


# 4. The actual PerturbationResponseProtocol methodological warning is visible
#    outside both supported and contradicted sections.
def test_perturbation_methodological_warning_visible(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "perturbation_response")
    assert report["supported_predictions"] == []
    assert report["contradicted_predictions"] == []
    inferences = report["methodological_inferences"]
    assert any("correlation" in c.statement.lower() for c in inferences), (
        "Perturbation methodological caution not found in methodological_inferences"
    )


# 5. Producer-supplied evidence_json survives execute_run, SQLite retrieval, and
#    generate_report unchanged. Omitted field retains legacy empty-object default.
#    Boundary regression test — not proof that built-in protocols generate linked evaluations.
def test_evidence_json_transport_boundary(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "_stub_evidence_json")
    assert report["run"].status == "completed"
    claims = report["claims"]
    assert len(claims) == 2, f"Expected 2 claims, got {len(claims)}"
    supplied = next(c for c in claims if "supplied" in c.statement)
    omitted = next(c for c in claims if "omitted" in c.statement)
    assert supplied.evidence_json == '{"obs_ids": ["abc123"]}', (
        f"Supplied evidence_json was not preserved: {supplied.evidence_json!r}"
    )
    assert omitted.evidence_json == "{}", (
        f"Omitted evidence_json should default to '{{}}': {omitted.evidence_json!r}"
    )


# 6. Render the real report.html template and assert outcome-section membership
#    agrees with report data. Inspect section contents, not merely text occurrence.
def test_report_html_outcome_sections(tmp_repo):
    from jinja2 import Environment, FileSystemLoader
    from pathlib import Path
    from phitest.config import TEMPLATES_DIR

    report = _run_and_report_protocol(tmp_repo, "_stub_stage1")
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))
    template = env.get_template("report.html")
    html = template.render(request=None, **report)

    # supported and contradicted sections must show "None established."
    import re
    supported_section = re.search(
        r'id="supported-predictions".*?</section>', html, re.DOTALL
    )
    contradicted_section = re.search(
        r'id="contradicted-predictions".*?</section>', html, re.DOTALL
    )
    assert supported_section, "supported-predictions section not found"
    assert contradicted_section, "contradicted-predictions section not found"
    assert "None established." in supported_section.group(), (
        "Supported section should show 'None established.' when empty"
    )
    assert "None established." in contradicted_section.group(), (
        "Contradicted section should show 'None established.' when empty"
    )

    # unevaluated predictions section must contain the stub theory prediction statements
    unevaluated_section = re.search(
        r'id="unevaluated-predictions".*?</section>', html, re.DOTALL
    )
    assert unevaluated_section, "unevaluated-predictions section not found"
    assert "Stub moderate theory prediction." in unevaluated_section.group()
    assert "Stub strong theory prediction." in unevaluated_section.group()

    # methodological inferences section must contain the stub inference
    inferences_section = re.search(
        r'id="methodological-inferences".*?</section>', html, re.DOTALL
    )
    assert inferences_section, "methodological-inferences section not found"
    assert "Stub methodological caution." in inferences_section.group()


# 7. Existing forbidden-verdict checks continue to pass for report data and rendered output.
def test_forbidden_verdict_report_data_stage1(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "_stub_stage1")
    report_str = json.dumps(report, default=str).lower()
    for field in FORBIDDEN_FIELDS:
        assert field not in report_str, f"Forbidden field in report data: {field}"


def test_forbidden_verdict_rendered_html_stage1(tmp_repo):
    from jinja2 import Environment, FileSystemLoader
    from phitest.config import TEMPLATES_DIR

    report = _run_and_report_protocol(tmp_repo, "_stub_stage1")
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))
    html = env.get_template("report.html").render(request=None, **report).lower()
    for field in FORBIDDEN_FIELDS:
        assert field not in html, f"Forbidden field in rendered HTML: {field}"


# 8. Existing unrelated report behavior remains unchanged.
def test_existing_report_keys_present(tmp_repo):
    report = _run_and_report_protocol(tmp_repo, "perturbation_response")
    for key in ("subject", "experiment", "protocol", "run", "stimuli", "observations",
                "metrics", "claims", "unresolved_predictions", "self_reports",
                "audit_chain_valid", "audit_chain_message", "epistemic_boundary",
                "limitations", "supported_predictions", "contradicted_predictions"):
        assert key in report, f"Expected key missing from report: {key}"
