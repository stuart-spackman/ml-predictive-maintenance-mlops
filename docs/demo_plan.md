# Demo and Visual Presentation Plan

## Objective

Present the predictive-maintenance MLOps application as
an executable, production-oriented ML engineering system.

The demonstration should communicate both application
functionality and supporting engineering capabilities
without requiring extensive source-code inspection.

## Target Audiences

- Recruiter: understand the project within 30 seconds.
- Hiring manager: understand the architecture and major
  engineering capabilities within two minutes.
- Technical interviewer: inspect execution, evidence,
  engineering decisions, and failure behavior.

## Primary Demonstration

Demonstrate end-to-end RUL inference using the Streamlit
client, FastAPI service, reusable inference pipeline,
and frozen fitted model.

The demonstration should include:

1. A valid engine history.
2. A successful prediction request.
3. A displayed latest-cycle RUL estimate.
4. An invalid-input scenario.
5. Appropriate rejection or failure handling.

## Secondary Demonstration

Communicate the supporting ML engineering capabilities:

- Leakage-aware model experimentation.
- Controlled Random Forest and Extra Trees comparison.
- MLflow model lifecycle governance.
- Artifact identity and integrity verification.
- Structured service and prediction telemetry.
- PSI-based drift monitoring.
- Delayed-label performance decision logic.
- Evidence-driven retraining strategy.

## Visual Deliverables

| Deliverable | Task Group |
|---|---|
| System architecture diagram | TG1 |
| Model-performance comparison chart | TG1 |
| Streamlit application screenshot | TG2 |
| Successful prediction screenshot | TG2 |
| Invalid-input demonstration | TG2 |
| MLOps demonstration guide | TG3 |

## Architecture Presentation

Distinguish three architectural planes:

1. Model development and governance.
2. Inference and serving.
3. Operational monitoring and feedback.

Registry promotion must not be represented as automatic
deployment.

Retraining and deployment decisions must be distinguished
from synchronous prediction execution.

## Model-Performance Presentation

Use the verified fixed-recipe comparison documented in
model_results_evidence.md.

Label the metric as grouped-CV pooled OOF RMSE.

Communicate the modest magnitude of the observed
improvement without misleading chart scaling.

Do not claim statistical significance or production
performance improvement without additional evidence.

## Evidence and Demonstration Boundaries

- Distinguish experimental results from runtime behavior.
- Distinguish registry promotion from deployment.
- Identify controlled monitoring and retraining simulations.
- Do not represent simulated events as real production events.
- Capture application screenshots from actual execution.
- Do not treat screenshots as substitutes for software tests.

## Acceptance Criteria

Phase 4.2 is complete when:

- The system architecture is accurately visualized.
- The model-performance comparison is accurately visualized.
- Successful inference is demonstrated.
- Invalid-input behavior is demonstrated.
- Supporting MLOps evidence is accessible.
- Visual deliverables are linked from the README.
- Demonstration instructions are validated locally.
- Presentation claims remain consistent with retained evidence.

## Scope Exclusions

- New model experimentation.
- Additional estimator development.
- Cloud deployment.
- New monitoring dashboards.
- Automated retraining infrastructure.
- Major Streamlit redesign.
- Additional production features unrelated to demonstration.