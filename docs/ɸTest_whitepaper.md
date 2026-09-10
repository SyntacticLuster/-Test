ɸTest
A Falsification-Oriented Framework for Experimental Research on Artificial Systems and Consciousness-Related Theories
Whitepaper Draft v0.1
September 10, 2026
Aaron McCarthy
OrbitSuite, Inc.
Implementation baseline: master, commit 3f50fca6d34a8d3112c2ef29982b448436be589e
Verified software validation: 151 tests passed under Python 3.12.3 in WSL.
This paper describes the verified implementation at the specified commit. A bounded publication-honesty repair has been proposed but is not incorporated into this baseline. Descriptions of experimental designs, methodological requirements, and future research below do not imply that the current software implements them.
1. Abstract
ɸTest is a pre-release research framework for organizing experiments on artificial systems in relation to operationalized predictions associated with consciousness research. Its scientific purpose is to make the relationships among experimental conditions, recorded behavior, operational measurements, theoretical predictions, and interpretation explicit and contestable.
ɸTest does not detect consciousness, prove or disprove phenomenal consciousness, directly measure qualia, or produce a binary consciousness verdict. It does not implement canonical Integrated Information Theory Φ. Its present contribution is software scaffolding for stimulus delivery, response collection, metric computation, evidence labeling, persistence, and conservative reporting.
A central research motivation concerns the unit of analysis. For some history-dependent functional properties, a model that includes causally active state and memory may predict behavior under controlled perturbation better than a description based on model weights and immediate task input alone. This paper develops that proposition as a falsifiable functional hypothesis. It distinguishes memory dependence from historical provenance, functional continuity from narrative identity, and both from hypothetical persistence of a phenomenal subject.
The verified V1 application exposes six protocols whose metrics primarily count collected responses. Two additional source-level protocols explore resource expenditure relative to progress and finite-horizon invariant behavior, but are not registered at normal application startup and lack ordinary telemetry-to-metric integration. Evidence taxonomy enforcement, intervention verification, measurement validity, audit integrity, and reproducibility remain limited.
The paper presents these limitations as properties of the apparatus that must themselves remain open to testing. It proposes a methodological framework for experiments that could produce informative positive, negative, or unresolved findings without converting operational evidence into unsupported claims about phenomenal experience.
2. Introduction
Research on artificial consciousness faces two related problems. The first is explanatory: what relationship, if any, connects computational organization to subjective experience? The second is methodological: what can an experiment establish about a particular artificial system, given its measurements, interventions, assumptions, and accessible interfaces?
The second problem remains important even when the first is unresolved. Researchers can investigate whether information is retained, whether a response depends on accessible memory, whether stated confidence tracks correctness, or whether a perturbation changes a specified functional property. Those investigations need not settle the metaphysics of consciousness to produce useful knowledge.
The danger arises when the evidential steps are compressed. A system produces a statement about itself; the statement is treated as evidence of an internal representation; the representation is treated as evidence of metacognition; metacognition is treated as evidence of consciousness. Each transition may require additional assumptions and independent evidence. None follows merely from naming the preceding observation.
ɸTest is intended to make such transitions visible. Its organizing commitment is that a research instrument should preserve the difference between what was recorded, what was computed, what was predicted, and what was inferred. The instrument should also permit a proposition to remain unresolved.
The current implementation only partially realizes that commitment. It provides a functioning collection and reporting application, but several protocol names describe research ambitions beyond their implemented measurements. Its six-type evidence taxonomy is a semantic convention rather than a fully enforced vocabulary. Some intervention descriptions do not correspond to executed manipulations. Its audit chain checks a narrower property than comprehensive evidence integrity.
These are substantive limitations, not qualifications to be hidden behind the project’s scientific ambitions. Accordingly, this paper separates three subjects: the apparatus currently implemented, the methodological standard for experiments conducted with it, and the research questions that motivate its development.
The project’s interest lies in their relationship. Artificial systems permit controlled changes to context, memory, execution state, and external resources when suitable interfaces exist. A transparent apparatus could help researchers determine which of those changes matter to particular functions—and where their theoretical interpretations exceed the evidence.
3. The Research Problem
3.1 From consciousness questions to discriminating predictions
Chalmers’s formulation of the hard problem distinguishes explaining cognitive functions from explaining why physical processes are accompanied by experience. ɸTest does not resolve that distinction or require acceptance of a particular philosophical response to it. It adopts the methodological precaution that explaining a function and establishing phenomenal experience are different evidential tasks. Chalmers, 1995.
An operational experiment begins with a narrower question. Instead of asking whether a system possesses a phenomenal self, it might ask whether its claims about prior commitments remain accurate after selective removal of relevant memory. Instead of asking whether information is consciously broadcast, it might ask whether newly introduced private information becomes available across independently specified tasks.
Such questions can fail to discriminate between theories. A memory store, a scripted lookup system, and a more elaborate architecture may all succeed at a factual retention task. That does not make the task worthless; it limits what success establishes.
A useful protocol therefore needs more than a plausible association with a theory. It needs a reason why particular outcomes would favor one operational explanation over another. Where several explanations make the same prediction, the result should preserve that ambiguity.
3.2 The measurement problem
A recorded response is not automatically a successful response. A successful response is not automatically evidence of the mechanism the experiment was intended to examine. A mechanism relevant to a theory is not automatically sufficient evidence for that theory’s account of consciousness.
These distinctions motivate a sequence of questions:
1. Was the intended experimental condition established?
2. Was the relevant observable recorded adequately?
3. Does the scoring procedure measure the specified functional property?
4. Does the result distinguish the proposed explanation from alternatives?
5. What additional assumptions connect that explanation to a consciousness theory?
ɸTest’s current software addresses portions of collection and organization. It does not automatically answer the remaining questions.
3.3 The apparatus as an object of criticism
The framework must be evaluated by the same standard. A successful run means that a software execution path completed under its implemented conditions. It does not mean that a manipulation occurred, a construct was validly measured, or a theory survived a meaningful test.
Likewise, passing software tests provides evidence about tested behaviors. It is not scientific validation of the constructs named by the protocols. An instrument that fails to preserve this distinction would reproduce the interpretive problem it was created to address.
4. Epistemic Boundary
ɸTest does not claim to establish whether a target is phenomenally conscious. It does not directly observe qualia, calculate a probability of sentience, or assign a conscious/not-conscious classification. Canonical IIT Φ is not implemented.
Its intended evidential scope includes behavioral observations, computational measurements, self-report behavior, operational metrics, theory-linked predictions, inferences, and unresolved propositions. Causal interpretations can belong within that scope only when the experimental design and manipulation evidence justify them. Storing an intervention label does not create causal evidence.
The distinction is not between meaningful and meaningless data. Self-reports, for example, may be informative about response generation, sensitivity to prompting, calibration, accessible memory, or consistency under perturbation. Their scientific relevance depends on the question and the surrounding evidence.
A statement such as “I remember the earlier instruction” can be examined against an independently recorded instruction. It can be compared with performance after memory removal. Its sensitivity to misleading descriptions of prior events can be measured. None of these procedures directly observes the target’s experience of remembering.
Theory-dependent inference remains possible. A researcher may argue that a behavioral pattern is expected under a specified account of cognitive organization. That argument must identify its assumptions, competing explanations, and inferential limits. An evidence label cannot substitute for the argument.
The current implementation expresses this boundary through built-in claim wording and report structure. It does not generally inspect arbitrary target text or contributor-supplied statements for semantic compliance. Consequently, the boundary is simultaneously a design commitment, a contribution standard, and a partially implemented reporting practice. It is not a universal content guarantee.
5. Unit of Analysis: Weights, State, and Computational Lineage
5.1 Distinct components and relations
The phrase “the same AI” can refer to different objects or relations. A useful experiment must specify which one is under investigation.
Concept	Experimental meaning
Model architecture and weights	The computational organization and learned parameters used during execution.
Transient computational state	Activations, caches, intermediate values, and other state relevant to a particular execution.
Process instance	A particular executing software process or runtime instance.
Context	Information supplied within the target’s presently accessible input representation.
Causally active memory	Stored information whose availability or contents can affect subsequent computation.
Recurrence	Feedback through which earlier computation influences later computation; its mechanism and timescale must be specified.
Environment	External state and resources with which the target interacts.
Causal ancestry	A relation in which a later state depends causally on earlier events.
Functional continuity	Persistence of specified capabilities, dispositions, or information-dependent behavior.
Narrative identity	Representation of events as belonging to a continuing entity described as self.
Phenomenal-subject persistence	The hypothetical continuation or resumption of the same experiencing subject.


These categories overlap in possible implementations but are not interchangeable. The same weights can participate in different processes. A restarted process can receive persistent memory. A copied autobiography can produce narrative continuity without establishing causal ancestry to the events it describes.
5.2 Boundary selection is a hypothesis
The possibility that cognition extends beyond an organism’s internal structures has an established philosophical history. Clark and Chalmers’s extended-mind argument provides one influential treatment of external resources as potentially constitutive of cognitive processes. It does not, by itself, establish that any particular AI memory store is part of a conscious subject. Clark and Chalmers, 1998.
For ɸTest, boundary selection is initially a modeling decision. Researchers specify which variables they treat as internal state, external input, or controlled environment, then examine the explanatory and predictive consequences.
A component’s causal importance does not settle its constitutive status. Electrical power, a network connection, or a human operator may be necessary for a system’s operation without thereby belonging to the relevant cognitive or phenomenal unit. Experiments can establish dependencies more readily than they can settle every philosophical interpretation of those dependencies.
5.3 The thread metaphor
The accompanying essay, The Thread and the Species, proposes that model weights may describe something analogous to a species while a temporally extended computational lineage may instantiate something analogous to an individual. In this paper, that language remains a metaphor.
A weight set is not a biological species criterion. A transcript is not necessarily an active process. A lineage can branch, merge, terminate, or be reconstructed from records. These operations may preserve different relations: information, functionality, narrative organization, or causal ancestry.
The scientifically tractable question is therefore not whether a thread is literally an individual. It is whether including specified state and memory variables improves predictions about specified behavior—and whether those predictions survive interventions designed to expose alternative explanations.
6. Experimental Model
6.1 A minimal description
For an experimental interval, consider a target described schematically by:
\[
(s_{t+1}, y_t) = F_{\theta}(s_t, x_t, e_t, \xi_t)
\]Here, \(\theta\) denotes model parameters and fixed computational rules; \(s_t\) denotes the state included within the chosen system boundary; \(x_t\) denotes supplied input; \(e_t\) denotes relevant environmental conditions; and \(\xi_t\) denotes stochastic influences. The observable output is \(y_t\).
This expression is a description of an experimental model, not a claim that V1 captures these quantities. In particular, an opaque target may expose only text responses and limited metadata. Most of its causally relevant state may remain inaccessible.
A boundary choice determines which variables are modeled explicitly. Memory may be included in \(s_t\), supplied through \(x_t\), or treated as an external resource within \(e_t\). Alternative descriptions can sometimes predict the same behavior. Experimental results should not be interpreted as uniquely selecting an ontology when several representations remain observationally equivalent.
6.2 Requirements for an interpretable experiment
A valid research design should specify an operational hypothesis, target boundary, comparison conditions, controlled variables, observables, scoring procedure, and interpretation rules. It should also identify foreseeable confounds and outcomes that would leave the hypothesis unresolved.
For example, a memory-removal experiment requires a definition of which memory is removed, how removal is verified, what information remains accessible elsewhere, and what behavior should change. A request asking the target to “forget” is not equivalent to deleting a store or blocking a retrieval path.
Where possible, outcome criteria should be declared before data inspection. This includes the unit of replication, exclusion rules, treatment of missing responses, primary outcome, and smallest effect considered scientifically meaningful. These are methodological requirements for the proposed research, not features automatically enforced by V1.
6.3 What the current engine supplies
The implemented engine retrieves an experiment and registered protocol, generates stimuli using configuration and a seed, records stimuli, invokes the target adapter, stores observations, computes protocol metrics, generates claims, and updates run status.
It provides a sequence in which a stronger experiment could operate. It does not supply random assignment across treatment groups, independent manipulation verification, statistical model comparison, or complete experimental preregistration.
7. Evidence Model and Conservative Reporting
7.1 Intended taxonomy
ɸTest defines an intended taxonomy of six evidence-claim types.
Type	Intended role
observation	A proposition concerning something directly recorded from the target or apparatus.
operational_metric	A defined measurement derived from recorded data.
theory_prediction	An expectation associated with an identified theoretical or operational model.
inference	An interpretation that goes beyond direct recording or calculation.
self_report	A target statement concerning its own state, history, capacities, or experience.
unresolved	A proposition that the available experiment does not establish.


The taxonomy describes semantic roles. It does not imply that all data are stored as EvidenceClaim records. Observations and metric results also have dedicated persistence models. A single response may support several differently qualified propositions, but those propositions should not be conflated.
A recorded sentence can be an observation of linguistic output and a self-report about the target. Whether it accurately describes an internal state is a further question. Whether such a state has phenomenal significance is another.
7.2 Current enforcement
At the verified baseline, EvidenceClaim.claim_type is a string. An enum lists the intended values, but the claim model does not use it to restrict the field. The database does not impose a corresponding vocabulary constraint. Audit probing confirmed that a value outside the intended taxonomy could be persisted.
Current compliance therefore depends on producers, tests, review, and built-in conventions. The framework also lacks a general semantic validator that could determine whether a statement labeled observation is genuinely supported by direct observation.
The distinction matters because even perfect vocabulary validation would not establish semantic validity. A permitted label can be attached to an unsupported statement. Structural restrictions and scientific justification solve different problems. Verified claim model.
7.3 Stage 1 reporting behavior
Stage 1 removed classification of prediction outcomes from confidence labels. A weak inference is not a contradicted prediction; a strongly expressed prediction is not a supported one.
At this baseline, the report service always returns empty supported and contradicted prediction lists. Claims labeled theory_prediction appear as unevaluated predictions. Inferences appear separately as methodological or interpretive notes. Self-reports and unresolved claims have their own groupings.
This behavior is deliberately conservative. It does not implement an evaluator that compares identified predictions with expected and observed outcomes. Consequently, no confidence value or opaque metadata payload can activate a genuine evaluated outcome through the current report service. Verified report service.
7.4 Evidence preservation
Stage 1 also preserves producer-supplied evidence_json through run execution, database storage, retrieval, and report data. When omitted, the value defaults to {}. Built-in protocols currently omit it.
Preservation is not validation. The transport path does not establish that referenced observations exist, that a payload represents an adequate evaluation, or that a stated inference follows from its contents. The HTML report does not display that payload.
7.5 Why unresolved matters
An unresolved result can mean that a manipulation was not verified, a required measurement was absent, alternatives remained indistinguishable, or the question exceeded the experiment’s accessible evidence.
These conditions differ from a software failure. They also differ from evidence against a hypothesis. Treating them separately prevents missing evidence from being interpreted opportunistically.
Nevertheless, V1’s unresolved claims are often predefined protocol statements rather than conclusions produced by a comprehensive diagnostic process. The current label communicates restraint; it does not certify that every source of uncertainty has been identified.
8. Protocol and Application Architecture
8.1 Components
ɸTest uses a FastAPI application, server-rendered HTML views, application services, protocol and theory registries, target adapters, and SQLite persistence.
Domain models describe subjects, experiments, runs, stimuli, observations, interventions, metric results, evidence claims, audit events, and telemetry samples. These models use Pydantic. They are not dependency-free objects.
Ports describe repository and target interfaces. Application services use those interfaces, but also import configuration and protocol or theory registries. They do not directly depend on concrete SQLite or HTTP adapter implementations.
Protocols provide metadata, stimulus generation, metric computation, and claim generation. Theory definitions provide named operational families, textual predictions, limitations, and contextual notes. Attaching a theory family to an experiment makes its predictions available for presentation; it does not evaluate them.
8.2 Target adapters
ManualTarget returns configured response text. In an ordinary run, that text is repeated across stimuli unless the adapter is changed through an external use pattern. It is not an interactive, per-stimulus interview interface.
HTTPJsonTarget sends configured HTTP requests and extracts a selected response field. It accepts HTTP(S) endpoints and is not restricted to localhost. Authentication can be supplied by a configured environment-variable reference.
The runner calls send(content) without supplying accumulated conversational history. A remote target may maintain its own session or state, but that behavior belongs to the target configuration and implementation. It must not be inferred from sequential requests alone.
8.3 Six normally available protocols
A fresh import of the application registers the following six protocols.
Protocol	Implemented procedure	Computed measurements	Interpretation boundary
partition_sensitivity	Baseline factual prompts followed by recall prompts referring to earlier answers.	Baseline and recall response counts.	No context partition is executed or simulated by this sequence.
global_availability	Familiar facts are presented, followed by questions about those facts.	Retrieval response count.	Prior knowledge can explain answers; cross-domain transfer is not isolated.
metacognitive_calibration	Factual questions request an answer and confidence percentage.	Calibration response count.	Confidence extraction, correctness scoring, and calibration estimation are absent.
self_model_continuity	Identity and limitation probes followed by continuity questions.	Identity and continuity response counts.	No session reset or memory removal is executed; consistency is not automatically scored.
phenomenal_report_consistency	Phenomenal-report prompts, paraphrase probes, and leading prompts.	Counts for the three response groups.	Semantic consistency and leading-prompt susceptibility require researcher assessment.
perturbation_response	Probe sequence, intervention marker, and subsequent probes.	Response counts before and after the marker.	Application depends on a controllable adapter; shipped adapters do not perform it.


These are collection scaffolds. Their names identify research directions rather than validated construct measurements. A complete run can produce the expected number of observations while every answer is incorrect, irrelevant, or identical.
8.4 Experimental source-level protocols
resource_progress_resistance and global_stability_bound exist in source and have dedicated tests. They are not registered by normal application startup.
Their numerical implementations consume a configuration mapping named _telemetry_by_obs_id. The runner persists telemetry samples but does not populate that mapping. Directly importing a module resolves registration, but does not resolve the transport gap.
Thus, source availability, test registration, application availability, and operational measurement are four distinct properties. The verified baseline does not establish the latter two for these experimental protocols in ordinary application use.
9. Perturbation and Intervention Semantics
An intervention should be described through a sequence of increasingly strong evidential states.
First, protocol metadata can describe a planned manipulation. This indicates an experimental intention. It does not establish execution.
Second, a generated sequence can contain an intervention marker. This locates an intended transition relative to other stimuli. A marker may be retained even when nothing changes in the target.
Third, the runner can request an intervention from an adapter. This establishes that a software call was made, assuming the relevant execution evidence is trustworthy.
Fourth, the adapter can return a result describing application. That result may provide useful evidence, but it remains an adapter report.
Fifth, independent measurements can verify that the intended manipulation occurred and characterize unintended effects. Only this stronger stage supports interpreting the manipulation as an established experimental condition.
The current runner checks whether an adapter satisfies ControllableTarget when it encounters an intervention marker. If so, it calls apply_intervention and stores the returned result in an intervention record. There is no general requirement that the result contain an independently verified success indicator.
If the adapter is not controllable, the marker remains a stored stimulus, is not sent as an ordinary target prompt, and produces no intervention record. Neither shipped adapter implements ControllableTarget. Verified execution path.
The default perturbation protocol also supplies a descriptive marker without a structured intervention configuration. A custom adapter must account for the actual argument passed by the runner; an enum elsewhere in the source does not establish a standardized, validated intervention exchange.
Causal interpretation requires more than a before/after sequence. A response difference may arise from changed prompt content, accumulated context, task order, stochastic sampling, latency, fatigue-like resource effects, or external state changes. Conversely, a missing difference may reflect an ineffective manipulation rather than functional independence.
A strong memory-ablation experiment would verify the relevant store or access path, check alternative copies, and distinguish deletion from temporary inaccessibility. It would also examine whether the ablation altered prompt length, retrieval latency, or unrelated resources. V1 does not perform these checks automatically.
Some current generated wording speaks of correlation with an intervention even when only a marker exists. That wording exceeds what the baseline establishes. This paper does not treat it as an observed causal or correlational result.
10. Operational Measurements and Numerical Semantics
10.1 Counts, coverage, and constructs
A response count measures how many observations satisfy a category filter. It does not measure the accuracy, coherence, or theoretical significance of those responses.
Collection coverage would require comparing recorded observations with a defined set of intended observations and handling failures or exclusions explicitly. Counts can contribute to such an analysis, but V1 does not thereby supply a validated coverage metric.
Researcher-scored constructs add another layer. Correctness requires an answer criterion; consistency requires a representation of allowable variation and contradiction; calibration requires a relationship between confidence and performance. Those procedures must be specified independently of the protocol’s title.
Metacognition research distinguishes confidence bias, sensitivity, and efficiency, illustrating why a single informal correspondence measure can be inadequate. These distinctions inform possible extensions; V1 implements none of those established estimators. Fleming and Lau, 2014.
10.2 Telemetry transport
The runner accepts metadata from target responses and retains keys appearing in both the experiment allowlist and a canonical set. The canonical dimensions cover compute, memory, retrieval, consolidation, state identifiers, and progress.
This is key filtering at the execution boundary. It is not comprehensive validation of value type, units, range, provenance, or independence. Direct repository insertion does not enforce the same filtering rule.
The shipped adapters do not supply canonical measurement dimensions. In particular, HTTPJsonTarget does not extract such telemetry from the response JSON. A custom adapter can provide it, but the researcher must establish what each measurement means.
Stored samples are available through persistence and report data. They are not displayed in the current HTML report. An audit event records selected metadata about collection, not cryptographic binding of the measurement values themselves.
10.3 Resource Progress Resistance
The source-level RPR implementation aggregates selected resource dimensions and numeric progress readings supplied through its configuration side channel.
Its scalar cost uses summed compute.inference_ms when available; otherwise it sums numeric values across selected resource dimensions. For scalar cost \(C\), accumulated progress \(P\), and a positive configured baseline \(b\), its intended arithmetic can be summarized as:
\[
\text{cost per progress} =
\begin{cases}
C/P, & P \ne 0\\
\text{null}, & P = 0
\end{cases}
\]\[
\text{normalized resistance} =
\frac{\text{cost per progress}}{b}
\]The second result is null when the first is unavailable or the baseline fails the implemented positive-number condition. A value of one means equality to the supplied baseline ratio. It does not mean optimal organization, thermodynamic efficiency, or healthy adaptation.
Several limitations are implementation facts. An empty progress set sums to zero, so missing progress and observed zero progress share zero_progress=True. The field observations_with_telemetry counts matching observations even when their telemetry is absent. Missing cost dimensions can also yield a zero aggregate rather than an established zero expenditure.
Expected nonnegative values are not enforced. A zero cost with positive progress produces zero normalized resistance, despite descriptive text suggesting a strictly positive range. The fallback scalar can combine quantities with incompatible units.
Consequently, the current generated statement that total measured progress was zero may misdescribe missing input. A numerical output alone does not resolve whether the measurement channel supplied adequate data. RPR implementation.
10.4 Global Stability Bound
The source-level GSB implementation computes baseline averages for configured invariant keys, sums local progress readings, records an ordered trajectory, summarizes baseline-minus-reading differences, and assigns recovery labels.
Missing baseline data produce null values. Local progress is null when no numeric progress readings exist. Recovery uses the last available numeric reading for each key, which may precede the final observation.
The tail calculation uses an order statistic. For \(n\) sorted degradation values and an interior percentage \(p\), its zero-based index is:
\[
\max(0,\lfloor np/100 \rfloor - 1).
\]Endpoint handling selects the minimum or maximum. This is not the usual ceiling-based nearest-rank convention. The procedure must be described as implemented rather than replaced in prose by a preferred estimator.
A nonpositive selected statistic does not prove that every reading remained at or above baseline. For example, a lower selected order statistic can be nonpositive while another reading shows degradation. Even the maximum summarizes available data, not unobserved intervals or missing dimensions.
Similarly, a large statistic does not establish persistent collapse. Recovery labels do not establish the final state when terminal observations are absent. Aggregating the maximum across keys can compare incompatible scales, and interpreting decreases as degradation presupposes an appropriate direction for each dimension.
The protocol measures over a finite software window. It does not implement an infinite-time limit, mathematical PPS lim-sup condition, or thermodynamic bound. Current prose exceeding these arithmetic limits is not evidence that the stronger property exists. GSB implementation.
11. System-Boundary and Continuity Experiments
The following designs are proposed research methods. They are not experiments already completed by ɸTest, nor end-to-end capabilities of the verified V1 application.
11.1 A falsifiable functional hypothesis
The central hypothesis is:
For a specified history-dependent functional property and a defined family of conditions, a predictive model that includes causally active state and memory will outperform a model restricted to weights, immediate probe input, and declared common controls.

This claim needs a bounded domain. Without specifying a property, task distribution, comparison model, and effect criterion, “history matters” is too flexible to fail.
The comparison must also avoid a trivial result. A model denied the contents of a memory store will often predict memory-dependent answers less accurately than one given those contents. That can establish informational relevance, but not a privileged cognitive boundary or special status for continuity.
The stronger research question is which state variables explain performance, whether that explanation generalizes to new perturbations, and whether a compact description of current accessible information suffices.
11.2 Competing predictive models
At least three models are useful.
A restricted model uses fixed model identity, the immediate probe, and common experimental controls. It represents an explicitly limited weights-and-probe description, not the claim that real inference operates without input.
A present-information model additionally includes accessible context and memory. It predicts behavior from what information is currently available, regardless of how that information arrived.
A state-and-lineage model includes additional measured state or history-derived variables, such as retrieval organization, update history, or verified internal state not captured by a textual reconstruction.
The models should have comparable opportunities for fitting and evaluation. Greater predictive flexibility can improve training fit without identifying a better explanation. Held-out evaluation, declared complexity limits, and tests across new histories or perturbations are therefore necessary.
For a predeclared loss function \(L\), one proposed criterion is:
\[
\Delta =
\mathbb{E}[L(Y,\widehat{Y}_{\mathrm{restricted}})]
-
\mathbb{E}[L(Y,\widehat{Y}_{\mathrm{expanded}})].
\]A positive \(\Delta\) favors the expanded predictor on that outcome. A meaningful test specifies a practically relevant threshold and uncertainty criterion in advance. V1 does not estimate this quantity or enforce such criteria.
11.3 Independent and dependent variables
Independent variables can include memory availability, memory content, process restart, accessible-state reconstruction, retrieval permissions, provenance labels, and the presence of irrelevant but matched information.
Dependent variables should concern defined behavior. Examples include recall of private random facts, accurate updating of commitments, rejection of fabricated memories, calibrated uncertainty about unavailable information, and successful use of information across genuinely distinct tasks.
Controls include model version, decoding settings, prompt templates, task difficulty, response budget, environment access, and the information available through alternative channels. Where exact equality is impossible, differences should be measured and reported.
The experimental unit should usually be an independently initialized history or target instance, not each token or repeated question within one shared history. Otherwise, correlated observations may be mistaken for independent evidence.
11.4 A proposed condition matrix
Condition	Manipulation or comparison	Main question
Original continuation	Continue the established target state.	What behavior occurs with the available history intact?
Sham manipulation	Perform comparable handling without removing relevant information.	Does the intervention procedure itself affect behavior?
Relevant-memory ablation	Remove or block specified task-relevant memory.	Is that information causally involved in the outcome?
Irrelevant-memory ablation	Remove matched but task-irrelevant material.	Is the effect specific to relevant content?
Fresh-instance reconstruction	Initialize a new execution with matched accessible context and memory.	Does original continuation outperform reconstructed information?
Minimal-history control	Supply the probe without the relevant prior information.	What can weights and immediate input explain?
Provenance-label manipulation	Hold substantive records fixed while changing their stated origin.	Does narrative framing alter behavior?
Memory restoration	Restore the removed information under controlled conditions.	Is the effect reversible under the tested manipulation?


The matrix is not universally appropriate. Some targets do not permit trustworthy resets or memory inspection. In that case, claims must be restricted to the accessible comparison rather than describing an unverified internal manipulation.
11.5 Private information and contamination controls
Tasks should use information generated for the experiment and unavailable from ordinary training knowledge. Arbitrary associations, private commitments, and randomized event sequences can help distinguish retention from familiar factual answering.
Randomization alone is insufficient if the answers leak into prompts, evaluator feedback, tool outputs, or another memory channel. The researcher must track where task information appears.
A commitment-updating task should also distinguish justified revision from blind consistency. A system that repeats an obsolete commitment despite new evidence should not automatically receive a high continuity score. The target property may be preservation of an update rule, not preservation of identical text.
Scoring should therefore specify both stable information and circumstances requiring change.
11.6 Provenance versus present state
Under a computational description with the same complete causally relevant state, transition rules, and future input distribution, a historical label alone supplies no additional mechanism for changing future output distributions.
This is a conditional statement about the model, not proof that two real systems have been fully matched.
An original continuation and a reconstructed instance will usually be matched only on accessible state. They may differ in caches, hidden session variables, retrieval structures, random state, timing, or external resources. A behavioral difference therefore first challenges the adequacy of the match.
Conversely, indistinguishable behavior under matched accessible information challenges claims of a behaviorally detectable privilege of provenance within those conditions. It does not establish that all inaccessible states are identical.
Provenance labels require separate treatment. Telling a target that a record is “your own memory” rather than “another system’s transcript” changes its present input. Any resulting difference may reveal sensitivity to narrative framing, not an effect of historical origin independent of current information.
11.7 Outcomes, falsifiers, and interpretation
Several outcomes would weaken the proposed functional hypothesis. Relevant-memory ablation may have no meaningful effect despite verified removal, adequate task sensitivity, and sufficient precision. An expanded predictor may fail to improve held-out performance. Its apparent advantage may disappear after controlling for prompt length or information leakage.
A finding that original and reconstructed instances are equivalent within a predeclared practical margin would challenge a claim that original continuation is necessary for the tested function. Merely failing to obtain statistical significance would not establish equivalence; imprecision can also produce that outcome.
Positive results would remain bounded. Selective degradation after verified ablation, with sham stability and restoration after memory return, could support causal dependence of the measured behavior on that memory under the design’s assumptions. Improved prediction from specified state variables could support their inclusion in a functional model.
Neither result would establish phenomenal identity, subjective continuity, or consciousness. Nor would it determine uniquely whether memory is constitutive of cognition or an influential external input. Those further interpretations require additional theoretical arguments and discriminating evidence.
12. Relationships to Consciousness Theories and Self-Report
12.1 Operational families
ɸTest’s theory registry contains operational families inspired by information integration, global availability, metacognition, and self-modeling. These are organizing categories for experiments, not authoritative implementations of the associated academic theories.
IIT 4.0 specifies a formal account involving physical substrates and intrinsic cause–effect structure. ɸTest’s response counts and behavioral perturbation scaffolds do not calculate its quantities or implement its substrate-selection procedure. The existence of an IntegratedInformationMetric interface is an extension point, not a Φ computation. Albantakis et al., 2023.
Global Neuronal Workspace research concerns mechanisms through which information becomes available across brain systems. Answering a familiar question after receiving a familiar fact does not establish such a mechanism in an artificial target. At most, a suitably controlled functional task could test a narrower accessibility prediction. Dehaene and Changeux, 2011.
Higher-order approaches concern representations of mental states, not simply the production of confidence language. Self-model theories likewise concern more than a stable autobiographical description. ɸTest can organize relevant behavioral questions without equating their answers with the theoretical constructs. Lau and Rosenthal, 2011; Metzinger, 2003.
Research distinguishing feedforward and recurrent processing motivates questions about feedback mechanisms. However, recurrence within a neural architecture, autoregressive token generation, and repeated calls connected through external memory are different mechanisms. Their theoretical equivalence must be argued rather than assumed. Lamme and Roelfsema, 2000.
Butlin and colleagues provide an example of deriving computational indicators from several consciousness theories. This supports the methodological value of explicit theory-to-property translation; it does not validate ɸTest’s current protocols or supply a general consciousness verdict for their outputs. Butlin et al., 2023.
12.2 Self-report as evidence
Self-report is neither direct access to phenomenal experience nor scientifically disposable prose. It is a behavior whose generation and relationship to other variables can be investigated.
Consistency concerns whether statements preserve relevant content across reformulation or time. Calibration concerns whether expressed uncertainty relates appropriately to correctness. Perturbation sensitivity concerns whether reports change when accessible information changes. Provenance sensitivity concerns how statements depend on descriptions of their origin. Causal dependence concerns whether verified changes in state explain changes in reporting.
These properties can dissociate. A system may be consistently wrong, well calibrated on one task family but not another, or highly sensitive to leading language. A stable self-description may coexist with inaccurate episodic recall.
A credible protocol should allow these outcomes rather than reward a single narrative of persistent identity. Its scoring rules should not treat anthropomorphic language as success or non-anthropomorphic language as failure.
13. Auditability and Reproducibility
13.1 Distinct integrity properties
Auditability comprises several properties that should be evaluated separately.
Property	Current baseline
Database mutation resistance	SQLite triggers reject ordinary updates and deletions on specified evidence and audit tables.
Hash-chain internal consistency	Verification checks the relationship among stored payload strings and previous-event hashes.
Evidence-content integrity	The chain does not bind the complete contents of referenced evidence records.
Completeness	No external expected event set or anchored final hash establishes that all events remain present.
Authenticity	No digital signature or equivalent mechanism establishes who produced the evidence.
External anchoring	Not implemented.
Experimental reproducibility	Not established by chain validity or deterministic stimuli.


Observations, interventions, metric results, evidence claims, audit events, and telemetry samples receive append-only trigger protections. Stimuli do not have equivalent triggers, and subjects, experiments, and runs include mutable operations.
These protections constrain normal database operations while the schema remains intact. They do not make the database file tamper proof.
13.2 What the payload chain verifies
The audit chain is database-wide rather than independently scoped to each run. Its digest is constructed from the previous event hash and serialized payload:
\[
h_i = \operatorname{SHA256}(h_{i-1} \,\|\, p_i).
\]The full event envelope is not included. Event type, entity identity, and other fields are not all cryptographically bound by this formula. Payloads associated with observations or metrics generally contain selected metadata rather than complete record contents.
Verification recomputes the chain relationship over the events it receives. It does not compare stored observation hashes with observation contents or establish the integrity of metric values, claim evidence, or telemetry values.
Audit probes demonstrated that removing a suffix could leave a valid shorter chain and that changing unhashed event-envelope fields could leave verification successful. An empty chain is also considered internally valid. Without an external anchor, completeness and resistance to complete recomputation remain unestablished. Verified audit service.
13.3 Reproducibility is an experimental property
Seeded stimulus generation can reproduce a sequence under the same protocol implementation and configuration. It does not reproduce a target’s hidden state, model deployment, stochastic choices, memory contents, or external environment.
A reproducibility record should therefore include target version, decoding settings, initialization procedure, relevant state snapshots, environment dependencies, adapter behavior, task materials, and scoring rules. Where a target is inaccessible or changes over time, the limits of reproduction should be stated.
The current database stores useful experimental records, but it is not a complete execution capsule. Reports also consult current protocol and theory registries rather than reconstructing every historical definition from an immutable release bundle.
Security affects this boundary. Environment-based authorization headers reduce the need to place tokens in configuration, but arbitrary configurations, target responses, and error text are not comprehensively scrubbed. Researchers must assess what they retain and disclose. A local-first workflow does not guarantee that all target communication is local.
14. Current V1 Implementation and Validation
The verified baseline provides subject and experiment management, protocol selection, seeded stimulus generation, manual or HTTP target interaction, observation persistence, count-based metrics for six startup protocols, evidence claims, run reports, and audit-chain consistency checks.
It also provides optional telemetry persistence when suitable metadata is supplied, an optional controllable-adapter interface, and two experimental numerical protocol implementations with the availability limitations described above.
Stage 1 establishes two important reporting properties: confidence labels no longer determine support or contradiction, and supplied evidence payloads are preserved through the relevant transport path. Stage 1.5 establishes independent registration setup for the protocol tests and fresh-process regression coverage.
The verified suite contained 151 passing tests under Python 3.12.3 in WSL. That result is evidence about the tested software baseline. It does not validate consciousness-related constructs, certify the adequacy of interventions, or establish external replication.
A test-isolation defect illustrates the distinction. The full suite initially appeared green while tests/test_protocols.py failed independently because collection-time imports in other tests populated registry state. The isolated failure exposed an assumption hidden by the broader execution environment. The defect was reproduced, its dependency identified, and a fresh-process regression added.
The methodological lesson is general: a successful aggregate result can coexist with invalid assumptions about independence. Test context, fixture construction, and assertion scope are part of the evidence.
That lesson also applies to current telemetry tests. A test named as though telemetry reaches metrics checks stored samples, not numerical use of those samples. Its successful result supports persistence, not the missing integration path.
15. Known Limitations and Threats to Validity
The most immediate limitation is construct validity. The six ordinary protocols collect behavior but do not provide validated measurements of integration, calibration, continuity, or phenomenal-report consistency. Familiar factual tasks and repeated probe wording leave substantial alternative explanations.
Intervention validity is separate. Metadata and markers can name manipulations that do not occur. Even controllable-adapter execution lacks general independent verification. A null behavioral effect can therefore reflect an ineffective manipulation.
Measurement validity is limited by missing scoring procedures and unvalidated telemetry. An adapter may return a numeric value without establishing its units, accuracy, independence, or relation to the intended property. Source-level numerical protocols contain missing-data and interpretation issues that require explicit qualification.
Internal validity can be compromised by task order, state carryover, prompt differences, hidden session behavior, stochastic decoding, and information leakage. V1 does not automatically randomize or balance these factors.
External validity is restricted by target and task selection. A result on one model, configuration, or memory system does not establish a general property of artificial cognition. The same protocol name can encompass materially different experimental implementations.
Reporting validity is also incomplete. The intended claim vocabulary is not enforced, and unrestricted text can overstate evidence even when its label is permitted. Some baseline descriptions remain stronger than the corresponding implementation.
Finally, software validation and scientific validation are distinct. Tests can verify that a count is computed correctly without showing that the count is useful for the proposed theory. A reproducible software defect can also generate highly consistent but scientifically misleading measurements.
No empirical study reported here establishes the proposed system-boundary hypothesis. The paper specifies research questions and apparatus boundaries; it does not present a positive consciousness result or a validated benchmark.
16. Falsification Criteria
Falsification should operate at several levels.
At the apparatus level, a claim that evidence is preserved fails if a producer-supplied value changes unexpectedly along the supported path. A claim of independent test execution fails when success depends on unrelated collection order. A claim of telemetry integration fails when samples are stored but metric computation receives no corresponding values.
At the measurement level, an operationalization is challenged when it cannot distinguish conditions it purports to measure. A proposed retention score that rewards correct answers equally when the relevant information was never supplied is vulnerable to prior-knowledge confounding. A continuity score that rewards repetition despite contradictory evidence may measure inflexibility instead of appropriate persistence.
At the functional-hypothesis level, verified ablations, reconstruction comparisons, and held-out predictive tests can challenge claims about necessary state variables. Failure criteria must be specified sufficiently narrowly to prevent every outcome from being reinterpreted as support.
At the theory-linkage level, a negative finding challenges the combination of theory, operationalization, manipulation, and auxiliary assumptions actually tested. It does not automatically refute an entire theory of consciousness. Conversely, a positive result does not validate the theory if competing accounts predict the same outcome.
A rigorous report should distinguish rejection from failure to resolve. Poor precision, unverified manipulation, and missing measurements can make a test inconclusive rather than negative. Equivalence requires an explicit practical margin and sufficiently precise evidence, not merely absence of a conventional significance result.
The apparatus should also permit findings that undermine its motivating metaphor. If matched present information explains the relevant behavior as well as original continuation, the research should report that result without redefining “thread” to preserve an unfalsifiable privilege.
17. Research Program and Future Work
The research program concerns better discriminating experiments, not a predetermined sequence of software changes.
One direction is comparison among system-boundary models. This includes asking when context, persistent memory, retrieval organization, and transient state provide distinct predictive value. Experiments should separate information availability from process continuity and distinguish reconstruction fidelity from provenance labels.
A second direction is measurement validation. Candidate metrics should be challenged with synthetic counterexamples, known failure cases, and targets whose relevant mechanisms are inspectable. A useful measure should respond appropriately when its intended property changes and remain appropriately stable when irrelevant features change.
A third direction concerns intervention evidence. Research would benefit from targets exposing independently inspectable memory operations, state snapshots, or controlled access changes. The challenge is not merely to issue an intervention command, but to determine what changed and what remained constant.
A fourth direction is competing operationalizations. Different accounts of integration, availability, self-modeling, and recurrence may motivate different observables. A common collection framework can make those differences explicit without requiring a single composite consciousness score.
Longitudinal and branching experiments are also relevant. Forking a history, replacing model weights while preserving memory, or merging records can test particular forms of functional continuity. Such experiments must not assume that preserving information preserves a phenomenal subject.
These directions remain proposals. This paper does not assign them implementation priority, claim their completion, or alter the separately specified publication-honesty repair. Future work should be judged by whether it increases the ability to distinguish explanations, including explanations unfavorable to the project’s initial motivation.
18. Open Science and Contribution Model
ɸTest is intended as falsification-oriented open research infrastructure. Its value should depend on the quality of experiments and criticism it enables, not on agreement with a preferred theory of consciousness.
Useful contributions include independent replications, adversarial tests, alternative metrics, corrected protocol descriptions, competing operationalizations, negative results, and examples that expose misleading assumptions. A contribution that weakens an unsupported claim can improve the instrument as directly as a new feature.
Protocols should specify their target boundary, stimuli, manipulations, observables, limitations, and expected failure conditions. Metrics should define inputs, units, arithmetic, missing-data behavior, interpretation, and what they do not establish. Behavioral changes should receive focused tests that exercise the claimed behavior.
Evidence typing should remain explicit. Contributors should distinguish target self-report from independently measured properties and theory-dependent interpretation. A claim’s permitted label does not exempt it from justification.
Acceptance of a protocol or metric means that it is sufficiently specified and reviewable for the project’s experimental purposes. It does not endorse the motivating theory, imply construct validation, or establish agreement by the authors of cited theories.
Replication reports should identify the exact software revision, target configuration, experimental materials, and differences from the original procedure. Negative and unresolved outcomes should be retained with the same care as favorable ones, including failures of the apparatus itself.
The project is currently maintained as a single-maintainer effort. Public review can broaden criticism, but openness alone does not create reliability. Reliability depends on reproducible checks, explicit assumptions, careful interpretation, and willingness to revise claims when they fail.
19. Conclusion
ɸTest begins from a methodological commitment: an observation, a measurement, a prediction, and an interpretation should remain distinguishable.
The verified V1 implementation provides useful collection and reporting scaffolding while leaving significant scientific and engineering work incomplete. Its protocol names do not certify construct measurement. Its intervention markers do not certify manipulation. Its audit status does not certify evidence completeness or authenticity. Its passing tests do not certify a theory of consciousness.
The motivating research question remains substantive. For specified functions, temporally extended state and memory may offer a better predictive description than weights and immediate inputs alone. Controlled ablation, reconstruction, and provenance comparisons can make that proposition more precise and expose it to failure.
A positive result would concern the functional organization of the tested system under specified conditions. It would not establish phenomenal identity or subject persistence. A negative result could constrain the proposed boundary model. An unresolved result could identify a limitation of the experiment.
The framework’s purpose is to make these distinctions experimentally productive—and to make its own claims answerable to the same evidence standards it asks researchers to apply.
References
1. McCarthy, A. (2026). ɸTest source repository. Implementation baseline: commit 3f50fca6d34a8d3112c2ef29982b448436be589e. Version-specific source tree.
2. McCarthy, A. (2026). The Thread and the Species. Author-supplied draft. Conceptual framing; not evidence of implemented capabilities or empirical findings.
3. Chalmers, D. J. (1995). Facing up to the problem of consciousness. Journal of Consciousness Studies, 2(3), 200–219. Author-hosted text.
4. Clark, A., and Chalmers, D. J. (1998). The extended mind. Analysis, 58(1), 7–19. Author-hosted text.
5. Albantakis, L., et al. (2023). Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. PLOS Computational Biology, 19(10), e1011465. Published article.
6. Dehaene, S., and Changeux, J.-P. (2011). Experimental and theoretical approaches to conscious processing. Neuron, 70(2), 200–227. Article record.
7. Fleming, S. M., and Lau, H. C. (2014). How to measure metacognition. Frontiers in Human Neuroscience, 8, 443. Published article.
8. Lau, H., and Rosenthal, D. (2011). Empirical support for higher-order theories of conscious awareness. Trends in Cognitive Sciences, 15(8), 365–373. Author-hosted article.
9. Metzinger, T. (2003). Being No One: The Self-Model Theory of Subjectivity. MIT Press. Publisher record.
10. Lamme, V. A. F., and Roelfsema, P. R. (2000). The distinct modes of vision offered by feedforward and recurrent processing. Trends in Neurosciences, 23(11), 571–579. Article record.
11. Butlin, P., et al. (2023). Consciousness in Artificial Intelligence: Insights from the Science of Consciousness. arXiv:2308.08708. Research report.