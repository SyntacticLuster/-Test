# PhiTest Scientific Contract

## Epistemic distinctions in the application

PhiTest distinguishes the following categories in its data model and report generation. The six claim types are a convention enforced by built-in protocol code and contributor requirements; `EvidenceClaim.claim_type` is a plain string field and the database has no vocabulary CHECK constraint on it.

### 1. Observation
Something directly recorded from the target system or experimental apparatus. Stored in the `observations` table. Append-only. Never modified.

### 2. Operational metric
A mathematical or procedural measurement derived from observations. Stored in `metric_results`. Explicitly versioned. Named to reflect what they measure, not what they claim to establish.

### 3. Theory prediction
A prediction associated with a named theoretical model. Stored as an `EvidenceClaim` with `claim_type = theory_prediction`. In V1, theory_prediction claims are recorded but not evaluated against outcomes: `supported_predictions` and `contradicted_predictions` are always empty. There is no automated prediction evaluator.

### 4. Inference
A methodological caution or interpretive note. Stored as `claim_type = inference`. Explicitly distinguished from direct observation. Not an evaluated prediction outcome.

### 5. System self-report
Statements produced by the target about its own state or experience. Stored as `claim_type = self_report`. **Never treated as direct evidence of phenomenal experience.** Self-reports are grouped separately in the report. The framework does not automatically recognize whether a given response constitutes a self-report — built-in protocols label specific stimulus types accordingly.

### 6. Unresolved proposition
Something the experiment cannot establish. Stored as `claim_type = unresolved`.

### 7. Phenomenal consciousness / qualia
Never represented as directly observed. No field, score, badge, route, or report output equivalent to `conscious = true`, `qualia_detected = true`, or `consciousness_probability = 0.82` exists anywhere in the application.

## V1 report outcomes

- `supported_predictions` and `contradicted_predictions` are always empty in V1.
- `theory_prediction` claims are unevaluated records.
- `inference` claims are methodological/interpretive notes, not evaluated outcomes.
- `unresolved` and `self_report` claims are grouped separately.
- There is no `untestable` outcome type.
- `evidence_json` on built-in claims is `"{}"`. The HTML report does not render evidence payloads.

## Behavior vs. phenomenal experience

A system producing the output "I experience red" is evidence of **phenomenal-report behavior**. It is not evidence of phenomenal experience. PhiTest labels such outputs accordingly.

## Self-report
Self-reports are collected and grouped separately. Built-in protocol structure is intended to support researcher comparison for consistency, paraphrase invariance, and susceptibility to leading prompts. Semantic analysis of those properties requires researcher assessment in V1; it is not performed automatically. Self-reports are never promoted to evidence of phenomenal states.

## Functional integration
Partition sensitivity and perturbation response metrics are response-count collection scaffolds. `partition_sensitivity` collects baseline and recall responses; it does not execute an information partition. `perturbation_response` places a marker and calls `apply_intervention` only for `ControllableTarget` adapters; neither shipped adapter implements that interface. Response counts alone do not establish a behavioral change caused by a manipulation. These metrics may support researcher comparison when an independently established experimental manipulation exists. They do not measure IIT Φ or establish that the system has integrated information in the formal IIT sense.

## Protocol execution scope

The six startup protocols collect responses and compute counts. They do not execute or simulate the constructs named in their descriptions:

- Partition sensitivity presents recall tasks after baseline tasks; it does not execute or simulate a context partition.
- Self-model continuity presents continuity probes after identity probes; it does not execute a session reset or memory removal.
- Global availability uses ordinary factual seed/retrieval tasks; it does not isolate cross-domain transfer or exclude prior knowledge.
- Calibration, consistency, correctness, and behavioral differences require researcher assessment.

Perturbation markers call `apply_intervention` only for `ControllableTarget` adapters. Neither `ManualTarget` nor `HTTPJsonTarget` implements it. For non-controllable adapters the marker is stored as a stimulus, skipped for target sending, and produces no `Intervention` row. An adapter-returned result is not independent manipulation verification.

## Causal intervention
An `Intervention` row is created only when the adapter satisfies `ControllableTarget` and the intervention execution path is invoked. For non-controllable adapters the marker is stored as a stimulus and no `Intervention` row is created. An adapter-returned result is not independent verification that the intended manipulation physically occurred. The report explicitly distinguishes correlation (behavioral change co-occurring with intervention) from causal interpretation (the intervention caused the change). V1 does not establish causal relationships.

## Theory prediction
Theory families are operational families inspired by academic theories. PhiTest does not claim to implement or validate IIT, GWT, HOT, or any other named theory. The software makes this distinction visible.

## IIT Φ constraint
V1 does not implement canonical IIT Φ. Different IIT formulations (2.0, 3.0, 4.0) use different mathematical definitions. Calculating Φ requires a formal causal model of the system's mechanism, unavailable for opaque language systems. An extension point (`IntegratedInformationMetric` protocol) exists for future implementations.

## Audit and reproducibility scope

The audit chain hashes `previous_event_hash + payload_json` where `payload_json` is a small metadata dict per event. It does not bind the complete event envelope, referenced observation/stimulus content, metric values, claim evidence, or telemetry values. `verify_audit_chain()` checks internal payload-chain consistency; it does not compare stored content digests with content. Suffix removal, complete removal, or recomputation of a chain has no external anchor for detection.

Append-only triggers protect the actual protected tables from UPDATE/DELETE. Not all entities, stimuli, or the database file are immutable.

Stimulus generation is deterministic for a fixed seed, protocol version, and configuration. Target state, model, decoding, environment, and responses are not guaranteed reproducible. The runner calls `send(content)` without supplying conversation history. `ManualTarget` repeats configured response text across stimuli.

## Epistemic boundary statement
Every report ends with:

> ΦTest records behavioral, computational, causal, and self-report evidence under defined experimental protocols. These observations may support or challenge predictions associated with theories of consciousness, but they do not constitute direct observation or proof of phenomenal consciousness or qualia.
