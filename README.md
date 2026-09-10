# ɸTest

[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)

A standalone, local-first research framework for conducting falsification-oriented experiments on artificial systems with respect to theories and observable correlates associated with consciousness, self-modeling, integration, metacognition, memory continuity, and phenomenal-report behavior.

---

## Epistemic boundary

> ΦTest records behavioral, computational, causal, and self-report evidence under defined experimental protocols. These observations may support or challenge predictions associated with theories of consciousness, but they **do not constitute** direct observation or proof of phenomenal consciousness or qualia.

ɸTest does **not**:
- claim to detect consciousness
- prove or disprove consciousness
- measure qualia directly
- produce a binary "conscious / not conscious" verdict
- implement canonical IIT Φ
- connect to any cloud service or external API by default (the server binds to loopback; `HTTPJsonTarget` accepts any http/https URL configured by the researcher)

A system saying "I experience red" is evidence of a **self-report**, not direct evidence of phenomenal experience. Built-in protocols and report grouping preserve this distinction: self-report claims are not promoted by built-in reporting to direct phenomenal evidence. Arbitrary claim labeling by custom code or arbitrary target text is not universally validated.

---

## What ɸTest does

ɸTest collects observations with deterministic stimulus generation, records responses, computes explicitly defined operational metrics, and produces structured reports grouping evidence by type.

Evidence uses six intended claim types — a convention enforced by built-in protocol code and contributor requirements, not by a SQL vocabulary CHECK constraint:

| Type | Meaning |
|------|---------|
| `observation` | Directly recorded output from the target system |
| `operational_metric` | Derived measurement with explicit definition and version |
| `theory_prediction` | Prediction associated with a named theoretical family — unevaluated in V1 |
| `inference` | Methodological caution or interpretive note |
| `self_report` | Target statement about its own state — never promoted to phenomenal evidence |
| `unresolved` | Proposition the experiment cannot establish |

In V1: `supported_predictions` and `contradicted_predictions` are always empty; `theory_prediction` claims are recorded but not evaluated against outcomes; there is no automated prediction evaluator and no `untestable` outcome type.

---

## Protocols

| Key | Name |
|-----|------|
| `partition_sensitivity` | Partition Sensitivity |
| `global_availability` | Global Availability |
| `metacognitive_calibration` | Metacognitive Calibration |
| `self_model_continuity` | Self-Model Continuity |
| `phenomenal_report_consistency` | Phenomenal-Report Consistency |
| `perturbation_response` | Perturbation Response |

---

## Architecture

```
app.py                      FastAPI routes
src/phitest/
  config.py                 Environment-based configuration
  domain/                   Pure domain models, enums, errors
  ports/                    Repository and TargetAdapter protocols
  adapters/                 SQLiteRepository, ManualTarget, HTTPJsonTarget
  application/              experiment_service, run_service, report_service, audit_service
  theories/                 Theory registry (integration, global_availability, metacognition, self_model)
  protocols/                Six experimental protocols
migrations/                 Explicit SQL migrations
templates/                  Jinja2 HTML templates
static/                     CSS
tests/                      pytest test suite
docs/                       Scientific contract, architecture, metric definitions
```

Dependency direction: `domain ← ports ← application ← adapters ← app.py`

The application layer imports domain models, port protocols, configuration, and protocol/theory registries. It does not directly import the SQLite or HTTP adapter implementations. Domain models use Pydantic.

---

## Installation

Requires Python 3.12+ and Linux/WSL.

```bash
python3.12 -m venv venv-wsl
source venv-wsl/bin/activate
pip install -e ".[dev]"
```

---

## Running locally

```bash
source venv-wsl/bin/activate
uvicorn app:app --reload --port 9092
```

Then open http://localhost:9092

---

## Running tests

```bash
source venv-wsl/bin/activate
pytest -q
```

Run the suite and check the output for the current count.

---

## Minimal example workflow

1. Open http://localhost:9092
2. Create a subject (the AI system under test)
3. Create an experiment — choose a protocol and optionally associate theory families
4. Execute the run — ɸTest sends stimuli to the target adapter and records all responses
5. View the report — observations, metrics, evidence claims, and the epistemic boundary statement

For automated targets, set `PHITEST_TARGET_TOKEN` in your environment and configure an `HTTPJsonTarget` adapter pointing to your local endpoint. See `.env.example`.

---

## Evidence and audit model

Every experiment run produces an append-only audit chain:

- Observations, metric results, evidence claims, and telemetry samples are stored in append-only tables protected by database UPDATE/DELETE triggers
- Each audit event records `hash(previous_event_hash + payload_json)` — the payload is a small metadata dict, not the full observation content or metric values
- `verify_audit_chain()` detects retained-chain linkage breakage and payload changes that invalidate subsequent hashes; it does not prove chain completeness and does not compare stored content digests with observation/metric content
- The chain has no external anchor: suffix removal or chain recomputation cannot be detected by `verify_audit_chain()` alone
- Auth tokens are not stored in the database; user-supplied configuration text and error strings are not comprehensively scrubbed

---

## Target adapters

| Adapter | Use |
|---------|-----|
| `ManualTarget` | Researcher enters responses manually — no network required; repeats configured response text across all stimuli |
| `HTTPJsonTarget` | Sends stimuli to any http/https endpoint; auth token read from the env var named in `auth_env` config key and sent as `Authorization: Bearer`; does not extract telemetry from response JSON |

The adapter interface is a simple protocol — custom adapters can be added without modifying application code.

---

## Project status

V1 — initial implementation. All six startup protocols operational. Two additional experimental protocols (`resource_progress_resistance`, `global_stability_bound`) exist at source level but are not registered at startup.

V1 metrics are behavioral proxies. Automated scoring of response correctness is not implemented. Canonical IIT Φ is not implemented. See [`docs/scientific_contract.md`](docs/scientific_contract.md) and [`docs/metric_definitions.md`](docs/metric_definitions.md).

Run `pytest -q` to verify the current test count.

---

## Scientific limitations

- V1 metrics are count-based behavioral proxies. They do not establish phenomenal consciousness.
- Canonical IIT Φ is not implemented. An extension point exists for future mathematically specified implementations.
- Self-reports are labeled as self-report behavior, not phenomenal evidence.
- Automated scoring of response correctness requires researcher judgment in V1.
- V1 does not establish causal relationships — only behavioral correlations with stimuli and markers.
- Stimulus generation is deterministic for a fixed seed, protocol version, and configuration. Target responses, model state, and decoding are not guaranteed reproducible.
- The runner calls `send(content)` without supplying conversation history. `ManualTarget` repeats configured response text across all stimuli.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

See [SECURITY.md](SECURITY.md).

## Copyright and license

Copyright © 2026 OrbitSuite, Inc.

ɸTest was originally created by Aaron McCarthy.

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
