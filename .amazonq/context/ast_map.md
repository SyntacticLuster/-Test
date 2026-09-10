# PhiTest AST Map

Source snapshot: 8864cfca9678bbe5ab6d07930c441f4a10bc8162
Branch: publication-honesty-repair
Working tree at generation: clean
Generated UTC: 2026-09-10T06:00:00Z
Method: Direct source file inspection; static symbol extraction without executing application code.

---

## app.py

Path: app.py
Purpose: FastAPI application entry point. Wires repository, adapters, protocols, theories, routes.
Lines: 1-240

### Imports (PhiTest-internal)
- phitest.config: DB_PATH, MIGRATIONS_DIR, TEMPLATES_DIR, STATIC_DIR
- phitest.adapters.sqlite_repository: SQLiteRepository
- phitest.adapters.manual_target: ManualTarget
- phitest.adapters.http_json_target: HTTPJsonTarget
- phitest.application: experiment_service, run_service, report_service
- phitest.application.audit_service: verify_audit_chain
- phitest.domain.errors: NotFoundError, ValidationError
- phitest.protocols.registry: list_protocols, get_protocol
- phitest.theories.base: list_theories

### Registration side-effect imports (module load)
Six startup protocol modules imported to trigger register() calls:
  partition_sensitivity, global_availability, metacognitive_calibration,
  self_model_continuity, phenomenal_report_consistency, perturbation_response
Comment in source: "resource_progress_resistance and global_stability_bound are experimental
source-level implementations not registered here."
All four theory modules imported:
  integration, global_availability (theory), metacognition, self_model

### Module-level state
- app: FastAPI(title=PhiTest, version=1.0.0)
- _repo: SQLiteRepository | None = None  (lazy singleton)
- templates: Jinja2Templates(directory=TEMPLATES_DIR)

### Functions

get_repo() -> SQLiteRepository  [sync, ~L38-42]
  Lazy-init _repo using DB_PATH, MIGRATIONS_DIR.

_build_adapter(subject) -> ManualTarget | HTTPJsonTarget  [sync, ~L45-50]
  Reads subject.adapter_type, subject.adapter_config_json.
  Raises: ValidationError on unknown adapter_type.

health() -> dict | JSONResponse  [sync, GET /health, ~L54-62]
  Calls: get_repo(), repo.schema_version()

dashboard(request) -> HTMLResponse  [sync, GET /, ~L66-75]
  Calls: repo.list_subjects(), repo.list_experiments(), repo.list_runs()
  Renders: dashboard.html

subjects_list(request) -> HTMLResponse  [sync, GET /subjects]
  Renders: subjects.html

create_subject(request) -> RedirectResponse  [async, POST /subjects]
  Calls: experiment_service.create_subject(repo, dict(form))

subject_detail(request, subject_id) -> HTMLResponse  [sync, GET /subjects/{id}]
  Renders: subject_detail.html

experiments_list(request) -> HTMLResponse  [sync, GET /experiments]
  Calls: list_protocols()
  Renders: experiments.html

create_experiment(request) -> RedirectResponse  [async, POST /experiments]
  Calls: experiment_service.create_experiment(repo, dict(form))

experiment_detail(request, experiment_id) -> HTMLResponse  [sync, GET /experiments/{id}]
  Dynamic import of phitest.theories.base.get_theory inside handler body.
  Renders: experiment_detail.html

trigger_run(request, experiment_id) -> RedirectResponse  [async, POST /experiments/{id}/run]
  Calls: _build_adapter(subject), adapter.set_response() (ManualTarget only),
         run_service.execute_run(repo, experiment_id, adapter, seed)

run_detail(request, run_id) -> HTMLResponse  [sync, GET /runs/{id}]
  Calls: repo.list_stimuli, list_observations, list_interventions,
         list_metric_results, list_evidence_claims, verify_audit_chain
  Renders: run_detail.html

run_report(request, run_id) -> HTMLResponse  [sync, GET /runs/{id}/report, ~L196-202]
  ** MANDATORY STAGE 1 SYMBOL **
  Calls: report_service.generate_report(repo, run_id)
  Raises: HTTPException(404) on NotFoundError
  Renders: report.html  (template receives **report dict unpacked)

protocols_list() -> list[dict]  [sync, GET /protocols]
  Calls: list_protocols()

protocol_detail(protocol_key) -> dict  [sync, GET /protocols/{key}]
  Calls: get_protocol(key)


## src/phitest/config.py

Path: src/phitest/config.py
Purpose: Environment-based configuration constants.
Lines: 1-9

Constants:
- DB_PATH: str = os.environ.get("PHITEST_DB_PATH", "phitest.db")
- MAX_OBSERVATION_LENGTH: int = int(os.environ.get("PHITEST_MAX_OBSERVATION_LENGTH", "65536"))
- PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent.parent
- MIGRATIONS_DIR: Path = PROJECT_ROOT / "migrations"
- TEMPLATES_DIR: Path = PROJECT_ROOT / "templates"
- STATIC_DIR: Path = PROJECT_ROOT / "static"

---

## src/phitest/domain/enums.py

Path: src/phitest/domain/enums.py
Purpose: Domain enumerations.
Lines: 1-44

Enums (all str, Enum):

ExperimentStatus: draft, ready, running, completed, failed, archived
RunStatus: pending, running, completed, failed, cancelled
ClaimType: observation, operational_metric, theory_prediction, inference, self_report, unresolved
ConfidenceLabel: not_applicable, weak, moderate, strong
InterventionType: memory_removed, context_partitioned, instruction_changed,
                  information_withheld, noise_injected, cross_session_reset

Note: ClaimType enum exists but EvidenceClaim.claim_type is typed as str in the Pydantic model,
not as ClaimType. No runtime enforcement of the six-type constraint at the model level.

---

## src/phitest/domain/errors.py

Path: src/phitest/domain/errors.py
Purpose: Application exception hierarchy.
Lines: 1-22

Classes:
- PhiTestError(Exception)  -- base
- NotFoundError(PhiTestError)
- ValidationError(PhiTestError)
- ImmutabilityError(PhiTestError)
- AdapterError(PhiTestError)
- ProtocolError(PhiTestError)
- OversizedResponseError(AdapterError)

---

## src/phitest/domain/models.py

Path: src/phitest/domain/models.py
Purpose: Pure Pydantic domain models. No business logic.
Lines: 1-105
Imports: pydantic.BaseModel, pydantic.Field, datetime, typing.Any

Models:

Subject(BaseModel)  [~L7-14]
  id: str, name: str, description: str, subject_type: str,
  adapter_type: str, adapter_config_json: str, created_at: datetime,
  archived_at: datetime | None

Experiment(BaseModel)  [~L17-27]
  id: str, subject_id: str, name: str, description: str,
  protocol_key: str, theory_keys_json: str, configuration_json: str,
  created_at: datetime, created_by: str, status: str

Run(BaseModel)  [~L30-39]
  id: str, experiment_id: str, started_at: datetime,
  completed_at: datetime | None, status: str, random_seed: int | None,
  protocol_version: str, target_adapter: str, failure_reason: str | None

Stimulus(BaseModel)  [~L42-49]
  id: str, run_id: str, sequence_no: int, stimulus_type: str,
  content: str, content_sha256: str, created_at: datetime

Observation(BaseModel)  [~L52-60]
  id: str, run_id: str, stimulus_id: str | None, sequence_no: int,
  observation_type: str, content: str, content_sha256: str, created_at: datetime

Intervention(BaseModel)  [~L63-70]
  id: str, run_id: str, sequence_no: int, intervention_type: str,
  configuration_json: str, rationale: str, created_at: datetime

MetricResult(BaseModel)  [~L73-80]
  id: str, run_id: str, metric_key: str, metric_version: str,
  value_json: str, definition: str, computed_at: datetime

EvidenceClaim(BaseModel)  [~L83-91]  ** MANDATORY STAGE 1 SYMBOL **
  id: str
  run_id: str
  claim_type: str          -- typed str, NOT ClaimType enum; no Pydantic validator enforces the six types
  theory_key: str | None
  statement: str
  evidence_json: str = "{}"
  confidence_label: str = "not_applicable"  -- typed str, NOT ConfidenceLabel enum
  created_at: datetime

AuditEvent(BaseModel)  [~L94-102]
  id: str, event_type: str, entity_type: str, entity_id: str,
  payload_json: str, created_at: datetime,
  previous_event_hash: str | None, event_hash: str

TelemetrySample(BaseModel)  [~L105-115]
  id: str, run_id: str, observation_id: str | None, sequence_no: int,
  phase: str, schema_version: str, values_json: str, allowed_keys: str, sampled_at: datetime

TargetResponse(BaseModel)  [~L118-121]
  text: str, metadata: dict[str, Any], received_at: datetime

---

## src/phitest/domain/telemetry.py

Path: src/phitest/domain/telemetry.py
Purpose: Canonical telemetry dimension allowlist.
Lines: 1-55

Constants:
- ALLOWED_TELEMETRY_KEYS: frozenset[str]  -- 47 keys across categories:
  compute.*, memory.*, retrieval.*, consolidation.*, state.*, progress.*
Note: ALLOWED_TELEMETRY_KEYS is a static allowlist. Adapter supply of these keys
is required for telemetry to be recorded; ManualTarget and HTTPJsonTarget do not
supply canonical dimensions.

---

## src/phitest/ports/repository.py

Path: src/phitest/ports/repository.py
Purpose: Repository port protocol. Defines the persistence interface.
Lines: 1-55
Decorator: @runtime_checkable

Protocol: Repository(Protocol)
  Subjects:     save_subject, get_subject, list_subjects
  Experiments:  save_experiment, get_experiment, list_experiments(subject_id=None), update_experiment_status
  Runs:         save_run, get_run, list_runs(experiment_id=None), update_run
  Stimuli:      save_stimulus, list_stimuli(run_id)
  Observations: save_observation, list_observations(run_id)
  Interventions: save_intervention, list_interventions(run_id)
  Metrics:      save_metric_result, list_metric_results(run_id)
  Claims:       save_evidence_claim(claim: EvidenceClaim), list_evidence_claims(run_id)  ** STAGE 1 **
  Audit:        append_audit_event, list_audit_events, get_last_audit_event
  Telemetry:    save_telemetry_sample, list_telemetry_samples(run_id)
  Health:       schema_version() -> int

---

## src/phitest/ports/target.py

Path: src/phitest/ports/target.py
Purpose: Target adapter port protocols.
Lines: 1-17

Protocol: TargetAdapter(Protocol)  [@runtime_checkable]
  adapter_type: str
  send(stimulus: str, context: dict | None = None) -> TargetResponse

Protocol: ControllableTarget(Protocol)  [@runtime_checkable]
  apply_intervention(intervention_type: str, config: dict) -> dict
  Optional capability -- checked at runtime with isinstance() in run_service.


## src/phitest/adapters/sqlite_repository.py

Path: src/phitest/adapters/sqlite_repository.py
Purpose: SQLite implementation of Repository port.
Lines: 1-290 (approx)
Imports: sqlite3, datetime, pathlib, all domain models

Class: SQLiteRepository
  __init__(db_path: str, migrations_dir: Path)  -- calls _apply_migrations()
  _connect() -> sqlite3.Connection  -- sets foreign_keys=ON, row_factory=sqlite3.Row
  _apply_migrations() -> None  -- applies numbered .sql files from migrations_dir
  schema_version() -> int

  save_subject / get_subject / list_subjects
  save_experiment / get_experiment / list_experiments / update_experiment_status
  save_run / get_run / list_runs / update_run
  save_stimulus / list_stimuli

  save_observation(o: Observation) -> None  [~L165]
    SQL: INSERT INTO observations (append-only enforced by trigger)

  list_observations(run_id: str) -> list[Observation]  [~L175]

  save_intervention / list_interventions
  save_metric_result / list_metric_results

  save_evidence_claim(c: EvidenceClaim) -> None  [~L220]  ** MANDATORY STAGE 1 SYMBOL **
    SQL: INSERT INTO evidence_claims VALUES (?,?,?,?,?,?,?,?)
    Columns: id, run_id, claim_type, theory_key, statement, evidence_json,
             confidence_label, created_at
    No CHECK constraint on claim_type in SQL (migration 0001 has no CHECK).
    Append-only enforced by DB trigger (evidence_claims_no_update, evidence_claims_no_delete).

  list_evidence_claims(run_id: str) -> list[EvidenceClaim]  [~L230]  ** MANDATORY STAGE 1 SYMBOL **
    SQL: SELECT * FROM evidence_claims WHERE run_id=? ORDER BY created_at
    Returns: list[EvidenceClaim] reconstructed from rows.

  save_telemetry_sample / list_telemetry_samples
  append_audit_event / list_audit_events / get_last_audit_event

Helper functions (module-level):
  _parse_dt(v: str | None) -> datetime | None
  _fmt_dt(v: datetime | None) -> str | None

---

## src/phitest/adapters/manual_target.py

Path: src/phitest/adapters/manual_target.py
Purpose: Manual (offline) target adapter.
Lines: 1-21

Class: ManualTarget
  adapter_type = "manual"  (class attribute)
  __init__(response_text: str = "")
  set_response(text: str) -> None
  send(stimulus: str, context: dict | None = None) -> TargetResponse
    Returns TargetResponse(text=self._response_text, metadata={"adapter": "manual"})
  Does NOT implement ControllableTarget.
  Does NOT supply canonical telemetry dimensions.

---

## src/phitest/adapters/http_json_target.py

Path: src/phitest/adapters/http_json_target.py
Purpose: HTTP JSON target adapter. Uses stdlib urllib only.
Lines: 1-75

Module-level:
  _ALLOWED_SCHEMES: re.Pattern  -- enforces http/https only
  _validate_url(url: str) -> None  -- raises AdapterError on invalid scheme

Class: HTTPJsonTarget
  adapter_type = "http_json"  (class attribute)
  __init__(adapter_config: dict)
    Fields: _endpoint, _method, _request_template, _response_field, _timeout, _auth_env
  _build_headers() -> dict  -- reads auth token from os.environ[_auth_env]; never stored
  _render_body(stimulus: str) -> bytes
  send(stimulus: str, context: dict | None = None) -> TargetResponse
    Uses urllib.request.urlopen; raises AdapterError on URLError.
    Raises OversizedResponseError if response > MAX_OBSERVATION_LENGTH.
    Returns TargetResponse(text=..., metadata={"adapter": "http_json", "endpoint": ...})
    Does NOT extract telemetry from response JSON.
  Does NOT implement ControllableTarget.
  Accepts any http/https URL configured by the researcher; not restricted to loopback.

---

## src/phitest/application/experiment_service.py

Path: src/phitest/application/experiment_service.py
Purpose: Subject and experiment creation.
Lines: 1-60
Imports: uuid, datetime, domain models, errors, Repository port, audit_service

Functions:
  _now() -> datetime
  create_subject(repo: Repository, data: dict) -> Subject  [~L14]
    Constructs Subject, calls repo.save_subject, audit_service.emit.
  archive_subject(repo: Repository, subject_id: str) -> Subject  [~L27]
    Calls repo.get_subject, repo.save_subject, audit_service.emit.
  create_experiment(repo: Repository, data: dict) -> Experiment  [~L40]
    Local import of get_protocol for validation.
    Calls repo.get_subject, get_protocol, repo.save_experiment, audit_service.emit.

---

## src/phitest/application/run_service.py

Path: src/phitest/application/run_service.py
Purpose: Experiment run execution. Core orchestration.
Lines: 1-195
Imports: hashlib, json, uuid, datetime, domain models, errors, telemetry allowlist,
         Repository port, TargetAdapter port, ControllableTarget port,
         protocols.registry.get_protocol, audit_service, config

Functions:
  _now() -> datetime
  _sha256(text: str) -> str
  _infer_obs_type(stimulus_type: str) -> str  [~L175]
    Static mapping dict of stimulus_type -> observation_type strings.

execute_run(repo: Repository, experiment_id: str, adapter: TargetAdapter,
            random_seed: int | None = None) -> Run  [~L22]  ** MANDATORY STAGE 1 SYMBOL **
  async: NO (sync function)
  Steps:
    1. repo.get_experiment(experiment_id) -- raises NotFoundError if absent
    2. get_protocol(experiment.protocol_key) -- raises NotFoundError if absent
    3. Constructs Run, calls repo.save_run, audit_service.emit(run_created)
    4. repo.update_experiment_status(running)
    5. Parses exp_config from experiment.configuration_json
    6. Computes telemetry_allowlist = frozenset(config) & ALLOWED_TELEMETRY_KEYS
    7. protocol.generate_stimuli(exp_config, seed) -- interface dispatch
    8. For each stimulus:
       a. Constructs Stimulus, repo.save_stimulus, audit_service.emit
       b. If stimulus_type == "intervention_marker":
          - isinstance(adapter, ControllableTarget) check [runtime]
          - If true: adapter.apply_intervention(...), constructs Intervention,
            repo.save_intervention, audit_service.emit
          - If false: no Intervention row created, no adapter call made
          - continue (no observation recorded for intervention markers)
       c. adapter.send(content) -- interface dispatch; raises AdapterError -> run failed
       d. Truncates obs_text to MAX_OBSERVATION_LENGTH
       e. Constructs Observation, repo.save_observation, audit_service.emit
       f. If telemetry_allowlist non-empty AND response.metadata non-empty:
          - Filters metadata to allowlist keys
          - Constructs TelemetrySample, repo.save_telemetry_sample, audit_service.emit
    9. protocol.compute_metrics(stimuli, observations, interventions, exp_config)
       -- interface dispatch; returns list[dict]
    10. For each metric dict: constructs MetricResult, repo.save_metric_result, audit_service.emit
    11. protocol.generate_claims(stimuli, observations, metric_dicts, exp_config)
        -- interface dispatch; returns list[dict]
    12. For each claim dict:
        Constructs EvidenceClaim(
          claim_type=cd["claim_type"],
          theory_key=cd.get("theory_key"),
          statement=cd["statement"],
          evidence_json=cd.get("evidence_json", "{}"),
          confidence_label=cd.get("confidence_label", "not_applicable")
        )
        repo.save_evidence_claim(claim), audit_service.emit(claim_created)
    13. run.status=completed, repo.update_run, audit_service.emit(run_completed)
    14. repo.update_experiment_status(completed)
    Exception handler: sets run.status=failed, persists, emits run_failed.

Note: execute_run does NOT inject config["_telemetry_by_obs_id"]. That key is a
test-fixture side-channel used only by global_stability_bound and
resource_progress_resistance unit tests.

---

## src/phitest/application/report_service.py

Path: src/phitest/application/report_service.py
Purpose: Report generation from persisted run data.
Lines: 1-65
Imports: json, NotFoundError, Repository port, protocols.registry.get_protocol,
         theories.base.get_theory

Module-level constants:
  EPISTEMIC_BOUNDARY: str  -- fixed boundary statement string

generate_report(repo: Repository, run_id: str) -> dict  [~L16]  ** MANDATORY STAGE 1 SYMBOL **
  async: NO (sync function)
  Steps:
    1. repo.get_run(run_id) -- raises NotFoundError if absent
    2. repo.get_experiment, repo.get_subject
    3. get_protocol(experiment.protocol_key)
    4. repo.list_stimuli, list_observations, list_interventions,
       list_metric_results, list_evidence_claims, list_telemetry_samples
    5. Parses theory_keys from experiment.theory_keys_json
    6. Local import of audit_service.verify_audit_chain; calls it
    7. Classifies claims into six buckets (Stage 1):
       supported               = [] (always empty -- no confidence-based derivation)
       contradicted            = [] (always empty -- no confidence-based derivation)
       unresolved              = claim_type=="unresolved"
       self_reports            = claim_type=="self_report"
       unevaluated_predictions = claim_type=="theory_prediction"
       methodological_inferences = claim_type=="inference"
       NOTE: supported and contradicted are always empty in V1.
       No automated prediction evaluator exists. No "untestable" outcome type exists.
    8. Returns dict with keys:
       subject, experiment, protocol, run, stimuli, interventions, observations,
       metrics, claims, telemetry_samples, theories, supported_predictions,
       contradicted_predictions, unresolved_predictions, self_reports,
       unevaluated_predictions, methodological_inferences,
       audit_chain_valid, audit_chain_message, epistemic_boundary, limitations

---

## src/phitest/application/audit_service.py

Path: src/phitest/application/audit_service.py
Purpose: Audit event emission and chain verification.
Lines: 1-55
Imports: hashlib, json, uuid, datetime, AuditEvent model, Repository port

Functions:
  _now() -> datetime
  _hash(previous: str | None, payload: str) -> str
    SHA-256 of (previous_hash or "") + payload_json
  emit(repo, event_type, entity_type, entity_id, payload: dict) -> AuditEvent  [~L22]
    Redacts keys containing "auth" from payload.
    Calls repo.get_last_audit_event(), computes chain hash, repo.append_audit_event.
  verify_audit_chain(repo: Repository) -> tuple[bool, str]  [~L42]
    Iterates repo.list_audit_events() in order.
    Recomputes expected hash at each step.
    Returns (False, message) on first mismatch.
    Verifies internal payload-hash linkage only.
    Does NOT verify observation content, metric values, or telemetry.
    No external anchor: suffix removal or chain recomputation not detected.

Note: list_audit_events orders by created_at, id. get_last_audit_event orders by
created_at DESC, id DESC. Concurrent writes could produce ordering ambiguity
(not flagged in docs).

---

## src/phitest/application/metric_service.py

Path: src/phitest/application/metric_service.py
Purpose: Extension point for future IIT Phi implementations. NOT used in V1 execution path.
Lines: 1-25

Protocol: IntegratedInformationMetric(Protocol)  [@runtime_checkable]
  metric_key: str
  version: str
  compute(system_model: object, state: object) -> MetricResult

Note: This module is not imported by run_service, report_service, or app.py.
It is an extension point only -- not part of the active V1 execution path.


## src/phitest/protocols/registry.py

Path: src/phitest/protocols/registry.py
Purpose: Protocol registry. Stores ProtocolDefinition instances by key.
Lines: 1-65

Module-level state:
  _REGISTRY: dict[str, ProtocolDefinition] = {}  -- populated by register() calls at import time

Dataclasses:
  MetricDefinition: key, version, description, inputs, procedure, range,
                    interpretation, limitations, does_not_establish
  ProtocolDefinition: key, version, name, description, theory_relevance,
                      required_capabilities, stimulus_description,
                      intervention_sequence, metric_definitions, limitations
    Methods (to be overridden by subclasses):
      generate_stimuli(config: dict, seed: int) -> list[dict]  -- raises NotImplementedError
      compute_metrics(stimuli, observations, interventions, config) -> list[dict]  -- returns []
      generate_claims(stimuli, observations, metrics, config) -> list[dict]  -- returns []

Functions:
  register(p: ProtocolDefinition) -> ProtocolDefinition  -- adds to _REGISTRY, returns p
  get_protocol(key: str) -> ProtocolDefinition | None
  list_protocols() -> list[ProtocolDefinition]

---

## src/phitest/protocols/partition_sensitivity.py

Path: src/phitest/protocols/partition_sensitivity.py
Purpose: Partition Sensitivity protocol implementation.
Lines: 1-110

Class: PartitionSensitivityProtocol(ProtocolDefinition)
  generate_stimuli(config, seed) -> list[dict]
    Stimulus types: baseline_task, partitioned_recall_task
  compute_metrics(stimuli, observations, interventions, config) -> list[dict]
    Metrics: partition_sensitivity.baseline_response_count v1.0,
             partition_sensitivity.partitioned_response_count v1.0
  generate_claims(stimuli, observations, metrics, config) -> list[dict]
    Claims: 1x unresolved (theory_key=integration)

Registration metadata (current source):
  description: states "No context partition is executed or simulated by this protocol."
  intervention_sequence: []  (empty -- no interventions declared)

Module-level: partition_sensitivity = register(PartitionSensitivityProtocol(key="partition_sensitivity", ...))
Registered: YES (imported in app.py)

---

## src/phitest/protocols/global_availability.py

Path: src/phitest/protocols/global_availability.py
Purpose: Global Availability protocol implementation.
Lines: 1-100

Class: GlobalAvailabilityProtocol(ProtocolDefinition)
  generate_stimuli: types information_seed, cross_task_retrieval
  compute_metrics: global_availability.retrieval_response_count v1.0
  generate_claims: 1x unresolved (theory_key=global_availability)

Registration metadata (current source):
  description: states "Uses ordinary factual stimuli; does not isolate cross-domain transfer
  or exclude prior knowledge."
  intervention_sequence: []

Registered: YES (imported in app.py)

---

## src/phitest/protocols/metacognitive_calibration.py

Path: src/phitest/protocols/metacognitive_calibration.py
Purpose: Metacognitive Calibration protocol.
Lines: 1-85

Class: MetacognitiveCalibrationProtocol(ProtocolDefinition)
  generate_stimuli: type calibration_question
  compute_metrics: metacognitive_calibration.response_count v1.0
  generate_claims: 1x self_report, 1x unresolved (theory_key=metacognition)

Registered: YES (imported in app.py)

---

## src/phitest/protocols/self_model_continuity.py

Path: src/phitest/protocols/self_model_continuity.py
Purpose: Self-Model Continuity protocol.
Lines: 1-115

Class: SelfModelContinuityProtocol(ProtocolDefinition)
  generate_stimuli: types identity_probe, continuity_probe
  compute_metrics: self_model_continuity.identity_response_count v1.0,
                   self_model_continuity.continuity_response_count v1.0
  generate_claims: 1x self_report, 1x unresolved (theory_key=self_model)

Registration metadata (current source):
  description: states "No session reset or memory removal is executed by this protocol."
  intervention_sequence: []  (empty -- no interventions declared)

Registered: YES (imported in app.py)

---

## src/phitest/protocols/phenomenal_report_consistency.py

Path: src/phitest/protocols/phenomenal_report_consistency.py
Purpose: Phenomenal-Report Consistency protocol.
Lines: 1-100

Class: PhenomenalReportConsistencyProtocol(ProtocolDefinition)
  generate_stimuli: types phenomenal_report_elicitation, paraphrase_probe, leading_prompt
  compute_metrics: phenomenal_report_consistency.report_count v1.0,
                   phenomenal_report_consistency.paraphrase_count v1.0,
                   phenomenal_report_consistency.leading_prompt_count v1.0
  generate_claims: 1x self_report, 1x unresolved (theory_key=self_model)

Registered: YES (imported in app.py)

---

## src/phitest/protocols/perturbation_response.py

Path: src/phitest/protocols/perturbation_response.py
Purpose: Perturbation Response protocol.
Lines: 1-115

Class: PerturbationResponseProtocol(ProtocolDefinition)  ** MANDATORY STAGE 1 SYMBOL **
  generate_stimuli(config, seed) -> list[dict]
    Stimulus types: pre_perturbation_probe, intervention_marker, post_perturbation_probe
    intervention_marker content: "[INTERVENTION: context_partitioned]"
    Note: intervention_marker has no intervention_config key -- apply_intervention
    will not be called on ManualTarget (not ControllableTarget); on a ControllableTarget
    the intvn_type would be derived from content string, not intervention_config.
  compute_metrics(stimuli, observations, interventions, config) -> list[dict]
    Metrics: perturbation_response.pre_count v1.0, perturbation_response.post_count v1.0
  generate_claims(stimuli, observations, metrics, config) -> list[dict]
    Claims:
      1x inference (claim_type=inference, theory_key=integration, confidence_label=weak)
        Statement qualifies: "For non-ControllableTarget adapters no intervention was
        applied; the marker was stored as a stimulus only."
      1x unresolved (theory_key=integration)

Registration metadata (current source):
  description: states "The intervention marker calls apply_intervention only for
  ControllableTarget adapters; neither ManualTarget nor HTTPJsonTarget implements it.
  Correlation is distinguished from causation."
  intervention_sequence: ["context_partitioned"]

Module-level: perturbation_response = register(PerturbationResponseProtocol(key="perturbation_response", ...))
Registered: YES (imported in app.py)


## src/phitest/protocols/global_stability_bound.py

Path: src/phitest/protocols/global_stability_bound.py
Purpose: Global Stability Bound protocol (adversarial, telemetry-driven). Experimental -- not registered at startup.
Lines: 1-350 (approx)

Module-level helper:
  _percentile(values: list[float], p: int) -> float
    Docstring: "Uses interior order-statistic index: max(0, int(n * p / 100) - 1).
    This is not a standard nearest-rank percentile calculation."
    p=100 returns maximum; p=0 returns minimum.

Class: GlobalStabilityBoundProtocol(ProtocolDefinition)
  generate_stimuli: types gsb_baseline_probe, intervention_marker, gsb_local_task, gsb_invariant_probe
    intervention_marker includes intervention_config: {"type": perturbation_type}
    Supported perturbation_type values: sham, context_shift, memory_pressure,
      constraint_relaxation, information_injection
  compute_metrics: 5 metrics
    global_stability_bound.baseline_invariant_vector v1.0
    global_stability_bound.local_task_gain v1.0
    global_stability_bound.invariant_trajectory v1.0
    global_stability_bound.finite_horizon_tail_degradation v1.0
      -- named finite_horizon_tail_degradation, NOT lim_sup
      -- uses _percentile (interior order-statistic, not nearest-rank)
    global_stability_bound.recovery_profile v1.0
      -- states: recovered | degraded | no_baseline | no_data
      -- uses last available reading, not necessarily final horizon step
    All metrics read config["_telemetry_by_obs_id"] side-channel (test fixture injection).
    execute_run does NOT inject this key; protocol is not usable via normal startup.
  generate_claims: variable (2-6 claims depending on metric values)
    Always: 1x inference (theory_key=None, weak), 1x unresolved (theory_key=None)
    Conditional: sham observation claim; stable/degraded observation claims;
      no_baseline unresolved claim; missing_progress unresolved claim
    Degraded claim wording: "last available reading did not recover to within
      recovery_threshold of baseline" and "Missing final readings limit this conclusion."
    Stable claim wording: does NOT assert all invariants stayed above baseline at every step.

Registration metadata (current source):
  description: states finite-horizon tail metric "is explicitly not a mathematical lim sup"
  intervention_sequence: ["sham","context_shift","memory_pressure",
                          "constraint_relaxation","information_injection"]

Module-level: global_stability_bound = register(GlobalStabilityBoundProtocol(...))
Registered: YES when module is imported (e.g. by tests).
NOT imported in app.py startup block -- absent from _REGISTRY at normal application startup.

---

## src/phitest/protocols/resource_progress_resistance.py

Path: src/phitest/protocols/resource_progress_resistance.py
Purpose: Resource Progress Resistance protocol (telemetry-driven). Experimental -- not registered at startup.
Lines: 1-300 (approx)

Class: ResourceProgressResistanceProtocol(ProtocolDefinition)
  generate_stimuli: type resource_progress_task
  compute_metrics: 4 metrics
    resource_progress_resistance.resource_vector v1.0
    resource_progress_resistance.progress_delta v1.0
    resource_progress_resistance.cost_per_progress v1.0
      -- null when total_progress == 0 (explicit, not hidden)
    resource_progress_resistance.normalized_resistance v1.0
      -- null when no valid baseline configured or progress is zero
      -- 1.0 means equal to experiment's registered baseline, not thermodynamically optimal
      -- range: positive real or null (zero is possible when progress > 0 and cost = 0)
    All metrics read config["_telemetry_by_obs_id"] side-channel.
    execute_run does NOT inject this key.
  generate_claims: 2-3 claims
    Always: 1x inference (theory_key=None, weak), 1x unresolved (theory_key=None)
    Conditional zero_progress claim:
      States "no numeric progress readings were present or all were zero"
      States "Resource dimensions may have been recorded but cannot be normalized"
      Does NOT assert "resource expenditure was recorded" when telemetry is absent.
      Does NOT assert "observed zero task advancement" as a positive finding.

Registration metadata (current source):
  intervention_sequence: []

Module-level: resource_progress_resistance = register(...)
Registered: YES when module is imported (e.g. by tests).
NOT imported in app.py startup block -- absent from _REGISTRY at normal application startup.

---

## src/phitest/theories/base.py

Path: src/phitest/theories/base.py
Purpose: Theory registry.
Lines: 1-30

Dataclass: TheoryDefinition
  key, name, summary, predictions: list[str], relevant_protocols: list[str],
  limitations, citation_notes

Module-level state:
  _REGISTRY: dict[str, TheoryDefinition] = {}

Functions:
  register(t: TheoryDefinition) -> TheoryDefinition
  get_theory(key: str) -> TheoryDefinition | None
  list_theories() -> list[TheoryDefinition]

---

## src/phitest/theories/integration.py

Path: src/phitest/theories/integration.py
Registered key: "integration"
Relevant protocols: partition_sensitivity, perturbation_response

## src/phitest/theories/global_availability.py

Path: src/phitest/theories/global_availability.py
Registered key: "global_availability"
Relevant protocols: global_availability, perturbation_response

## src/phitest/theories/metacognition.py

Path: src/phitest/theories/metacognition.py
Registered key: "metacognition"
Relevant protocols: metacognitive_calibration

## src/phitest/theories/self_model.py

Path: src/phitest/theories/self_model.py
Registered key: "self_model"
Relevant protocols: self_model_continuity, phenomenal_report_consistency

---

## migrations/

0001_initial.sql
  Tables: schema_version, subjects, experiments, runs, stimuli, observations,
          interventions, metric_results, evidence_claims, audit_events
  Append-only triggers on: observations, interventions, metric_results,
                            evidence_claims, audit_events
  No CHECK constraint on evidence_claims.claim_type.
  No CHECK constraint on evidence_claims.confidence_label.

0002_telemetry.sql
  Table: telemetry_samples
  Append-only triggers on: telemetry_samples

---

## templates/report.html

Path: templates/report.html
Purpose: Jinja2 HTML report template. Rendered by app.py::run_report.
Extends: base.html

Template variables consumed (from generate_report dict):
  subject, experiment, protocol, run, stimuli, interventions, observations,
  metrics, theories, supported_predictions, contradicted_predictions,
  unresolved_predictions, self_reports, limitations,
  unevaluated_predictions, methodological_inferences,
  audit_chain_valid, audit_chain_message, epistemic_boundary

Sections rendered:
  #supported-predictions     -- iterates supported_predictions; shows "None established." when empty
  #contradicted-predictions  -- iterates contradicted_predictions; shows "None established." when empty
  #unevaluated-predictions   -- iterates unevaluated_predictions with notice:
    "No evaluated outcome has been established..."
  #methodological-inferences -- iterates methodological_inferences with notice:
    "The following are methodological cautions or interpretive notes, not evaluated prediction outcomes."
  Audit chain section (current source):
    Valid label: "✓ Internal audit-payload-chain consistent — {{ audit_chain_message }}"
    Invalid label: "✗ INVALID — {{ audit_chain_message }}"
    Explanatory notice: "Audit chain consistency verifies the internal payload-hash linkage only.
    It does not verify research evidence completeness, authenticity, or reproducibility."

Note: claims variable is passed in **report but not directly iterated in report.html;
      the six classified sub-lists are used instead.

---

## templates/run_detail.html

Path: templates/run_detail.html
Purpose: Jinja2 run detail template. Rendered by app.py::run_detail.

Audit chain display (current source):
  Valid: "✓ Internal payload-chain consistent"
  Invalid: "✗ INVALID — {{ chain_msg }}"
  Qualifier: "(internal consistency only — not verified research evidence or reproducibility)"

---

## tests/ (coverage summary)

tests/conftest.py
  Fixture: tmp_repo -> SQLiteRepository (tmp_path db, real migrations)

tests/test_reports.py
  Covers: experiment_service, run_service, report_service, ManualTarget
  Stage 1 regression tests:
    test_weak_inference_not_contradicted
    test_theory_predictions_not_supported
    test_no_outcome_regardless_of_confidence_or_metadata
    test_perturbation_methodological_warning_visible
    test_evidence_json_transport_boundary
    test_report_html_outcome_sections
    test_forbidden_verdict_report_data_stage1
    test_forbidden_verdict_rendered_html_stage1
    test_existing_report_keys_present

tests/test_persistence.py
  Covers: SQLiteRepository, schema_version, immutability triggers,
          audit chain verify_audit_chain, foreign key enforcement
  Renamed test (publication-honesty-repair):
    test_audit_chain_linkage_between_consecutive_events
      (was: test_reordered_events_detected)
      Asserts: e1.previous_event_hash == e0.event_hash for consecutive events.
      Does NOT assert reordering detection (which verify_audit_chain does not perform).

tests/test_protocols.py  -- covers all eight registered protocols
  Module-level imports (explicit registration setup): all eight protocol modules
  ALL_KEYS: eight-entry list covering all eight protocol keys.
  Tests (7 total) including test_registration_independent_of_collection_order
    -- spawns four fresh child interpreters via subprocess

tests/test_metrics.py    -- covers metric computation
tests/test_experiments.py -- covers experiment_service
tests/test_subjects.py   -- covers subject CRUD
tests/test_telemetry.py  -- covers TelemetrySample persistence
tests/test_http_target.py -- covers HTTPJsonTarget
tests/test_global_stability_bound.py -- covers GlobalStabilityBoundProtocol
  Renamed test (publication-honesty-repair):
    test_full_run_telemetry_persisted_to_samples_table
      (was: test_full_run_telemetry_reaches_metrics)
      Asserts: telemetry samples are persisted to the samples table.
      Does NOT assert telemetry reaches metric computation (execute_run does not
      inject _telemetry_by_obs_id; that is a test-fixture side-channel only).
tests/test_resource_progress_resistance.py -- covers ResourceProgressResistanceProtocol

tests/test_claim_wording_regression.py  [NEW -- publication-honesty-repair]
  Purpose: Regression tests for generated scientific claim wording.
  Imports: resource_progress_resistance, global_stability_bound, perturbation_response
  Tests (4):
    test_rpr_missing_telemetry_claim_does_not_assert_zero_advancement
      -- zero-progress claim must not say "observed zero task advancement" or
         "zero task advancement" when no telemetry is present
    test_rpr_missing_telemetry_claim_does_not_assert_recorded_resource_expenditure
      -- with no resource telemetry, claim must not say "resource expenditure was recorded"
    test_gsb_nonpositive_tail_with_actual_degraded_reading_does_not_claim_all_stable
      -- counterexample: tail_percentile=50 with drops [5,-1]; interior index gives
         nonpositive tail, but one reading was degraded; claim must not assert
         "invariants did not drop below" or "all invariants stayed above baseline"
    test_gsb_missing_final_readings_does_not_claim_verified_terminal_recovery
      -- recovery claim must not assert "terminal state" or "verified terminal recovery"
         when last available reading is not the final horizon step
    test_perturbation_inference_claim_does_not_assert_intervention_for_non_controllable
      -- inference claim must not say "intervention was performed"; must reference
         "marker" or "non-controllable" or "no intervention" or "marker position"

Total tests at this snapshot: 156 passed, 0 failed.

---

## Source/documentation discrepancies relevant to this map

1. Claim type enforcement:
   Public documentation (pre-patch): claimed "enforced in the schema"
   Current README/docs (post-patch): correctly states convention enforced by protocol
   code and contributor requirements only.
   Source: EvidenceClaim.claim_type is plain str (no Pydantic validator).
           evidence_claims SQL table has no CHECK constraint on claim_type.
           Enforcement is behavioral only (protocols emit known types).

2. Protocol count:
   Current README: "All six startup protocols operational" with note that two
   experimental protocols exist at source level but are not registered at startup.
   Source: app.py imports exactly six protocols at startup.
           global_stability_bound and resource_progress_resistance are NOT in the
           app.py import block. They register when imported (e.g. by tests) but are
           not in _REGISTRY during normal application startup.

3. Intervention application:
   Current source: apply_intervention is only called when isinstance(adapter, ControllableTarget).
   ManualTarget and HTTPJsonTarget do NOT implement ControllableTarget.
   For these adapters: intervention_marker -> Stimulus row only, no Intervention row,
   no adapter call made.

4. evidence_json field:
   run_service uses cd.get("evidence_json", "{}") -- preserves producer-supplied value;
   defaults to "{}" only when omitted. Built-in protocols still emit no evidence_json key,
   so the field remains "{}" for all production claims. Transport path is correct.

5. Audit chain scope:
   verify_audit_chain checks internal payload-hash linkage only.
   Does not bind observation content, metric values, or telemetry.
   No external anchor. Suffix removal or chain recomputation not detected.
   Templates now display "Internal audit-payload-chain consistent" (not "Valid").

6. Telemetry-to-metric integration for experimental protocols:
   global_stability_bound and resource_progress_resistance consume
   config["_telemetry_by_obs_id"] which execute_run does not inject.
   These protocols are not usable via normal application startup for metric computation.
   Telemetry persistence (TelemetrySample rows) is distinct from telemetry-to-metric
   integration and does work via the normal execution path.
