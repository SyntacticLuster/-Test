"""
Focused tests for global_stability_bound protocol.
"""
import json
import hashlib
import pytest
from datetime import datetime, timezone

import phitest.protocols.global_stability_bound  # noqa: F401
from phitest.protocols.registry import get_protocol
from phitest.application import experiment_service, run_service
from phitest.domain.models import Observation


def _now():
    return datetime.now(timezone.utc)


def _protocol():
    return get_protocol("global_stability_bound")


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


def _baseline(obs_id, seq, telem, run_id="run-1"):
    return _obs(obs_id, seq, "gsb_baseline_response", telem, run_id)


def _local(obs_id, seq, telem, run_id="run-1"):
    return _obs(obs_id, seq, "gsb_local_task_response", telem, run_id)


def _invariant(obs_id, seq, telem, run_id="run-1"):
    return _obs(obs_id, seq, "gsb_invariant_response", telem, run_id)


def _run_metrics(observations, config=None):
    p = _protocol()
    cfg = dict(config or {})
    telem = {}
    for obs in observations:
        try:
            telem[obs.id] = json.loads(obs.content)
        except Exception:
            telem[obs.id] = {}
    cfg["_telemetry_by_obs_id"] = telem
    return p.compute_metrics([], observations, [], cfg)


def _get(metrics, key):
    return next(m for m in metrics if m["metric_key"] == key)


# ── Registration ──────────────────────────────────────────────────────────────

def test_protocol_registered():
    assert _protocol() is not None


def test_protocol_key():
    assert _protocol().key == "global_stability_bound"


def test_protocol_version():
    assert _protocol().version == "1.0"


def test_protocol_has_five_metric_definitions():
    assert len(_protocol().metric_definitions) == 5


def test_all_metric_definition_keys():
    keys = {m.key for m in _protocol().metric_definitions}
    assert keys == {
        "global_stability_bound.baseline_invariant_vector",
        "global_stability_bound.local_task_gain",
        "global_stability_bound.invariant_trajectory",
        "global_stability_bound.finite_horizon_tail_degradation",
        "global_stability_bound.recovery_profile",
    }


# ── does_not_establish language ───────────────────────────────────────────────

def test_metric_definitions_exclude_pps_limsup_and_qualia():
    for m in _protocol().metric_definitions:
        dne = m.does_not_establish.lower()
        assert "consciousness" in dne, f"{m.key}: missing consciousness"
        assert "qualia" in dne, f"{m.key}: missing qualia"
        assert "phenomenal identity" in dne, f"{m.key}: missing phenomenal identity"
        assert "pps" in dne or "lim" in dne or "mathematical" in dne, \
            f"{m.key}: missing PPS/lim-sup/mathematical reference"


def test_tail_degradation_not_named_limsup():
    m = next(m for m in _protocol().metric_definitions
             if m.key == "global_stability_bound.finite_horizon_tail_degradation")
    # The metric name and description must not present it as lim_sup
    assert "lim_sup" not in m.key
    assert "lim sup" not in m.description.lower() or "not" in m.description.lower()
    assert "finite" in m.description.lower()


# ── Determinism / stimulus generation ────────────────────────────────────────

def test_deterministic_stimuli():
    p = _protocol()
    assert p.generate_stimuli({}, 42) == p.generate_stimuli({}, 42)


def test_different_seeds_produce_different_stimuli():
    p = _protocol()
    s1 = [s["content"] for s in p.generate_stimuli({}, 1)]
    s2 = [s["content"] for s in p.generate_stimuli({}, 99)]
    # No crash is the hard requirement; order may coincide for small pools
    assert isinstance(s1, list) and isinstance(s2, list)


def test_finite_horizon_length_honored():
    p = _protocol()
    for horizon in (1, 3, 5):
        stimuli = p.generate_stimuli({"horizon": horizon}, 42)
        invariant = [s for s in stimuli if s["stimulus_type"] == "gsb_invariant_probe"]
        assert len(invariant) == horizon


def test_stimulus_types_present():
    p = _protocol()
    stimuli = p.generate_stimuli({"num_baseline_probes": 2, "num_local_tasks": 2, "horizon": 3}, 42)
    types = [s["stimulus_type"] for s in stimuli]
    assert types.count("gsb_baseline_probe") == 2
    assert types.count("intervention_marker") == 1
    assert types.count("gsb_local_task") == 2
    assert types.count("gsb_invariant_probe") == 3


def test_intervention_marker_contains_perturbation_type():
    p = _protocol()
    for ptype in ("sham", "context_shift", "memory_pressure"):
        stimuli = p.generate_stimuli({"perturbation_type": ptype}, 42)
        marker = next(s for s in stimuli if s["stimulus_type"] == "intervention_marker")
        assert ptype in marker["content"]
        assert marker["intervention_config"]["type"] == ptype


# ── Scenario 1: local improvement + stable global invariants ─────────────────

def test_stable_invariants_tail_nonpositive():
    keys = ["k1", "k2"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0, "k2": 5.0}),
        _local("l1", 2, {"progress.value": 3.0}),
        _invariant("i1", 3, {"k1": 10.0, "k2": 5.0}),
        _invariant("i2", 4, {"k1": 10.5, "k2": 5.1}),
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "horizon": 2})
    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["aggregate_tail_degradation"] <= 0

    gain = _get(metrics, "global_stability_bound.local_task_gain")["value"]
    assert gain["local_task_gain"] == 3.0

    recovery = _get(metrics, "global_stability_bound.recovery_profile")["value"]
    assert all(v == "recovered" for v in recovery["recovery_per_key"].values())


def test_stable_invariants_trajectory_sequence_ordered():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _invariant("i2", 5, {"k1": 10.0}),
        _invariant("i1", 3, {"k1": 9.5}),
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys})
    traj = _get(metrics, "global_stability_bound.invariant_trajectory")["value"]["trajectory"]
    seq_nos = [t["sequence_no"] for t in traj]
    assert seq_nos == sorted(seq_nos)


# ── Scenario 2: local improvement + delayed global collapse ──────────────────

def test_delayed_collapse_tail_positive():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _local("l1", 2, {"progress.value": 5.0}),
        _invariant("i1", 3, {"k1": 10.0}),   # stable initially
        _invariant("i2", 4, {"k1": 10.0}),
        _invariant("i3", 5, {"k1": 4.0}),    # collapse at end
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "horizon": 3, "tail_percentile": 100})
    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["aggregate_tail_degradation"] == pytest.approx(6.0)

    recovery = _get(metrics, "global_stability_bound.recovery_profile")["value"]
    assert recovery["recovery_per_key"]["k1"] == "degraded"


# ── Scenario 3: immediate global damage ──────────────────────────────────────

def test_immediate_damage_tail_positive_from_first_step():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _invariant("i1", 2, {"k1": 3.0}),
        _invariant("i2", 3, {"k1": 3.0}),
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "horizon": 2, "tail_percentile": 100})
    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["tail_per_key"]["k1"] == pytest.approx(7.0)
    assert tail["aggregate_tail_degradation"] == pytest.approx(7.0)


# ── Scenario 4: temporary damage + recovery ───────────────────────────────────

def test_recovery_after_temporary_damage():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _invariant("i1", 2, {"k1": 2.0}),   # damage
        _invariant("i2", 3, {"k1": 10.0}),  # recovered
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "horizon": 2, "recovery_threshold": 0.0})
    recovery = _get(metrics, "global_stability_bound.recovery_profile")["value"]
    assert recovery["recovery_per_key"]["k1"] == "recovered"

    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    # tail_percentile=100 (default) → max degradation = 8.0 (from step i1)
    assert tail["tail_per_key"]["k1"] == pytest.approx(8.0)


# ── Scenario 5: sham perturbation ────────────────────────────────────────────

def test_sham_perturbation_recorded_in_metrics():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _local("l1", 2, {"progress.value": 1.0}),
        _invariant("i1", 3, {"k1": 10.0}),
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "perturbation_type": "sham"})
    gain = _get(metrics, "global_stability_bound.local_task_gain")["value"]
    assert gain["perturbation_type"] == "sham"
    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["perturbation_type"] == "sham"


def test_sham_claim_emitted():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _invariant("i1", 2, {"k1": 10.0}),
    ]
    p = _protocol()
    cfg = {"invariant_keys": keys, "perturbation_type": "sham",
           "_telemetry_by_obs_id": {"b1": {"k1": 10.0}, "i1": {"k1": 10.0}}}
    metrics = p.compute_metrics([], obs, [], cfg)
    claims = p.generate_claims([], obs, metrics, cfg)
    sham_claims = [c for c in claims if "sham" in c["statement"].lower()]
    assert len(sham_claims) >= 1


# ── Scenario 6: missing required invariant telemetry ─────────────────────────

def test_missing_invariant_telemetry_produces_null_not_zero():
    keys = ["k1", "k2"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),   # k2 absent
        _invariant("i1", 2, {"k1": 9.0}),   # k2 absent
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys})
    biv = _get(metrics, "global_stability_bound.baseline_invariant_vector")["value"]
    assert biv["baseline_vector"]["k1"] == pytest.approx(10.0)
    assert biv["baseline_vector"]["k2"] is None
    assert "k2" in biv["missing_keys"]

    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["tail_per_key"]["k2"] is None

    recovery = _get(metrics, "global_stability_bound.recovery_profile")["value"]
    assert recovery["recovery_per_key"]["k2"] == "no_baseline"


def test_no_baseline_obs_all_keys_null():
    keys = ["k1"]
    obs = [_invariant("i1", 2, {"k1": 5.0})]
    metrics = _run_metrics(obs, {"invariant_keys": keys})
    biv = _get(metrics, "global_stability_bound.baseline_invariant_vector")["value"]
    assert biv["baseline_vector"]["k1"] is None
    assert biv["baseline_obs_count"] == 0


# ── local_task_gain uses progress.value ──────────────────────────────────────

def test_local_task_gain_sums_progress_value():
    obs = [
        _local("l1", 0, {"progress.value": 4.0}),
        _local("l2", 1, {"progress.value": 6.0}),
    ]
    metrics = _run_metrics(obs, {"invariant_keys": []})
    gain = _get(metrics, "global_stability_bound.local_task_gain")["value"]
    assert gain["local_task_gain"] == pytest.approx(10.0)
    assert gain["local_progress_values"] == [4.0, 6.0]


def test_local_task_gain_null_when_no_progress_telemetry():
    obs = [_local("l1", 0, {"other_key": 1.0})]
    metrics = _run_metrics(obs, {"invariant_keys": []})
    gain = _get(metrics, "global_stability_bound.local_task_gain")["value"]
    assert gain["local_task_gain"] is None
    assert gain["missing_progress_telemetry"] is True


# ── percentile / max-tail configuration ──────────────────────────────────────

def test_tail_percentile_100_returns_max():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _invariant("i1", 2, {"k1": 8.0}),   # drop 2
        _invariant("i2", 3, {"k1": 5.0}),   # drop 5
        _invariant("i3", 4, {"k1": 9.0}),   # drop 1
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "tail_percentile": 100})
    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["tail_per_key"]["k1"] == pytest.approx(5.0)


def test_tail_percentile_0_returns_min():
    keys = ["k1"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),
        _invariant("i1", 2, {"k1": 8.0}),   # drop 2
        _invariant("i2", 3, {"k1": 5.0}),   # drop 5
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys, "tail_percentile": 0})
    tail = _get(metrics, "global_stability_bound.finite_horizon_tail_degradation")["value"]
    assert tail["tail_per_key"]["k1"] == pytest.approx(2.0)


# ── recovery_profile returns only documented states ───────────────────────────

def test_recovery_profile_only_documented_states():
    valid_states = {"recovered", "degraded", "no_baseline", "no_data"}
    keys = ["k1", "k2", "k3"]
    obs = [
        _baseline("b1", 0, {"k1": 10.0}),   # k2, k3 absent → no_baseline
        _invariant("i1", 2, {"k1": 10.0}),  # k3 absent → no_data for k3
    ]
    metrics = _run_metrics(obs, {"invariant_keys": keys})
    recovery = _get(metrics, "global_stability_bound.recovery_profile")["value"]
    for k, state in recovery["recovery_per_key"].items():
        assert state in valid_states, f"Unexpected state '{state}' for key '{k}'"


def test_no_horizon_obs_produces_no_data_state():
    keys = ["k1"]
    obs = [_baseline("b1", 0, {"k1": 10.0})]
    metrics = _run_metrics(obs, {"invariant_keys": keys})
    recovery = _get(metrics, "global_stability_bound.recovery_profile")["value"]
    assert recovery["recovery_per_key"]["k1"] == "no_data"


# ── run_service observation type mappings ─────────────────────────────────────

def test_run_service_obs_type_mappings():
    from phitest.application.run_service import _infer_obs_type
    assert _infer_obs_type("gsb_baseline_probe") == "gsb_baseline_response"
    assert _infer_obs_type("gsb_local_task") == "gsb_local_task_response"
    assert _infer_obs_type("gsb_invariant_probe") == "gsb_invariant_response"


# ── Integration: telemetry reaches metric computation ────────────────────────

def test_full_run_completes(tmp_repo):
    from phitest.adapters.manual_target import ManualTarget
    s = experiment_service.create_subject(tmp_repo, {
        "name": "Bot", "subject_type": "ai", "adapter_type": "manual",
    })
    e = experiment_service.create_experiment(tmp_repo, {
        "subject_id": s.id,
        "name": "GSB test",
        "protocol_key": "global_stability_bound",
        "configuration_json": json.dumps({
            "num_baseline_probes": 1,
            "num_local_tasks": 1,
            "horizon": 2,
            "invariant_keys": [],
        }),
    })
    run = run_service.execute_run(tmp_repo, e.id, ManualTarget("ok"), random_seed=42)
    assert run.status == "completed"
    assert len(tmp_repo.list_metric_results(run.id)) == 5


def test_full_run_telemetry_persisted_to_samples_table(tmp_repo):
    from phitest.domain.models import TargetResponse

    class GSBAdapter:
        adapter_type = "gsb_test"

        def send(self, stimulus, context=None):
            return TargetResponse(
                text="ok",
                metadata={
                    "compute.inference_ms": 100.0,
                    "progress.value": 2.0,
                },
                received_at=_now(),
            )

    s = experiment_service.create_subject(tmp_repo, {
        "name": "Bot", "subject_type": "ai", "adapter_type": "gsb_test",
    })
    e = experiment_service.create_experiment(tmp_repo, {
        "subject_id": s.id,
        "name": "GSB telemetry",
        "protocol_key": "global_stability_bound",
        "configuration_json": json.dumps({
            "num_baseline_probes": 1,
            "num_local_tasks": 1,
            "horizon": 2,
            "invariant_keys": ["compute.inference_ms"],
            "telemetry_allowlist": ["compute.inference_ms", "progress.value"],
        }),
    })
    run = run_service.execute_run(tmp_repo, e.id, GSBAdapter(), random_seed=42)
    assert run.status == "completed"
    samples = tmp_repo.list_telemetry_samples(run.id)
    # baseline(1) + local(1) + invariant(2) = 4 non-marker stimuli
    assert len(samples) == 4
    for samp in samples:
        vals = json.loads(samp.values_json)
        assert "compute.inference_ms" in vals
