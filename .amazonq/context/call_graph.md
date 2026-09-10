# PhiTest Call Graph

Generated from repository source.
HEAD: dc80d0af39a9b8b7398a3a3cfd5f0068a6ef957a
Branch: stage1.5-protocol-registry-self-contained
Working tree at generation: clean
Generated UTC: 2026-09-10T04:15:00Z
Method: Direct source file inspection; static call edge extraction.

Edge notation:
  caller
    -> callee
       source: path:approx-line
       resolution: static | interface-dispatch | dynamic | unresolved

---

## FastAPI entrypoints

HTTP GET /runs/{run_id}/report
  -> app.run_report(request, run_id)
     source: app.py:196  resolution: static

HTTP POST /experiments/{experiment_id}/run
  -> app.trigger_run(request, experiment_id)
     source: app.py:155  resolution: static

HTTP GET /runs/{run_id}
  -> app.run_detail(request, run_id)
     source: app.py:175  resolution: static

---

## Mandatory Stage 1 end-to-end path

### Forward: stimulus -> claim persistence

app.trigger_run
  -> run_service.execute_run(repo, experiment_id, adapter, seed)
     source: app.py:170  resolution: static

run_service.execute_run
  -> repo.get_experiment(experiment_id)
     source: run_service.py:27  resolution: interface-dispatch (Repository)
     notes: concrete impl SQLiteRepository.get_experiment

run_service.execute_run
  -> get_protocol(experiment.protocol_key)
     source: run_service.py:31  resolution: static (registry dict lookup)

run_service.execute_run
  -> protocol.generate_stimuli(exp_config, seed)
     source: run_service.py:53  resolution: interface-dispatch (ProtocolDefinition subclass)
     notes: resolved at runtime by protocol_key

run_service.execute_run
  -> repo.save_stimulus(stim)
     source: run_service.py:65  resolution: interface-dispatch (Repository)

run_service.execute_run [intervention_marker branch]
  -> isinstance(adapter, ControllableTarget)
     source: run_service.py:72  resolution: dynamic (runtime type check)
  -> adapter.apply_intervention(intvn_type, intvn_config)  [if ControllableTarget]
     source: run_service.py:74  resolution: interface-dispatch (ControllableTarget)
     notes: ManualTarget and HTTPJsonTarget do NOT implement ControllableTarget;
            no Intervention row created for these adapters on intervention_marker

run_service.execute_run
  -> adapter.send(content)
     source: run_service.py:88  resolution: interface-dispatch (TargetAdapter)
     notes: concrete impls: ManualTarget.send, HTTPJsonTarget.send

run_service.execute_run
  -> repo.save_observation(obs)
     source: run_service.py:103  resolution: interface-dispatch (Repository)

run_service.execute_run [telemetry branch]
  -> repo.save_telemetry_sample(sample)
     source: run_service.py:118  resolution: interface-dispatch (Repository)
     notes: only when telemetry_allowlist non-empty AND response.metadata non-empty

run_service.execute_run
  -> protocol.compute_metrics(stimuli, observations, interventions, exp_config)
     source: run_service.py:130  resolution: interface-dispatch (ProtocolDefinition subclass)

run_service.execute_run
  -> repo.save_metric_result(mr)
     source: run_service.py:140  resolution: interface-dispatch (Repository)

run_service.execute_run
  -> protocol.generate_claims(stimuli, observations, metric_dicts, exp_config)
     source: run_service.py:147  resolution: interface-dispatch (ProtocolDefinition subclass)
     notes: returns list[dict] with claim_type, statement, theory_key, confidence_label

run_service.execute_run
  -> EvidenceClaim(...) construction
     source: run_service.py:149-157  resolution: static
     notes: evidence_json=cd.get("evidence_json","{}") -- Stage 1: preserves producer value,
             defaults to "{}" only when omitted; built-in protocols still emit no evidence_json

run_service.execute_run
  -> repo.save_evidence_claim(claim)
     source: run_service.py:158  resolution: interface-dispatch (Repository)

SQLiteRepository.save_evidence_claim(c: EvidenceClaim)
  -> INSERT INTO evidence_claims
     source: sqlite_repository.py:220  resolution: static
     notes: append-only; DB trigger prevents UPDATE/DELETE

### Reverse path: report generation

app.run_report(request, run_id)
  -> report_service.generate_report(repo, run_id)
     source: app.py:199  resolution: static

report_service.generate_report
  -> repo.get_run(run_id)
     source: report_service.py:17  resolution: interface-dispatch (Repository)
  -> repo.get_experiment(run.experiment_id)
     source: report_service.py:19  resolution: interface-dispatch
  -> repo.get_subject(experiment.subject_id)
     source: report_service.py:20  resolution: interface-dispatch
  -> get_protocol(experiment.protocol_key)
     source: report_service.py:21  resolution: static (registry lookup)
  -> repo.list_stimuli(run_id)
     source: report_service.py:23  resolution: interface-dispatch
  -> repo.list_observations(run_id)
     source: report_service.py:24  resolution: interface-dispatch
  -> repo.list_interventions(run_id)
     source: report_service.py:25  resolution: interface-dispatch
  -> repo.list_metric_results(run_id)
     source: report_service.py:26  resolution: interface-dispatch
  -> repo.list_evidence_claims(run_id)
     source: report_service.py:27  resolution: interface-dispatch
  -> repo.list_telemetry_samples(run_id)
     source: report_service.py:28  resolution: interface-dispatch
  -> audit_service.verify_audit_chain(repo)
     source: report_service.py:35  resolution: static
     notes: local import inside function body (imported at call time)
  Claim classification (Stage 1):
     supported               = [] always (no confidence-based derivation)
     contradicted            = [] always (no confidence-based derivation)
     unresolved              = claim_type=="unresolved"
     self_reports            = claim_type=="self_report"
     unevaluated_predictions = claim_type=="theory_prediction"  [Stage 1 addition]
     methodological_inferences = claim_type=="inference"        [Stage 1 addition]
  -> returns dict
     source: report_service.py:42-67  resolution: static

SQLiteRepository.list_evidence_claims(run_id)
  -> SELECT * FROM evidence_claims WHERE run_id=? ORDER BY created_at
     source: sqlite_repository.py:230  resolution: static

app.run_report
  -> templates.TemplateResponse("report.html", {"request": request, **report})
     source: app.py:202  resolution: dynamic (Jinja2 template rendering)
     notes: report dict unpacked; report.html iterates supported_predictions,
            contradicted_predictions, unresolved_predictions, self_reports,
            unevaluated_predictions, methodological_inferences,
            metrics, observations, stimuli, interventions, theories

---

## Protocol registration path

app.py module load
  -> import phitest.protocols.partition_sensitivity  (side-effect import)
     source: app.py:21  resolution: static
  -> PartitionSensitivityProtocol instance created at module level
  -> registry.register(instance)
     source: partition_sensitivity.py (module-level call)  resolution: static
  -> _REGISTRY["partition_sensitivity"] = instance

[same pattern for global_availability, metacognitive_calibration,
 self_model_continuity, phenomenal_report_consistency, perturbation_response]

global_stability_bound, resource_progress_resistance:
  NOT imported in app.py -- registered only when imported by tests.
  Not in _REGISTRY during normal application startup.
  tests/test_protocols.py now imports both modules explicitly at module level
  (Stage 1.5), making its registry coverage self-contained.

---

## Audit emission path

run_service.execute_run (at ~10 points)
  -> audit_service.emit(repo, event_type, entity_type, entity_id, payload)
     source: run_service.py:44,47,67,80,105,121,142,160,163,166
     resolution: static

audit_service.emit
  -> repo.get_last_audit_event()
     source: audit_service.py:27  resolution: interface-dispatch
  -> repo.append_audit_event(event)
     source: audit_service.py:38  resolution: interface-dispatch

SQLiteRepository.append_audit_event
  -> INSERT INTO audit_events
     source: sqlite_repository.py:260  resolution: static
     notes: append-only trigger; no UPDATE/DELETE permitted

---

## Target adapter dispatch

app._build_adapter(subject)
  -> ManualTarget(cfg)  [adapter_type=="manual"]
     source: app.py:47  resolution: static (conditional)
  -> HTTPJsonTarget(cfg)  [adapter_type=="http_json"]
     source: app.py:49  resolution: static (conditional)
  -> raises ValidationError  [else]

ManualTarget.send(stimulus)
  -> returns TargetResponse(text=self._response_text)
     source: manual_target.py:16  resolution: static
     notes: no network; no ControllableTarget

HTTPJsonTarget.send(stimulus)
  -> urllib.request.urlopen(req, timeout)
     source: http_json_target.py:50  resolution: static (stdlib)
  -> raises AdapterError on URLError
  -> raises OversizedResponseError if response > MAX_OBSERVATION_LENGTH

---

## Theory lookup path

report_service.generate_report
  -> get_theory(k) for k in theory_keys
     source: report_service.py:33  resolution: static (registry dict lookup)

app.experiment_detail
  -> __import__("phitest.theories.base", fromlist=["get_theory"]).get_theory(k)
     source: app.py:138  resolution: dynamic (runtime __import__ inside handler)
     notes: unusual pattern; functionally equivalent to static import

---

## Source/documentation discrepancies relevant to this map

1. Intervention application:
   Docs imply interventions are applied to the target.
   Source: apply_intervention only called when isinstance(adapter, ControllableTarget).
   ManualTarget and HTTPJsonTarget are not ControllableTarget.
   For these adapters: intervention_marker -> Stimulus row only, no Intervention row.

2. Two protocols not in app.py startup:
   global_stability_bound and resource_progress_resistance have full source and tests
   but are absent from app.py registration block. Not in _REGISTRY at normal startup.

3. evidence_json transport (Stage 1 resolved hardcoding):
   Pre-Stage 1: run_service hardcoded evidence_json="{}" for every EvidenceClaim.
   Stage 1: run_service uses cd.get("evidence_json","{}") -- producer value preserved.
   Built-in protocols still emit no evidence_json key; field remains "{}" in production.
   Transport path is now correct; field is no longer structurally unused.
