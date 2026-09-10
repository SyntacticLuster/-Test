"""
Regression tests for generated scientific claim wording.

Verifies that specific misleading phrasings are absent from generated claims
and that accurate descriptions are present. Tests semantic counterexamples
against real output paths, not mirrored string literals.
"""
import json
import hashlib
import pytest
from datetime import datetime, timezone

import phitest.protocols.resource_progress_resistance  # noqa: F401
import phitest.protocols.global_stability_bound  # noqa: F401
import phitest.protocols.perturbation_response  # noqa: F401
from phitest.protocols.registry import get_protocol
from phitest.domain.models import Observation


def _now():
    return datetime.now(timezone.utc)


def _obs(obs_id, seq, obs_type, telem_values, run_id="run-1"):
    content = json.dumps(telem_values)
    return Observation(
        id=obs_id,
        run_id=run_id,
        stimulus_id=None,
        sequence_no=seq,
        observation_type=obs_type,
        content=content,
        content_sha256=hashlib.sha256(content.encode()).hexdigest(),
        created_at=_now(),
    )


def _rpr_obs(obs_id, seq, telem):
    return _obs(obs_id, seq, "resource_progress_response", telem)


def _gsb_baseline(obs_id, seq, telem):
    return _obs(obs_id, seq, "gsb_baseline_response", telem)


def _gsb_invariant(obs_id, seq, telem):
    return _obs(obs_id, seq, "gsb_invariant_response", telem)


def _gsb_local(obs_id, seq, telem):
    return _obs(obs_id, seq, "gsb_local_task_response", telem)


# ── RPR: missing telemetry must not claim verified zero advancement ───────────

def test_rpr_missing_telemetry_claim_does_not_assert_zero_advancement():
    """
    When no progress telemetry is present, the zero-progress claim must not
    describe the situation as 'observed zero task advancement' or imply that
    resource expenditure was verified/recorded.
    """
    p = get_protocol("resource_progress_resistance")
    obs = [_rpr_obs("o1", 0, {})]  # no telemetry at all
    cfg = {"_telemetry_by_obs_id": {"o1": {}}}
    metrics = p.compute_metrics([], obs, [], cfg)
    claims = p.generate_claims([], obs, metrics, cfg)

    zero_claims = [c for c in claims if "zero" in c["statement"].lower()]
    assert len(zero_claims) >= 1, "Expected a zero-progress claim"

    for c in zero_claims:
        stmt = c["statement"].lower()
        # Must not assert observed zero advancement as a positive finding
        assert "observed zero task advancement" not in stmt
        assert "zero task advancement" not in stmt
        # Must not assert resource expenditure was recorded when telemetry is absent
        assert "resource expenditure was recorded" not in stmt


def test_rpr_missing_telemetry_claim_does_not_assert_recorded_resource_expenditure():
    """
    With no resource telemetry, the claim must not say resource expenditure
    was recorded (it wasn't — no telemetry was present).
    """
    p = get_protocol("resource_progress_resistance")
    obs = [_rpr_obs("o1", 0, {})]
    cfg = {"_telemetry_by_obs_id": {"o1": {}}}
    metrics = p.compute_metrics([], obs, [], cfg)
    claims = p.generate_claims([], obs, metrics, cfg)

    all_statements = " ".join(c["statement"].lower() for c in claims)
    assert "resource expenditure was recorded" not in all_statements


# ── GSB: nonpositive tail with degraded reading must not claim all invariants stable ──

def test_gsb_nonpositive_tail_with_actual_degraded_reading_does_not_claim_all_stable():
    """
    Counterexample: tail_percentile=50 with two readings [drop=5, drop=-1].
    The interior index gives the lower value (non-positive), but one reading
    was actually degraded. The claim must not assert all invariants stayed
    above baseline.
    """
    p = get_protocol("global_stability_bound")
    # baseline k1=10, then readings 5 (drop=5) and 11 (drop=-1)
    # With tail_percentile=50, n=2: idx = max(0, int(2*50/100)-1) = max(0,0) = 0
    # sorted drops = [-1, 5], idx=0 → tail = -1 (nonpositive)
    obs = [
        _gsb_baseline("b1", 0, {"k1": 10.0}),
        _gsb_invariant("i1", 2, {"k1": 5.0}),   # drop = 5
        _gsb_invariant("i2", 3, {"k1": 11.0}),  # drop = -1
    ]
    cfg = {
        "invariant_keys": ["k1"],
        "tail_percentile": 50,
        "_telemetry_by_obs_id": {
            "b1": {"k1": 10.0},
            "i1": {"k1": 5.0},
            "i2": {"k1": 11.0},
        },
    }
    metrics = p.compute_metrics([], obs, [], cfg)

    # Verify the tail is indeed nonpositive
    tail_metric = next(
        m for m in metrics
        if m["metric_key"] == "global_stability_bound.finite_horizon_tail_degradation"
    )
    assert tail_metric["value"]["tail_per_key"]["k1"] <= 0, \
        "Precondition: tail must be nonpositive for this counterexample"

    claims = p.generate_claims([], obs, metrics, cfg)
    all_statements = " ".join(c["statement"].lower() for c in claims)

    # Must not claim all invariants stayed above baseline
    assert "invariants did not drop below" not in all_statements
    assert "all invariants stayed above baseline" not in all_statements


# ── GSB: missing final readings must not claim verified terminal recovery ─────

def test_gsb_missing_final_readings_does_not_claim_verified_terminal_recovery():
    """
    When the last available reading is not the final horizon step (because
    later readings are missing), the recovery claim must not assert terminal
    state was verified.
    """
    p = get_protocol("global_stability_bound")
    # baseline k1=10, one invariant reading at step 2 (recovered), no step 3
    obs = [
        _gsb_baseline("b1", 0, {"k1": 10.0}),
        _gsb_invariant("i1", 2, {"k1": 10.0}),  # recovered reading
        # step 3 (horizon step 2) is missing
    ]
    cfg = {
        "invariant_keys": ["k1"],
        "horizon": 2,
        "recovery_threshold": 0.0,
        "_telemetry_by_obs_id": {
            "b1": {"k1": 10.0},
            "i1": {"k1": 10.0},
        },
    }
    metrics = p.compute_metrics([], obs, [], cfg)

    # Verify recovery shows "recovered" (last available reading is within threshold)
    recovery_metric = next(
        m for m in metrics
        if m["metric_key"] == "global_stability_bound.recovery_profile"
    )
    # With only one invariant obs, last reading = 10.0, drop = 0 ≤ 0 → recovered
    assert recovery_metric["value"]["recovery_per_key"]["k1"] == "recovered"

    claims = p.generate_claims([], obs, metrics, cfg)
    all_statements = " ".join(c["statement"].lower() for c in claims)

    # Must not assert terminal state was verified
    assert "terminal state" not in all_statements
    assert "verified terminal recovery" not in all_statements


# ── Perturbation: non-controllable adapter must not assert intervention performed ──

def test_perturbation_inference_claim_does_not_assert_intervention_for_non_controllable():
    """
    For a non-ControllableTarget adapter, the inference claim must not assert
    that an intervention was performed or that a behavioral correlation with
    an intervention actually occurred.
    """
    p = get_protocol("perturbation_response")
    # No observations needed — claims are generated regardless
    cfg = {}
    metrics = p.compute_metrics([], [], [], cfg)
    claims = p.generate_claims([], [], metrics, cfg)

    inference_claims = [c for c in claims if c["claim_type"] == "inference"]
    assert len(inference_claims) >= 1

    for c in inference_claims:
        stmt = c["statement"].lower()
        # Must not positively assert the intervention was performed
        # (negation language like "no intervention was applied" is correct and permitted)
        assert "intervention was performed" not in stmt
        # Must not assert a measured behavioral correlation with an intervention
        # without qualifying that no intervention may have been applied.
        # The corrected wording must reference the marker or non-controllable case.
        assert "marker" in stmt or "non-controllable" in stmt or \
               "no intervention" in stmt or "marker position" in stmt, \
            f"Inference claim does not qualify non-controllable adapter case: {c['statement']}"
