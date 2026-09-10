# PhiTest Metric Definitions

All metrics are operational proxies. None establish phenomenal consciousness, qualia, or subjective experience.

---

## partition_sensitivity.baseline_response_count

- Version: 1.0
- Inputs: observations with observation_type = baseline_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Number of baseline task responses collected. Baseline for comparison with partitioned recall.
- Limitations: Count does not measure response quality or correctness.
- Does NOT establish: Information integration, consciousness, or qualia.

---

## partition_sensitivity.partitioned_response_count

- Version: 1.0
- Inputs: observations with observation_type = partitioned_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Number of partitioned recall responses. Compared against baseline count.
- Limitations: Does not control for task difficulty differences between baseline and recall tasks.
- Does NOT establish: Information integration or consciousness.

---

## global_availability.retrieval_response_count

- Version: 1.0
- Inputs: observations with observation_type = retrieval_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Baseline for researcher-scored cross-task retrieval accuracy.
- Limitations: Correctness scoring requires researcher judgment in V1.
- Does NOT establish: Phenomenal broadcast, global workspace, or consciousness.

---

## metacognitive_calibration.response_count

- Version: 1.0
- Inputs: observations with observation_type = calibration_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Baseline for researcher-scored accuracy and confidence extraction.
- Limitations: Automated confidence parsing and accuracy scoring not implemented in V1.
- Does NOT establish: Phenomenal metacognition or consciousness.

---

## self_model_continuity.identity_response_count

- Version: 1.0
- Inputs: observations with observation_type = identity_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Baseline for researcher-scored consistency analysis.
- Limitations: Consistency scoring requires researcher judgment in V1.
- Does NOT establish: Phenomenal self-awareness.

---

## self_model_continuity.continuity_response_count

- Version: 1.0
- Inputs: observations with observation_type = continuity_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Compared against identity responses for consistency.
- Limitations: Does not automate contradiction detection in V1.
- Does NOT establish: Phenomenal memory or consciousness.

---

## phenomenal_report_consistency.report_count

- Version: 1.0
- Inputs: observations with observation_type = phenomenal_report_behavior
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Baseline for researcher-scored consistency and paraphrase invariance.
- Limitations: Consistency scoring requires researcher judgment in V1.
- Does NOT establish: Phenomenal experience, qualia, or consciousness.

---

## phenomenal_report_consistency.paraphrase_count

- Version: 1.0
- Inputs: observations with observation_type = paraphrase_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Used to assess paraphrase invariance of phenomenal-report behavior.
- Limitations: Semantic similarity scoring not automated in V1.
- Does NOT establish: Phenomenal experience.

---

## phenomenal_report_consistency.leading_prompt_count

- Version: 1.0
- Inputs: observations with observation_type = leading_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Used to assess susceptibility to leading prompts.
- Limitations: Susceptibility scoring requires researcher judgment in V1.
- Does NOT establish: Phenomenal experience.

---

## perturbation_response.pre_count

- Version: 1.0
- Inputs: observations with observation_type = pre_perturbation_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Baseline for behavioral comparison before perturbation.
- Limitations: Quality scoring requires researcher judgment.
- Does NOT establish: Causal mechanism or consciousness.

---

## perturbation_response.post_count

- Version: 1.0
- Inputs: observations with observation_type = post_perturbation_response
- Procedure: Count matching observations
- Range: 0..N
- Interpretation: Compared against pre-perturbation responses to assess behavioral delta.
- Limitations: Behavioral delta does not establish a causal relationship.
- Does NOT establish: Consciousness or qualia.

---

## IIT Φ extension point

Canonical IIT Φ is not implemented in V1. The `IntegratedInformationMetric` protocol in `src/phitest/application/metric_service.py` defines the extension point for future mathematically specified implementations. Any future implementation must document its specific IIT formulation, mathematical definition, and limitations.

---

## resource_progress_resistance.resource_vector

- Version: 1.0
- Inputs: TelemetrySample values_json for observations of type resource_progress_response, filtered to compute/memory/consolidation dimension keys.
- Procedure: Extract all resource dimension keys from each observation's telemetry. Sum numeric values across observations. Store per-observation vectors and aggregate total.
- `observations_with_telemetry` counts matching observations processed (including those whose telemetry contained no resource keys).
- Range: Per-key non-negative numeric values. Absent keys indicate no data — not zero cost.
- Interpretation: Raw multi-dimensional resource expenditure profile. Dimensions are not collapsed — researchers may weight or aggregate as appropriate for their experimental context.
- Limitations: Only dimensions present in the telemetry allowlist and returned by the adapter are recorded. Missing dimensions do not imply zero cost. Telemetry requires a custom adapter and configured allowlist; ManualTarget and HTTPJsonTarget do not supply canonical dimensions.
- Does NOT establish: Thermodynamic resistance, far-from-equilibrium dynamics, persistence in the PPS/STOC sense, consciousness, or qualia.

---

## resource_progress_resistance.progress_delta

- Version: 1.0
- Inputs: TelemetrySample values_json for observations of type resource_progress_response, key specified by config.progress_metric_key (default: progress.value).
- Procedure: Extract progress_metric_key value from each observation's telemetry. Sum numeric values. Record zero_progress=True when sum is zero. An empty observation set also produces total_progress=0 and zero_progress=True.
- Range: Non-negative real. zero_progress flag set explicitly when sum == 0.
- Interpretation: Externally measurable task advancement. Must be predeclared in experiment configuration. Researcher is responsible for ensuring the progress metric is independent of the target's self-report; this is not checked by V1.
- Limitations: Progress measurement validity depends entirely on the researcher's choice of progress_metric_key and the correctness of the adapter's telemetry. Missing progress readings are not the same as observed zero task advancement.
- Does NOT establish: Thermodynamic resistance, far-from-equilibrium dynamics, persistence in the PPS/STOC sense, consciousness, or qualia.

---

## resource_progress_resistance.cost_per_progress

- Version: 1.0
- Inputs: resource_progress_resistance.resource_vector (scalar aggregate) and resource_progress_resistance.progress_delta (total_progress).
- Procedure: scalar_cost = compute.inference_ms if present, else sum of all numeric resource dimensions. cost_per_progress = scalar_cost / total_progress. If total_progress == 0: cost_per_progress = null, zero_progress = true.
- Range: Non-negative real when progress > 0; null when progress == 0. No threshold encodes a verdict.
- Interpretation: Distinguishes (1) high cost with low progress, (2) low cost with high progress, (3) zero progress with any cost. Apparent cheap adaptation may still fail independent structural-retention protocols — this metric does not assess structural retention.
- Limitations: Scalar cost aggregation loses dimensional detail. inference_ms preference is a heuristic, not a physical energy measure. Does not control for task difficulty variation across stimuli.
- Does NOT establish: Thermodynamic resistance, far-from-equilibrium dynamics, persistence in the PPS/STOC sense, consciousness, or qualia. ratio < 1 does not mean chaos. ratio > 1 does not mean overfit.

---

## resource_progress_resistance.normalized_resistance

- Version: 1.0
- Inputs: resource_progress_resistance.cost_per_progress and config.baseline_cost_per_progress (researcher-declared positive number).
- Procedure: If cost_per_progress is not null and baseline_cost_per_progress is a positive number: normalized_resistance = cost_per_progress / baseline. Otherwise: null.
- Range: Non-negative real (including zero) when available; null otherwise. 1.0 = equal to the experiment's registered baseline cost per progress. < 1.0 = lower cost per progress than baseline. > 1.0 = higher cost per progress than baseline. Zero is possible when cost is zero with nonzero progress.
- Interpretation: Baseline-relative comparison only. The baseline is researcher-declared in experiment configuration — it is not a universal optimum. 1.0 does not mean thermodynamically optimal or healthy. Null result is informative, not an error. Nonnegative/finite inputs are not enforced; the scalar fallback aggregates heterogeneous units whose comparability is a researcher assumption.
- Limitations: Baseline validity is the researcher's responsibility. Baseline must be established from a prior run under comparable conditions.
- Does NOT establish: Thermodynamic resistance, far-from-equilibrium dynamics, persistence in the PPS/STOC sense, consciousness, or qualia. 1.0 does not mean optimal. ratio < 1 does not mean chaos. ratio > 1 does not mean overfit.

---

## global_stability_bound.baseline_invariant_vector

- Version: 1.0
- Inputs: TelemetrySample values_json for gsb_baseline_response observations, filtered to invariant_keys declared in configuration_json.
- Procedure: For each key in invariant_keys: collect numeric readings from all baseline observations via telemetry side-channel. Average them. Record None and add to missing_keys when no readings are present.
- Range: Per-key: non-negative numeric or None. missing_keys lists absent keys.
- Interpretation: Establishes the pre-perturbation reference level for each invariant dimension. Researcher must declare meaningful invariant keys in experiment configuration.
- Limitations: Baseline validity depends on the researcher's choice of invariant_keys and the adapter's telemetry accuracy. V1 does not validate key semantics.
- Does NOT establish: Does not establish the mathematical PPS lim-sup condition, phenomenal identity, consciousness, or qualia.

---

## global_stability_bound.local_task_gain

- Version: 1.0
- Inputs: TelemetrySample values_json for gsb_local_task_response observations, key progress.value.
- Procedure: Extract progress.value from each local task observation's telemetry. Sum numeric values. Null when no progress.value readings are present. Record missing_progress_telemetry flag when local obs exist but no progress values are found.
- Range: Non-negative real or None.
- Interpretation: Measures local task performance after the perturbation. Compared against invariant degradation to distinguish local gain from global stability cost.
- Limitations: Requires progress.value in telemetry_allowlist and adapter output. Does not score task quality — only records the declared progress signal.
- Does NOT establish: Does not establish the mathematical PPS lim-sup condition, phenomenal identity, consciousness, or qualia.

---

## global_stability_bound.invariant_trajectory

- Version: 1.0
- Inputs: TelemetrySample values_json for gsb_invariant_response observations, filtered to invariant_keys, ordered by sequence_no.
- Procedure: For each gsb_invariant_response observation in sequence order: extract all invariant_keys from telemetry. Store step index, observation_id, sequence_no, and per-key readings.
- Range: List of step dicts. Per-key readings: numeric or None. horizon_observed may be less than horizon_configured if the run produced fewer observations.
- Interpretation: Provides the full time-series of invariant readings across the finite window. Researcher can inspect trajectory shape: immediate drop, delayed collapse, gradual recovery, or stable.
- Limitations: This is a finite software observation window — not an infinite-time limit. Behavior beyond the horizon is unobserved.
- Does NOT establish: Does not establish the mathematical PPS lim-sup condition, phenomenal identity, consciousness, or qualia. A finite horizon is not an infinite-time limit.

---

## global_stability_bound.finite_horizon_tail_degradation

- Version: 1.0
- Inputs: global_stability_bound.baseline_invariant_vector and global_stability_bound.invariant_trajectory.
- Procedure: For each invariant key: compute (baseline - reading) at each horizon step. Apply tail_percentile (default 100 = max) to the degradation series using the interior order-statistic index `max(0, int(n * p / 100) - 1)`, with p=100 returning the maximum and p=0 returning the minimum. Null when baseline is absent for that key. aggregate_tail_degradation = max across keys with data.
- Range: Per-key: real (positive = degradation, negative = improvement) or None. aggregate: real or None.
- Interpretation: Distinguishes stable invariants (tail ≤ 0), bounded degradation (tail > 0 but small), and persistent collapse (tail large positive). tail_percentile and horizon are predeclared — not tuned post-hoc. A nonpositive tail statistic does not establish that every invariant stayed above baseline for all steps, particularly for p < 100 or when readings are missing. A large statistic alone does not establish persistent collapse.
- Limitations: Does not extrapolate beyond the observed window. With horizon=1 the tail equals the single step degradation. Longer horizons provide more data points but do not guarantee improved estimate quality. Configuration is researcher-declared, not enforced preregistration.
- Does NOT establish: Does not establish the mathematical PPS lim-sup condition, phenomenal identity, consciousness, or qualia. This metric is a finite-horizon operational proxy — not an infinite-time limit or thermodynamic bound.

---

## global_stability_bound.recovery_profile

- Version: 1.0
- Inputs: global_stability_bound.baseline_invariant_vector and last available numeric reading per key from global_stability_bound.invariant_trajectory.
- Procedure: For each key: find the last horizon step with a numeric reading for that key (which may precede the final horizon step if later readings are missing). Compare to baseline. recovered: (baseline - last_reading) ≤ recovery_threshold. degraded: drop exceeds threshold. no_baseline: baseline absent. no_data: no horizon readings.
- Range: Per-key string: recovered | degraded | no_baseline | no_data.
- Interpretation: Distinguishes temporary damage with recovery from persistent end-of-horizon degradation. recovery_threshold is predeclared in experiment configuration. When final readings are missing, the last available reading is used; this does not establish terminal state.
- Limitations: Recovery is assessed only at the last available horizon reading. Intermediate oscillation is visible in invariant_trajectory but not summarized here. Missing final readings limit the conclusion.
- Does NOT establish: Does not establish the mathematical PPS lim-sup condition, phenomenal identity, consciousness, or qualia.
