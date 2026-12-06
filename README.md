# Predictive Maintenance MLOps

An end-to-end, production-oriented machine learning project for predicting turbofan-engine Remaining Useful Life (RUL) using NASA C-MAPSS FD001. The project extends leakage-aware model development into reusable inference, API serving, containerization, automated testing, model lifecycle governance, drift monitoring, and evidence-driven retraining decisions.

## Project at a Glance

| Area | Implementation |
|---|---|
| Problem | Estimate remaining engine operating cycles before failure |
| Dataset | NASA C-MAPSS FD001 simulated degradation trajectories |
| ML task | Supervised regression |
| Evaluation | Engine-grouped cross-validation and causal temporal feature engineering |
| Model development | Random Forest benchmark and Extra Trees challenger experimentation |
| Inference | Validated engine history, locked feature contract, and verified fitted artifacts |
| Serving | FastAPI REST API and Streamlit client |
| Software quality | pytest, branch coverage, Docker, and continuous integration |
| Model lifecycle | MLflow experiment tracking, model versioning, and governed promotion |
| Monitoring | Structured telemetry and Population Stability Index (PSI) drift detection |
| Retraining | Delayed-label performance assessment and evidence-driven challenger authorization |

This is a local portfolio implementation of production-oriented ML engineering patterns, not a live industrial fleet deployment.

## System Architecture

### Online inference

```text
Streamlit client / HTTP client
             |
             v
          FastAPI
             |
             v
      Inference pipeline
             |
             +-- Validate raw engine history
             +-- Construct causal temporal features
             +-- Enforce ordered model-input contract
             +-- Predict using verified fitted artifact
             |
             v
      Latest-cycle RUL estimate
             |
             v
        HTTP response

FastAPI / inference execution
             |
             +-- Service-request telemetry (including failures)
             +-- Prediction telemetry (successful predictions)
                         |
                         v
                  Local JSONL log
                         |
                         v
                Runtime drift monitor
```

### Model lifecycle and feedback

```text
Historical data -> Grouped evaluation -> Candidate selection
                                              |
                                              v
                                   MLflow model governance
                                              |
                                     Explicit deployment decision
                                              |
                                              v
                                       Serving artifact

Prediction events -> PSI drift evidence -----------+
                                                   |
Prediction events + trustworthy delayed outcomes   |
                  -> RMSE / MAE evidence ----------+
                                                   v
                                            Investigation
                                                   |
                                                   v
                                          Retraining eligibility
                                                   |
                                       If authorized and data available
                                                   v
                                      Fit a separate challenger
                                                   |
                                                   v
                                      Evaluation and validation
```

The feedback diagram describes the governed lifecycle, including prospective steps. The project demonstrates decision and handoff logic; it does not automatically retrain or deploy a challenger. Delayed-label performance logic is exercised using controlled examples, not an operational label-ingestion pipeline.

## Why This Project

Predictive maintenance requires more than fitting a model with a favorable error metric. A useful ML system must also construct valid predictions from information available at inference time, preserve the identity of the served model, expose a reliable application interface, and respond appropriately to changes in data or performance.

The project emphasizes the following engineering principles:

- Preserve engine-level evaluation boundaries and temporal causality.
- Compare models on compatible evaluation observations and metrics.
- Reuse feature construction across development and inference.
- Reject invalid inputs and artifacts rather than produce untrustworthy predictions.
- Distinguish experimental performance, registry promotion, deployment configuration, and runtime identity.
- Treat drift as a diagnostic signal, not automatic evidence of performance degradation.
- Preserve the incumbent while evaluating potential replacements.

## Modeling Methodology

### Dataset and target definition

NASA C-MAPSS FD001 contains simulated turbofan-engine degradation histories. Training trajectories run to failure; official test trajectories are truncated before failure. Each row represents an engine operating cycle, with multiple correlated observations per engine.

For a complete training trajectory, the retrospective target is:

```text
RUL at cycle t = final failure cycle - t
```

The eventual failure cycle is used to construct the supervised target, not as a prediction-time input.

### Leakage-aware evaluation

Random row splitting can place correlated observations from the same engine in training and validation. The project instead uses engine identity as grouping metadata so that held-out engine trajectories are not used to train the model evaluating them.

Temporal predictors use information available through the prediction cycle. Learned preprocessing must remain within the relevant training boundary. The guiding rule is: **At cycle t, pretend the universe ends at t.**

The official FD001 test set was historically revealed during initial development and is not treated as a fresh independent holdout for repeated challenger selection.

### Temporal feature engineering

The model incorporates historical sensor behavior rather than relying only on individual sensor snapshots. Historical features are constructed before filtering eligible prediction rows, and feature representations are compared over matched evaluation observations.

The frozen inference contract requires a complete observed engine history with at least 10 cycles and an exact ordered set of 36 model-ready features. Inference returns one prediction for the latest eligible cycle.

## Model Development and Results

Model development established a frozen Random Forest benchmark, screened alternative estimators including Extra Trees and Histogram Gradient Boosting, investigated nested hyperparameter tuning, and evaluated weighted versus unweighted training.

The final experimental comparison is designed to compare the fixed, unweighted Extra Trees challenger with the frozen Random Forest benchmark using compatible engine-grouped evaluation conditions.

The primary metric is pooled out-of-fold RMSE, with pooled out-of-fold MAE as a supporting metric. Both are measured in operating cycles; lower values indicate lower prediction error.

| Evidence | Retained report |
|---|---|
| Experiment methodology | [Experiment contract](reports/phase_31_experiment_contract.json) |
| Final benchmark and challenger comparison | [Model comparison](reports/phase_31_handoff_model_comparison.csv) |
| Fixed challenger configuration | [Challenger recipe](reports/phase_31_tg3_fixed_challenger_recipe.json) |
| Experimental handoff | [Phase 3.1 handoff](reports/phase_31_handoff.json) |
| Recorded promotion decision | [Phase 3.2 promotion decision](reports/phase_32_promotion_decision.json) |

Exact headline metrics are not reproduced here until reconciled with the retained evaluation reports. The fixed-recipe evaluation is distinct from nested evaluation of the hyperparameter-selection procedure; a recipe selected using development data is not independently evaluated merely by repeating cross-validation on that same population.

Experimental improvements do not independently establish statistical significance, industrial value, registry approval, or deployment.

## Production-Oriented ML Engineering

### Reusable inference and API serving

The inference pipeline validates the observed engine history, constructs causal temporal features, enforces the ordered feature contract, and uses a verified fitted model to estimate latest-cycle RUL. The application loads the fitted artifact during startup rather than fitting or loading a model for every request.

FastAPI provides the HTTP interface while the inference pipeline remains authoritative for domain validation and model-input construction.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/metadata` | Inference and model metadata |
| POST | `/predict` | Latest-cycle RUL prediction |

The Streamlit client communicates with the API rather than recreating the inference pipeline.

### Testing and runtime packaging

Automated tests cover inference, input validation, artifact handling, API behavior, and monitoring and retraining logic. The testing approach includes behavioral invariants and failure cases, not just successful execution.

Docker packages the API and its frozen inference artifacts. Continuous integration supports automated software verification. The coverage configuration measures branches and statements and sets a minimum coverage threshold of 60%.

### Model lifecycle governance

MLflow provides experiment lineage, registered model versions, aliases, and lifecycle metadata. The project separates experimental candidate selection, registration, validation, promotion, deployment, and actual serving identity.

The checked-in Dockerfile packages the Phase 1.6 frozen inference artifacts. A registry alias change does not itself replace those files or establish a runtime deployment. Consult the retained promotion record and inspect the running application to determine the corresponding lifecycle states.

### Monitoring and observability

Structured service and prediction telemetry support separate operational and predictive monitoring concerns. Successful prediction events record model identity, prediction context, model-ready feature values, and predicted RUL.

PSI-based drift monitoring compares current prediction-event distributions against a frozen historical reference. The reference includes the 36 model-input features and predicted RUL. The local monitoring policy uses the latest 30 prediction events and checks compatibility with the reference identity before calculating drift.

The policy distinguishes stable, warning, alert, insufficient-data, and reference-incompatible states. Its PSI thresholds are operational heuristics, not statistical significance tests. Distribution drift does not independently prove a change in predictive performance.

### Delayed-label performance and retraining

Direct performance assessment requires trustworthy outcomes aligned to the original predictions. The delayed-label decision logic evaluates RMSE and MAE from paired predictions and outcomes.

Retraining is considered only after investigation and evidence checks, rather than automatically following an alert. An eligible retraining decision permits fitting a separate challenger, which would still require evaluation, validation, promotion, and an explicit deployment decision.

Controlled scenarios exercise this decision workflow without claiming genuine production degradation, new industrial labels, or a real retraining event. The incumbent is preserved to support comparison and potential rollback.

## Running the Project

### Prerequisites

- Git
- Python 3.13 (`>=3.13,<3.14`; developed using Python 3.13.1)
- Docker, for containerized API execution

The commands below assume a macOS or Linux shell and execution from the repository root. Windows users should adapt shell and virtual-environment activation commands accordingly.

### Local installation

Clone this repository using its GitHub clone URL and change into the cloned repository directory.

Create and activate a virtual environment using Python 3.13:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python --version
```

Install the project in editable mode with its development, demo, and MLOps dependencies, using the retained dependency constraints:

```bash
python -m pip install -c requirements/constraints.txt -e ".[dev,demo,mlops]"
python -m pip check
```

For notebook-based model development and visualization, additionally install the notebook dependencies:

```bash
python -m pip install -c requirements/constraints.txt -e ".[notebook]"
```

### Data and model artifacts

The following files are tracked in the repository:

**FD001 dataset**

```text
data/raw/CMAPSSData/
├── train_FD001.txt
├── test_FD001.txt
└── RUL_FD001.txt
```

**Frozen inference artifacts**

```text
reports/
├── phase_16_final_fitted_model.joblib
├── phase_16_locked_model_spec.json
└── phase_16_final_fit_record.json
```

**Monitoring reference artifacts**

```text
reports/
├── phase_33_drift_policy.json
├── phase_33_reference_baseline_summary.json
├── phase_33_reference_bins.json
└── phase_33_reference_prediction_events.csv
```

The retained model artifact makes it possible to run inference without repeating model training. The retained reference artifacts support drift evaluation without reconstructing the historical reference population. The Dockerfile packages the inference artifacts without copying the raw training data.

Only load serialized model artifacts from trusted sources. Artifact integrity checks do not make untrusted serialized objects safe.

### Start the API locally

In terminal 1, from the repository root with the virtual environment active:

```bash
python -m uvicorn predictive_maintenance.api.main:app --host 127.0.0.1 --port 8000
```

Leave this process running. Interactive API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) when the default FastAPI documentation is enabled.

In terminal 2, verify the API is responding:

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/metadata
```

These checks establish health and metadata availability; they are not a substitute for a successful prediction request.

### Run the Streamlit client

With the API running, open a separate terminal at the repository root:

```bash
source .venv/bin/activate
python -m streamlit run src/predictive_maintenance/demo/app.py
```

The client defaults to `http://127.0.0.1:8000`. Open the local Streamlit URL printed in the terminal to use the application.

### Run the API with Docker

Docker is an alternative to running Uvicorn directly on the host. Stop any existing service occupying host port 8000 before starting the container. Ensure the Docker daemon is running (for example, Docker Desktop on macOS).

From the repository root:

```bash
docker build -t pm-api .
docker run --rm -p 127.0.0.1:8000:8000 pm-api
```

Leave the container running and execute the same health and metadata checks from another terminal:

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/metadata
```

The Streamlit client can run locally using the same default API URL. Stop the foreground container with `Ctrl+C` when finished.

The Docker quickstart packages the API, not a complete MLflow or monitoring infrastructure. Its local telemetry is not preserved after container removal unless appropriate persistent storage is configured.

### Run automated tests

With the local virtual environment active and development dependencies installed:

```bash
python -m pytest -q
```

Run the coverage quality gate:

```bash
python -m pytest --cov=predictive_maintenance --cov-report=term-missing -q
python -m pip check
```

### Evaluate runtime drift monitoring

After collecting successful prediction events through the local API, run the local monitoring utility from the repository root:

```bash
python scripts/phase33_monitor_runtime.py
```

This is an on-demand monitoring operation, not a continuously scheduled production monitor. A window with fewer than 30 compatible prediction events cannot establish a stable distribution; a reference-incompatible window must be reconciled before evaluation. The presence of reference files alone does not imply current telemetry exists.

### Reproducing experiments

Running the existing application and reproducing the model-development experiments are separate objectives. The application uses retained fitted artifacts. Experimental reproduction additionally requires the raw dataset, applicable dependencies, evaluation scripts, feature configurations, grouped splits, and experiment policies.

Start with the [experiment contract](reports/phase_31_experiment_contract.json), the [fixed challenger recipe](reports/phase_31_tg3_fixed_challenger_recipe.json), and the [experiment ledger](reports/phase_31_experiment_ledger.csv). Fresh-clone execution and full experimental reproduction should be verified separately; the instructions above do not claim that an independent reproduction has already been performed.

## Repository Organization

| Location | Responsibility |
|---|---|
| `src/predictive_maintenance/data/` | Data loading, target construction, and evaluation preparation |
| `src/predictive_maintenance/features/` | Feature definitions and temporal feature engineering |
| `src/predictive_maintenance/inference/` | Artifact loading, domain validation, and prediction |
| `src/predictive_maintenance/api/` | FastAPI application |
| `src/predictive_maintenance/demo/` | Streamlit client and HTTP integration |
| `src/predictive_maintenance/monitoring/` | Telemetry and drift monitoring |
| `src/predictive_maintenance/retraining/` | Performance assessment and retraining decisions |
| `data/` | Dataset and data resources |
| `notebooks/` | Exploratory modeling and analysis |
| `tests/` | Automated software verification |
| `scripts/` | Experiments, validation, and operational utilities |
| `reports/` | Retained experimental evidence, policies, and model artifacts |
| `docs/` | Technical documentation |
| `requirements/` | Dependency constraints |
| `.github/workflows/` | Continuous integration configuration |

## Technical Documentation

- [Technical design](docs/technical_design.md): methodology, inference architecture, governance, monitoring, retraining, and limitations.
- [Experimental comparison](reports/phase_31_handoff_model_comparison.csv): retained benchmark and challenger results.
- [Promotion decision](reports/phase_32_promotion_decision.json): recorded lifecycle decision, distinct from current runtime identity.
- [Drift policy](reports/phase_33_drift_policy.json): reference and current-window monitoring rules.
- [Retraining contract](reports/phase_34_retraining_contract.json): evidence requirements and retraining boundaries.

## Limitations and Scope

- FD001 is a simulated benchmark rather than a live industrial fleet.
- Experimental results do not establish statistical significance, operational cost savings, or observed production performance.
- The official test set is not a fresh holdout for later candidate selection.
- Local telemetry and controlled drift scenarios do not constitute distributed production observability.
- Delayed-label performance decisions use controlled examples; a live outcome-label pipeline and representative production performance baseline are outside the demonstrated scope.
- No genuine production retraining event, automatic challenger deployment, or executed production rollback is claimed.
- Registry promotion, deployment configuration, and runtime serving identity must be verified separately.

The project demonstrates how disciplined modeling and production-oriented software engineering can be connected while preserving explicit evidence and lifecycle boundaries.