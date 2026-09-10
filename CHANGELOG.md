# Changelog

All notable changes to ɸTest will be documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [Unreleased]

### Added

- Six experimental protocols registered at startup: `partition_sensitivity`, `global_availability`, `metacognitive_calibration`, `self_model_continuity`, `phenomenal_report_consistency`, `perturbation_response`. Two additional experimental protocols (`resource_progress_resistance`, `global_stability_bound`) exist at source level but are not registered at startup.
- Four theory families: integration, global_availability, metacognition, self_model
- SQLite persistence with append-only immutability triggers and foreign key enforcement
- SHA-256 audit chain covering payload metadata per event (not full observation/metric content)
- `ManualTarget` and `HTTPJsonTarget` adapters
- FastAPI application with HTML dashboard, experiment management, run execution, and report views
- Report generation with enforced epistemic boundary statement
- Six intended evidence claim types by convention: `observation`, `operational_metric`, `theory_prediction`, `inference`, `self_report`, `unresolved` — enforced by built-in protocol code and contributor requirements, not by a SQL vocabulary CHECK constraint
- Environment-based configuration (`PHITEST_DB_PATH`, `PHITEST_TARGET_TOKEN`, `PHITEST_MAX_OBSERVATION_LENGTH`)
- pytest test suite (see current suite for count)
- Apache-2.0 license
- Public repository surface: README, CONTRIBUTING, SECURITY, SUPPORT, GOVERNANCE
