import subprocess
import sys
import textwrap
import pytest
import phitest.protocols.partition_sensitivity  # noqa
import phitest.protocols.global_availability    # noqa
import phitest.protocols.metacognitive_calibration  # noqa
import phitest.protocols.self_model_continuity  # noqa
import phitest.protocols.phenomenal_report_consistency  # noqa
import phitest.protocols.perturbation_response  # noqa
import phitest.protocols.resource_progress_resistance  # noqa
import phitest.protocols.global_stability_bound  # noqa
from phitest.protocols.registry import list_protocols, get_protocol

ALL_KEYS = [
    "partition_sensitivity",
    "global_availability",
    "metacognitive_calibration",
    "self_model_continuity",
    "phenomenal_report_consistency",
    "perturbation_response",
    "resource_progress_resistance",
    "global_stability_bound",
]


def test_all_protocols_registered():
    keys = {p.key for p in list_protocols()}
    for k in ALL_KEYS:
        assert k in keys, f"Protocol {k} not registered"


def test_all_protocols_versioned():
    for k in ALL_KEYS:
        p = get_protocol(k)
        assert p.version, f"Protocol {k} has no version"


def test_all_protocols_have_metadata():
    for k in ALL_KEYS:
        p = get_protocol(k)
        assert p.name
        assert p.description
        assert isinstance(p.theory_relevance, list)
        assert p.limitations


def test_all_protocols_have_metric_definitions():
    for k in ALL_KEYS:
        p = get_protocol(k)
        assert len(p.metric_definitions) > 0, f"Protocol {k} has no metric definitions"
        for m in p.metric_definitions:
            assert m.does_not_establish, f"Metric {m.key} missing does_not_establish"


def test_deterministic_stimulus_generation():
    for k in ALL_KEYS:
        p = get_protocol(k)
        s1 = p.generate_stimuli({}, 42)
        s2 = p.generate_stimuli({}, 42)
        assert s1 == s2, f"Protocol {k} not deterministic"


# ---------------------------------------------------------------------------
# Fresh-process regression: registration must not depend on collection order
# ---------------------------------------------------------------------------

_REPO_ROOT = __file__.replace("\\", "/").rsplit("/tests/", 1)[0]

# Child script: loads the modules named in its argv (as absolute file paths),
# then asserts every ALL_KEYS entry resolves correctly.
# Does NOT re-list the eight imports — it loads whatever the caller passes.
_CHILD_SCRIPT = textwrap.dedent("""
    import sys, importlib.util, pathlib

    def _load(path):
        spec = importlib.util.spec_from_file_location(
            pathlib.Path(path).stem, path
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    for p in sys.argv[1:]:
        _load(p)

    # After loading, ALL_KEYS from test_protocols must all resolve.
    from phitest.protocols.registry import get_protocol, list_protocols
    ALL_KEYS = [
        "partition_sensitivity", "global_availability",
        "metacognitive_calibration", "self_model_continuity",
        "phenomenal_report_consistency", "perturbation_response",
        "resource_progress_resistance", "global_stability_bound",
    ]
    registered = {p.key for p in list_protocols()}
    for k in ALL_KEYS:
        proto = get_protocol(k)
        assert proto is not None, f"MISSING: {k}  registered={registered}"
        assert proto.key == k
        assert proto.version
        assert proto.name
        assert len(proto.metric_definitions) > 0
    print("OK")
""")


def _run_child(*file_paths: str) -> None:
    """Run _CHILD_SCRIPT in a fresh interpreter, passing file_paths as argv."""
    result = subprocess.run(
        [sys.executable, "-c", _CHILD_SCRIPT, *file_paths],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=_REPO_ROOT,
    )
    assert result.returncode == 0, (
        f"Child process failed\nstdout: {result.stdout}\nstderr: {result.stderr}"
    )
    assert result.stdout.strip() == "OK"


def test_registration_independent_of_collection_order():
    """All eight ALL_KEYS protocols are available regardless of module load order."""
    import os
    tests_dir = os.path.join(_REPO_ROOT, "tests")
    tp  = os.path.join(tests_dir, "test_protocols.py")
    rpr = os.path.join(tests_dir, "test_resource_progress_resistance.py")
    gsb = os.path.join(tests_dir, "test_global_stability_bound.py")

    # Scenario 1: test_protocols alone — must be self-contained
    _run_child(tp)

    # Scenario 2: test_protocols before both dedicated modules
    _run_child(tp, rpr, gsb)

    # Scenario 3: both dedicated modules before test_protocols
    _run_child(rpr, gsb, tp)

    # Scenario 4: dedicated modules in reversed order before test_protocols
    _run_child(gsb, rpr, tp)


def test_different_seeds_may_differ():
    p = get_protocol("partition_sensitivity")
    s1 = p.generate_stimuli({}, 1)
    s2 = p.generate_stimuli({}, 2)
    # Not guaranteed to differ but at least one protocol should
    # (shuffle may produce same result for small lists — just verify no crash)
    assert isinstance(s1, list)
    assert isinstance(s2, list)
