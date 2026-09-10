# PhiTest Architecture

## Dependency direction

```
domain/          Models, enums, errors — uses Pydantic; no I/O
  ↑
ports/           Protocol interfaces (Repository, TargetAdapter) — depends on domain
  ↑
application/     Services — depends on domain, ports, configuration, and protocol/theory registries; does not directly import concrete adapters
  ↑
adapters/        Concrete implementations — depends on domain and ports
  ↑
app.py           FastAPI routes — wires adapters into application services
```

## Domain layer (`src/phitest/domain/`)

- `models.py` — Pydantic models for all entities
- `enums.py` — Status and type enumerations
- `errors.py` — Application-specific exceptions

No I/O.

## Ports layer (`src/phitest/ports/`)

- `repository.py` — `Repository` Protocol defining all persistence operations
- `target.py` — `TargetAdapter` Protocol defining the target system interface

The application layer does not directly import the concrete SQLite or HTTP adapter implementations.

## Application layer (`src/phitest/application/`)

- `experiment_service.py` — Subject and experiment creation
- `run_service.py` — End-to-end experiment execution engine
- `report_service.py` — Report generation
- `audit_service.py` — Audit event emission and chain verification
- `metric_service.py` — IIT extension point (no fake implementation)

The application layer imports domain models, port protocols, configuration, and protocol/theory registries. It does not directly import the SQLite or HTTP adapter implementations. Domain models use Pydantic.

## Adapters layer (`src/phitest/adapters/`)

- `sqlite_repository.py` — SQLite implementation of Repository
- `manual_target.py` — Researcher-entered responses
- `http_json_target.py` — Generic HTTP JSON target (secrets via env vars only)

## Protocols (`src/phitest/protocols/`)

Each protocol declares key, version, name, description, theory relevance, required capabilities, stimulus generation, metric definitions, and limitations. Stimulus generation is deterministic given a seed.

## Theories (`src/phitest/theories/`)

Theory families map operational observations to explicit predictions. They are explicitly labeled as operational families inspired by academic theories, not authoritative implementations.

## Target adapter boundary

The experiment engine calls only `adapter.send(stimulus, context)` and receives a `TargetResponse`. It never imports vendor SDKs. Auth tokens are read from environment variables and never appear in logs, audit events, or the database. User-supplied configuration text and error strings are not comprehensively scrubbed.

`HTTPJsonTarget` accepts any http/https URL configured by the researcher. The documented server command defaults to loopback; the application does not enforce local-only deployment.

Adapters may optionally implement `ControllableTarget` (defined in `ports/target.py`) to receive and apply controlled interventions. The engine checks `isinstance(adapter, ControllableTarget)` at each `intervention_marker` stimulus. Non-controllable adapters skip the marker as before. Neither `ManualTarget` nor `HTTPJsonTarget` implements `ControllableTarget`.

## Telemetry transport

`TargetResponse.metadata` carries structured operational measurements from the adapter. Only keys present in both the experiment's `telemetry_allowlist` (in `configuration_json`) and the canonical dimension set in `src/phitest/domain/telemetry.py` are persisted as `TelemetrySample` records. Filtering is exact key intersection; unknown keys are silently dropped before any persistence call.

Telemetry collection requires a custom adapter that supplies canonical measurement dimensions. `ManualTarget` and `HTTPJsonTarget` do not supply canonical measurement dimensions; `HTTPJsonTarget` does not extract telemetry from its response JSON. The experiment `telemetry_allowlist` must also be configured.

The experimental protocols `resource_progress_resistance` and `global_stability_bound` consume `config["_telemetry_by_obs_id"]` in their metric computation. `execute_run` persists `TelemetrySample` rows but does not inject this mapping into the config passed to `compute_metrics`. These protocols are absent from normal startup registration.

Telemetry samples are append-only (enforced by database triggers) and audit-chained. See `docs/telemetry_dimensions.md` for the canonical dimension reference.

## Persistence

SQLite with explicit SQL migrations. Foreign keys enforced on every connection. Append-only tables enforced by database triggers. No ORM.

## Audit chain

SHA-256 hash chain: `hash(previous_event_hash + payload_json)` where `payload_json` is a small metadata dict per event. The chain does not bind the complete event envelope, referenced observation/stimulus content, metric values, claim evidence, or telemetry values. `verify_audit_chain()` checks internal payload-chain consistency; it does not compare stored content digests with content. Suffix removal, complete removal, or recomputation of a chain has no external anchor for detection. Envelope changes can remain undetected.

Append-only triggers protect the actual protected tables (observations, metric_results, evidence_claims, telemetry_samples, audit_events) from UPDATE/DELETE. Not all entities, stimuli, or the database file are immutable.
