# Technical Design

## 1. Problem Definition

This project predicts the Remaining Useful Life (RUL) of turbofan
engines using NASA C-MAPSS FD001.

The prediction task is supervised regression.

The inference system receives the complete observed history of an
engine through its current operating cycle and returns an estimate
of the remaining cycles until failure.

The central causal constraint is:

> At cycle t, pretend the universe ends at t.

Information that becomes available after the prediction cycle
must not contribute to the predictors used at that cycle.

---

## 2. Dataset and Observation Structure

FD001 contains simulated turbofan-engine degradation trajectories.

The training population contains complete run-to-failure engine
histories, while official test trajectories are truncated before
failure.

Multiple rows belong to each engine. These rows represent
sequential operating cycles rather than independent observations.

Engine identity therefore serves as grouping metadata during
model evaluation.

The distinction between raw information and prediction observations
is important:

- Raw historical rows provide the information needed to construct
  temporal features.
- A production prediction event represents one RUL prediction at
  the latest available cycle.

The monitoring population is constructed around prediction events
rather than treating every supporting historical row as an
independent production prediction.

---

## 3. Target Construction

For a complete run-to-failure trajectory, the retrospective RUL
target at a given cycle is derived from the difference between
the failure cycle and the current cycle.

For example:

- Final failure cycle: 101
- Prediction cycle: 57
- True remaining useful life: 44 cycles

The eventual failure cycle is legitimate information for
constructing retrospective training labels.

However, it must not be supplied to the prediction system
as an input feature.

This separates future information used to construct the supervised
target from information available to the model at prediction time.

---

## 4. Leakage-Aware Evaluation

Random row splitting is inappropriate for this dataset because
observations from the same engine are correlated.

Placing rows from the same engine in both training and validation
could allow the model to benefit from information associated with
an engine trajectory it has already encountered.

Evaluation therefore preserves engine-level group boundaries.

The project follows the principle:

> Training learns, validation develops, grouped evaluation selects,
> and the test set judges.

Any preprocessing or transformation that learns parameters from
data must remain inside the applicable training boundary.

The official FD001 test set was historically revealed during
initial model development. Later experimentation does not treat
it as a fresh, repeatedly reusable candidate-selection mechanism.

---

## 5. Temporal Feature Engineering

A single sensor snapshot may not contain enough information to
characterize an engine's degradation trajectory.

Temporal feature engineering allows the model to incorporate
historical behavior available through the current cycle.

The implementation preserves temporal causality by constructing
features from the available history of each engine independently.

The project follows two important rules:

1. Engineer history first, then filter eligible prediction rows.
2. Match evaluation observations across feature representations.

Filtering historical rows too early could remove information
needed to construct valid temporal features.

Comparing different feature sets on different eligible populations
could also confound feature quality with differences in the
difficulty of the evaluated observations.

The frozen inference model consumes an exact ordered contract
of 36 model-ready features and requires a minimum engine history
of 10 cycles.

The feature-generation implementation is reused during inference
rather than recreated independently inside the API.

---

## 6. Controlled Model Experimentation

Initial model development established a frozen Random Forest
benchmark.

Subsequent experimentation investigated alternative estimators,
hyperparameter tuning, and sample-weighting strategies.

Grouped cross-validation was used to preserve engine boundaries.

Nested grouped cross-validation separated hyperparameter selection
from outer-fold evaluation.

An important distinction is made between:

- Evaluation of a hyperparameter-selection procedure.
- Evaluation of a particular fixed estimator recipe.

The final Extra Trees challenger comparison uses the retained
fixed-recipe evaluation rather than selecting the lowest metric
observed across unrelated experiments.

Because the fixed recipe was selected using development data,
its evaluation on that population is not treated as a completely
independent estimate of generalization.

Pooled out-of-fold RMSE is the primary comparison metric,
with pooled MAE as a supporting metric.

See [Model Results and Documentation Evidence](model_results_evidence.md)
for verified metrics, estimator configuration, and evidence sources.

---

## 7. Inference Architecture

The inference pipeline separates raw engine-history validation,
feature generation, model-input construction, and prediction.

The serving path is conceptually:

```text
Raw engine history
        |
        v
Inference contract validation
        |
        v
Causal temporal feature engineering
        |
        v
Exact locked model-input contract
        |
        v
Verified fitted artifact
        |
        v
Latest-cycle RUL prediction
```

The model artifact and locked specification have distinct roles:

- The specification describes the expected model configuration
  and feature contract.
- The fitted artifact contains the learned estimator state.
- The fit record provides retained training and artifact provenance.

Artifact hashes provide identity and integrity checks.

They do not independently establish predictive quality or
scientific correctness.

Invalid artifacts and invalid model inputs are rejected rather
than allowing uncertain predictions to continue.

---

## 8. API and Application Boundaries

FastAPI exposes the inference pipeline through REST endpoints.

| Endpoint | Purpose |
|---|---|
| GET /health | Service health |
| GET /metadata | Model and inference-contract metadata |
| POST /predict | Latest-cycle RUL prediction |

The fitted model is loaded during application startup rather
than reloaded for every prediction request.

The API acts as an adapter between HTTP requests and the domain
inference pipeline.

The inference pipeline remains authoritative for model-input
construction and domain-level validation.

The Streamlit application communicates with the FastAPI service
rather than independently reconstructing the model's feature
engineering or prediction logic.

This preserves a single authoritative inference implementation.

---

## 9. Software Quality and Runtime Packaging

The project includes automated tests covering inference behavior,
artifact loading, feature construction, validation, API responses,
monitoring logic, and retraining decision logic.

The testing strategy includes conventional unit and integration
tests, failure injection, and behavioral invariants.

Prefix invariance is particularly relevant:

A prediction constructed from history through cycle t should not
change merely because future observations exist elsewhere.

Docker provides a reproducible application packaging mechanism.

Continuous integration provides automated software verification.

Test coverage helps identify code paths that have not been
exercised, but coverage alone does not establish test quality
or predictive correctness.

---

## 10. Model Lifecycle Governance

MLflow supports experiment tracking, model lineage, registered
model versions, and model lifecycle metadata.

The project distinguishes:

- Experimental candidate selection.
- Model registration.
- Candidate validation.
- Registry promotion.
- Deployment cutover.
- Actual runtime serving identity.

A candidate with stronger experimental performance must still
satisfy compatibility, software quality, and provenance
requirements before promotion.

Changing the registry champion does not necessarily change the
artifact loaded by the serving application.

The actual runtime serving identity must be established at the
serving boundary.

See [Model Results and Documentation Evidence](model_results_evidence.md)
for the verified model lifecycle state.

---

## 11. Observability and Drift Monitoring

The application emits structured service and prediction telemetry.

Service telemetry supports operational health analysis.

Prediction telemetry records the identity of the actual serving
artifact, model-ready feature values, prediction context, and
predicted RUL.

The monitoring implementation compares current prediction-event
distributions against a frozen historical reference using
Population Stability Index (PSI).

The monitored distributions include:

- 36 model-input feature distributions.
- One predicted-RUL distribution.

Reference bins are constructed from the reference population
and remain frozen during current-window evaluation.

The runtime monitoring policy uses the latest 30 prediction
events and verifies their compatibility with the reference
artifact and feature specification.

Individual PSI classifications are:

| PSI | Classification |
|---|---|
| Below 0.10 | Stable |
| At least 0.10 but below 0.25 | Warning |
| At least 0.25 | Alert |

These thresholds are operational heuristics, not universal
statistical significance thresholds.

The runtime monitor additionally distinguishes insufficient data
from reference incompatibility.

A drift alert establishes a distribution change under the
monitoring policy. It does not independently establish
predictive-performance degradation.

---

## 12. Delayed Labels and Direct Performance Monitoring

Production ground truth may become available only after the
prediction was made.

Once the eventual engine outcome is known, the true RUL at the
historical prediction cycle can be reconstructed and paired
with the corresponding prediction.

This allows direct performance metrics such as RMSE and MAE
to be calculated.

The project distinguishes:

- Input distribution drift: P(X).
- Prediction distribution drift: P(y_pred).
- Changes in the relationship between inputs and outcomes.
- Directly observed prediction-error degradation.

Input and prediction drift monitoring do not require labels.
Direct performance evaluation does.

Trustworthy target semantics, representative observation
sampling, and correct prediction-to-outcome alignment are
required for meaningful performance comparisons.

The delayed-label decision workflow is validated using controlled
scenarios. It does not claim measured live industrial performance.

---

## 13. Retraining and Failure Response

Retraining is not the default response to a production anomaly.

The appropriate response depends on which system layer failed.

The project distinguishes service, input, data-source, artifact,
observability, outcome-label, model-performance, and governance
failures.

Examples:

- Invalid input should be rejected and corrected upstream.
- Corrupted artifacts should be restored from verified artifacts.
- Telemetry failures should be repaired without unnecessarily
  interrupting otherwise valid inference.
- Reference incompatibility requires monitoring-reference
  reconciliation.
- Validated model-performance degradation may justify retraining
  after investigation.

The delayed-label performance policy uses a minimum of 30 labeled
prediction events and a relative RMSE degradation threshold of 10%.

These are precommitted portfolio policy choices rather than
universally established industrial thresholds.

Retraining eligibility authorizes fitting a separate challenger.

It does not authorize promotion or deployment.

The incumbent remains immutable during challenger development,
preserving comparison, provenance, and rollback capabilities.

Because genuine newly labeled production data is unavailable,
the project validates the retraining decision and handoff
workflow without claiming a real production retraining event.

---

## 14. Deployment and Rollback

An approved challenger still requires an explicit deployment
decision before replacing the running model.

A safe deployment process preserves the previous known-good
artifact, feature specification, identity, and deployment
configuration.

If a new deployment fails, rollback should restore the
known-good serving state rather than require emergency retraining.

Monitoring references must also be reconsidered after deployment.

An estimator change can invalidate the prediction-distribution
reference. A feature-pipeline change can invalidate both input
and prediction references.

---

## 15. Limitations

This is a production-oriented ML engineering portfolio project
rather than an operational industrial predictive-maintenance
deployment.

Important limitations include:

- The engine degradation histories originate from a simulated
  benchmark dataset.
- The system has not been operated against a live industrial fleet.
- Drift-detector behavior was validated using controlled scenarios.
- Delayed-label performance decisions were validated using
  synthetic examples.
- No genuine production retraining event was performed.
- Model-improvement results do not establish statistical or
  operational significance without additional analysis.
- The monitoring implementation uses local runtime telemetry
  rather than distributed production observability infrastructure.

The project deliberately separates implemented capabilities,
experimental evidence, controlled simulations, and real-world
operational claims.