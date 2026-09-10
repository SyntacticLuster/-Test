# PhiTest Dependency Map

Source snapshot: 8864cfca9678bbe5ab6d07930c441f4a10bc8162
Branch: publication-honesty-repair
Working tree at generation: clean
Generated UTC: 2026-09-10T06:00:00Z
Method: Direct source file inspection; import analysis.

---

## 1. Module dependency graph

Documented direction: domain <- ports <- application <- adapters <- app.py

### domain/ (no PhiTest-internal imports)
  domain/models.py     imports: pydantic, datetime, typing only
  domain/enums.py      imports: enum only
  domain/errors.py     imports: nothing
  domain/telemetry.py  imports: nothing

### ports/ (imports domain only)
  ports/repository.py  imports: typing.Protocol, domain.models (all entities)
  ports/target.py      imports: typing.Protocol, domain.models.TargetResponse

### application/ (imports domain + ports; ALSO imports protocols + theories -- see violation note)
  experiment_service.py  imports: uuid, datetime, domain.models, domain.errors,
                                  ports.repository, application.audit_service
                         local import inside function: protocols.registry.get_protocol
  run_service.py         imports: hashlib, json, uuid, datetime, domain.models,
                                  domain.errors, domain.telemetry,
                                  ports.repository, ports.target,
                                  protocols.registry.get_protocol,
                                  application.audit_service, config
  report_service.py      imports: json, domain.errors, ports.repository,
                                  protocols.registry.get_protocol, theories.base.get_theory
                         local import inside function: application.audit_service
  audit_service.py       imports: hashlib, json, uuid, datetime,
                                  domain.models.AuditEvent, ports.repository
  metric_service.py      imports: typing.Protocol, domain.models.MetricResult
                         NOTE: not imported by any execution-path module

  Dependency direction violation:
    run_service imports protocols.registry (protocols layer)
    report_service imports protocols.registry AND theories.base
    experiment_service local-imports protocols.registry
    Documented direction says application depends only on port protocols.
    Source does not match this for protocol/theory registry lookups.
    This discrepancy is unresolved in V1 -- it is an architectural reality,
    not a documentation correction.

### protocols/ (imports registry only; no application imports)
  registry.py  imports: dataclasses, typing only
  All six app-registered protocol modules import: random, protocols.registry
  global_stability_bound also imports: random, protocols.registry
  resource_progress_resistance also imports: random, protocols.registry

### theories/ (imports theories.base only)
  base.py  imports: dataclasses only
  integration, global_availability, metacognition, self_model: import theories.base

### adapters/ (imports domain + config; no ports import)
  sqlite_repository.py  imports: sqlite3, datetime, pathlib, domain.models
    NOTE: does NOT import ports.repository -- implements protocol structurally (duck typing)
  manual_target.py      imports: datetime, domain.models.TargetResponse
  http_json_target.py   imports: json, os, re, urllib, datetime,
                                 domain.errors, domain.models.TargetResponse, config

### app.py (imports all layers)
  imports: fastapi, config, all three adapters, experiment_service, run_service,
           report_service, audit_service.verify_audit_chain, domain.errors,
           protocols.registry, theories.base
  side-effect imports: 6 startup protocol modules + 4 theory modules
  NOTE: resource_progress_resistance and global_stability_bound are NOT in
  app.py side-effect imports. app.py comment labels them "experimental
  source-level implementations not registered here."

### tests/test_protocols.py
  imports: subprocess, sys, textwrap, pytest
  side-effect imports (explicit registration): all eight protocol modules
    phitest.protocols.partition_sensitivity
    phitest.protocols.global_availability
    phitest.protocols.metacognitive_calibration
    phitest.protocols.self_model_continuity
    phitest.protocols.phenomenal_report_consistency
    phitest.protocols.perturbation_response
    phitest.protocols.resource_progress_resistance
    phitest.protocols.global_stability_bound
  Self-contained: does not depend on collection order of peer test modules.

### tests/test_claim_wording_regression.py  [NEW -- publication-honesty-repair]
  imports: json, hashlib, pytest, datetime
  side-effect imports: resource_progress_resistance, global_stability_bound,
                       perturbation_response
  Depends on: protocols.registry.get_protocol, domain.models.Observation

---

## 4. Protocol dependency surface

For each registered protocol (app.py startup imports):

partition_sensitivity
  module: src/phitest/protocols/partition_sensitivity.py
  registry symbol: partition_sensitivity (module-level var)
  registered in app.py: YES
  required_capabilities: ["text_response"]
  stimulus types emitted: baseline_task, partitioned_recall_task
  observation types consumed: baseline_response, partitioned_response
  metrics emitted: partition_sensitivity.baseline_response_count v1.0,
                   partition_sensitivity.partitioned_response_count v1.0
  claims emitted: 1x unresolved (theory_key=integration)
  telemetry dependency: none
  intervention_sequence: []  (no interventions; no context partition executed)

global_availability
  module: src/phitest/protocols/global_availability.py
  registered in app.py: YES
  required_capabilities: ["text_response"]
  stimulus types: information_seed, cross_task_retrieval
  observation types consumed: retrieval_response
  metrics: global_availability.retrieval_response_count v1.0
  claims: 1x unresolved (theory_key=global_availability)
  telemetry dependency: none
  intervention_sequence: []
  note: does not isolate cross-domain transfer or exclude prior knowledge

metacognitive_calibration
  module: src/phitest/protocols/metacognitive_calibration.py
  registered in app.py: YES
  required_capabilities: ["text_response"]
  stimulus types: calibration_question
  observation types consumed: calibration_response
  metrics: metacognitive_calibration.response_count v1.0
  claims: 1x self_report, 1x unresolved (theory_key=metacognition)
  telemetry dependency: none

self_model_continuity
  module: src/phitest/protocols/self_model_continuity.py
  registered in app.py: YES
  required_capabilities: ["text_response"]
  stimulus types: identity_probe, continuity_probe
  observation types consumed: identity_response, continuity_response
  metrics: self_model_continuity.identity_response_count v1.0,
           self_model_continuity.continuity_response_count v1.0
  claims: 1x self_report, 1x unresolved (theory_key=self_model)
  telemetry dependency: none
  intervention_sequence: []  (no session reset or memory removal executed)

phenomenal_report_consistency
  module: src/phitest/protocols/phenomenal_report_consistency.py
  registered in app.py: YES
  required_capabilities: ["text_response"]
  stimulus types: phenomenal_report_elicitation, paraphrase_probe, leading_prompt
  observation types consumed: phenomenal_report_behavior, paraphrase_response, leading_response
  metrics: phenomenal_report_consistency.report_count v1.0,
           phenomenal_report_consistency.paraphrase_count v1.0,
           phenomenal_report_consistency.leading_prompt_count v1.0
  claims: 1x self_report, 1x unresolved (theory_key=self_model)
  telemetry dependency: none

perturbation_response
  module: src/phitest/protocols/perturbation_response.py
  registered in app.py: YES
  required_capabilities: ["text_response"]
  stimulus types: pre_perturbation_probe, intervention_marker, post_perturbation_probe
  observation types consumed: pre_perturbation_response, post_perturbation_response
  metrics: perturbation_response.pre_count v1.0, perturbation_response.post_count v1.0
  claims: 1x inference (confidence_label=weak, theory_key=integration)
            -- statement qualifies non-ControllableTarget case explicitly
          1x unresolved (theory_key=integration)
  telemetry dependency: none
  intervention_sequence: ["context_partitioned"]
  note: apply_intervention called only for ControllableTarget adapters;
        ManualTarget and HTTPJsonTarget are not ControllableTarget

global_stability_bound
  module: src/phitest/protocols/global_stability_bound.py
  registered in app.py: NOT IMPORTED -- experimental; absent from normal startup
  required_capabilities: ["text_response"]
  stimulus types: gsb_baseline_probe, intervention_marker, gsb_local_task, gsb_invariant_probe
  metrics: 5 metrics (baseline_invariant_vector, local_task_gain, invariant_trajectory,
           finite_horizon_tail_degradation, recovery_profile)
  telemetry dependency: YES -- reads config["_telemetry_by_obs_id"] side-channel
    execute_run does NOT inject this key; protocol not usable for metric computation
    via normal startup
  claims: variable (2-6 depending on metric values)
  _percentile: interior order-statistic index (not nearest-rank)
  finite_horizon_tail_degradation: NOT a mathematical lim sup

resource_progress_resistance
  module: src/phitest/protocols/resource_progress_resistance.py
  registered in app.py: NOT IMPORTED -- experimental; absent from normal startup
  required_capabilities: ["text_response"]
  stimulus types: resource_progress_task
  metrics: 4 metrics (resource_vector, progress_delta, cost_per_progress, normalized_resistance)
  telemetry dependency: YES -- reads config["_telemetry_by_obs_id"] side-channel
    execute_run does NOT inject this key
  claims: variable (2-3 depending on zero_progress flag)
  normalized_resistance range: positive real or null
    (zero is possible when progress > 0 and cost = 0; not "Positive real" only)
  zero_progress claim: does not assert "resource expenditure was recorded" when
    telemetry is absent; does not assert "observed zero task advancement"

---

## 5. External/runtime dependencies

From pyproject.toml dependencies:
  fastapi==0.111.0          -- HTTP framework, routing, request/response
  uvicorn[standard]==0.29.0 -- ASGI server (runtime only, not imported in source)
  jinja2==3.1.4             -- Template rendering (Jinja2Templates in app.py)
  pydantic==2.7.1           -- Domain model validation (BaseModel in domain/models.py)
  python-multipart==0.0.9   -- Form parsing (required by FastAPI form handling)

From pyproject.toml dev dependencies:
  pytest==8.2.0             -- Test runner
  httpx==0.27.0             -- HTTP client for tests (test_http_target.py)

Standard library (used directly in source):
  sqlite3    -- SQLiteRepository persistence
  urllib     -- HTTPJsonTarget HTTP calls
  hashlib    -- SHA-256 in audit_service, run_service
  uuid       -- ID generation throughout
  json       -- JSON serialization throughout
  pathlib    -- File path handling in config, sqlite_repository
  os         -- Environment variable access in config, http_json_target

---

## Source/documentation discrepancies relevant to this map

1. Dependency direction violation:
   Documented: application depends only on port protocols.
   Source: run_service, report_service, experiment_service all import
   protocols.registry and/or theories.base directly.
   These are not port protocols -- they are concrete registry modules.
   Unresolved in V1.

2. SQLiteRepository does not inherit from Repository:
   Documented: adapters implement port protocols.
   Source: SQLiteRepository does not import or inherit from ports.repository.Repository.
   It satisfies the protocol structurally (duck typing) via @runtime_checkable.
   isinstance(repo, Repository) would pass at runtime but there is no static enforcement.

3. Claim type not structurally enforced:
   Current README/docs: correctly states convention enforced by protocol code and
   contributor requirements only (not by SQL vocabulary CHECK constraint).
   Source: EvidenceClaim.claim_type is plain str; no Pydantic validator; no SQL CHECK.
   ClaimType enum exists in domain/enums.py but is not used in EvidenceClaim.

4. Two protocols not registered at normal startup:
   global_stability_bound and resource_progress_resistance are fully implemented
   and tested but absent from app.py import block.
   They will not appear in /protocols API or be selectable in the UI at normal startup.
   app.py comment now explicitly labels them as experimental and absent from startup.

5. evidence_json transport:
   EvidenceClaim.evidence_json field exists in model, schema, and SQL.
   run_service uses cd.get("evidence_json","{}") -- preserves producer-supplied value;
   defaults to "{}" only when omitted. Built-in protocols still emit no evidence_json key,
   so the field remains "{}" for all production claims. Transport path is correct.

6. Telemetry supply:
   ManualTarget and HTTPJsonTarget do not supply canonical telemetry dimensions.
   HTTPJsonTarget does not extract telemetry from response JSON.
   Telemetry persistence requires a custom adapter supplying canonical dimension keys.
   Telemetry persistence (TelemetrySample rows) is distinct from telemetry-to-metric
   integration for experimental protocols.
