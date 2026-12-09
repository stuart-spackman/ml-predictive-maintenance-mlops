# Predictive Maintenance MLOps

This is a personal machine learning engineering project focused on predicting the remaining useful life (RUL) of turbofan engines using NASA C-MAPSS FD001. My goal was to go beyond training a regression model and learn how the rest of an ML system fits together, from data preparation and evaluation to API serving, testing, model governance, monitoring, and retraining decisions.

The application runs locally and uses simulated engine data. It is not a live industrial deployment.

## Project at a Glance

| Area | Implementation |
|---|---|
| Prediction task | Estimate the number of operating cycles remaining before engine failure |
| Dataset | NASA C-MAPSS FD001 |
| Evaluation | Engine-grouped cross-validation and causal temporal feature engineering |
| Models | Random Forest benchmark and Extra Trees challenger |
| Inference | Validated engine history, 36-feature contract, and artifact verification |
| Serving | FastAPI REST API and Streamlit client |
| Software quality | pytest, branch coverage, Docker, and GitHub Actions CI |
| Model governance | MLflow experiment tracking, versioning, and promotion gates |
| Monitoring | Structured telemetry and Population Stability Index (PSI) |
| Retraining | Delayed-label performance assessment and challenger authorization |

## System Architecture

![Predictive Maintenance MLOps System Architecture](docs/assets/system_architecture.svg)

I separated model development and governance from the request-driven inference path and the operational feedback workflows. Solid arrows show implemented information flows or analysis relationships; dashed arrows show conditional relationships or evidence from controlled simulations.

The serving configuration uses the frozen Random Forest artifact. Extra Trees was promoted in the MLflow registry, but that promotion did not include a deployment cutover. Monitoring runs separately from prediction requests, and the delayed-label and retraining workflows are demonstrated with controlled examples.

## Application Demonstration

The Streamlit interface accepts engine operating history and requests an RUL prediction from the FastAPI backend. See the [demonstration guide](docs/demo_guide.md) for a walkthrough of the application and its supporting MLOps capabilities.

### Application overview

![Streamlit Application Overview](docs/assets/streamlit_overview.png)

### Successful prediction

![Successful RUL Prediction](docs/assets/successful_prediction.png)

The application processes the engine history, constructs the required temporal features, and displays the estimated RUL for the latest cycle.

### Invalid input handling

![Invalid Input Handling](docs/assets/invalid_input.png)

The application is designed to reject unsupported engine histories rather than return a prediction for input that violates the inference contract. The screenshots illustrate application behavior; predictive performance is assessed separately in the model evaluation.

## Why I Built This Project

My professional background is in semiconductor engineering and quality engineering. After completing my master's degree in computer science, I wanted a project that would let me connect that background in industrial processes and reliability with machine learning and software engineering.

Predictive maintenance was a natural fit. I was interested not only in how accurately a model could estimate an engine's remaining life, but also in how to make the surrounding application reliable, how to evaluate changes to a model, and how to respond when its inputs or performance change.

I used AI extensively to assist with code generation throughout the project. My focus was on learning the architecture and underlying methods, understanding the engineering decisions, running and validating the system, and working through implementation problems.

## Modeling Methodology

### Dataset and target definition

FD001 contains simulated turbofan-engine degradation histories. The training trajectories run to failure, while the official test trajectories end before failure. Each row represents one operating cycle, so rows from the same engine are related rather than independent observations.

For a complete run-to-failure training trajectory, the target is:

```text
RUL at cycle t = final failure cycle - t
```

The eventual failure cycle is used to construct the training label, but it is never supplied as a prediction-time feature.

### Leakage-aware evaluation

I used engine identity as the grouping variable for cross-validation. A random row split could put observations from the same engine in both training and validation, giving an overly optimistic estimate of performance on unseen engines.

Temporal features use only the history available through the prediction cycle. Any preprocessing that learns from data must be fitted within the appropriate training boundary. The rule I followed was simple: **at cycle t, pretend the universe ends at t.**

I examined the official FD001 test set during initial development and did not reuse it to select later challengers. It is therefore not a fresh independent holdout for those later experiments.

### Temporal feature engineering

Instead of using individual sensor snapshots alone, the model uses features derived from the engine's observed history. I constructed historical features before filtering eligible prediction rows and compared feature representations over matched sets of observations.

The inference contract requires a complete observed history of one engine with at least 10 cycles. The fitted model receives exactly 36 features in a specified order and returns one RUL estimate for the latest cycle. Development and inference share the same feature-construction logic.

### Dataset attribution

A. Saxena and K. Goebel (2008). *Turbofan Engine Degradation Simulation Data Set*. NASA Ames Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA.

Source: [NASA C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data).

This is an independent educational project and is not affiliated with or endorsed by NASA. The dataset is third-party material; its redistribution and reuse terms are separate from any license covering the project code.

## Model Development and Results

I started with a Random Forest benchmark, then compared Extra Trees and Histogram Gradient Boosting regressors. The experiments included nested grouped cross-validation for hyperparameter tuning and a comparison of weighted and unweighted training.

The final comparison uses the frozen Random Forest recipe and a fixed, unweighted Extra Trees recipe. Both use the same 36-feature contract and compatible engine-grouped evaluation conditions. The Random Forest recipe was refitted within each training boundary; the already-fitted serving artifact was not used to generate the cross-validation predictions.

The primary metric was pooled out-of-fold (OOF) RMSE, with pooled OOF MAE as a supporting metric. Both are measured in operating cycles; lower is better.

| Model recipe | Pooled OOF RMSE (cycles) | Pooled OOF MAE (cycles) |
|---|---:|---:|
| Random Forest (benchmark) | 37.835 | 26.624 |
| Extra Trees (fixed unweighted challenger) | 37.473 | 26.337 |

![Random Forest and Extra Trees Model Performance Comparison](docs/assets/model_performance.png)

Extra Trees achieved **0.96% lower pooled OOF RMSE** (0.362 cycles) and **1.08% lower pooled OOF MAE** (0.287 cycles). The improvement was modest. Rather than continue tuning indefinitely, I moved on to compatibility checks, model governance, and the engineering work around serving and monitoring.

These are development-set comparisons, not an independent estimate of the final challenger's generalization performance. The fixed recipe was selected using development data, and its score should not be confused with the nested-CV estimate of the tuning procedure. I have not established statistical significance or an operational benefit from the improvement.

The chart is generated from the comparison CSV. See [model results and documentation evidence](docs/model_results_evidence.md) for the exact metrics, model configuration, and supporting records.

| Evidence | Report |
|---|---|
| Experiment methodology | [Experiment contract](reports/phase_31_experiment_contract.json) |
| Final comparison | [Model comparison](reports/phase_31_handoff_model_comparison.csv) |
| Fixed Extra Trees configuration | [Challenger recipe](reports/phase_31_tg3_fixed_challenger_recipe.json) |
| Experimental decision | [Phase 3.1 handoff](reports/phase_31_handoff.json) |
| Registry promotion | [Phase 3.2 promotion decision](reports/phase_32_promotion_decision.json) |

## ML Engineering and MLOps

### Inference and API serving

The inference pipeline validates engine history, constructs temporal features, enforces the ordered feature contract, and uses a verified fitted artifact to estimate RUL. The application loads the model at startup rather than loading or fitting a model for each request.

FastAPI handles HTTP requests and responses. The inference pipeline remains responsible for domain validation and feature construction, so other clients can use the same prediction service without reproducing the ML logic.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/metadata` | Model and inference-contract metadata |
| POST | `/predict` | Latest-cycle RUL prediction |

### Testing and packaging

The tests cover inference, input validation, artifact loading, API behavior, monitoring, and retraining decisions. They include failure cases and behavioral invariants rather than just successful predictions. The coverage configuration measures statements and branches and sets a minimum threshold of 60%.

Docker packages the API with its frozen inference artifacts, and GitHub Actions provides continuous integration.

### Model lifecycle governance

I used MLflow for experiment lineage, model versioning, and a gated promotion workflow. Predictive performance was only one of the requirements; the challenger also had to meet compatibility, software quality, and provenance requirements.

The [promotion decision](reports/phase_32_promotion_decision.json) records that Extra Trees version 3 passed the required gates and became the `champion` of `fd001-rul`, replacing Random Forest version 4 in the registry. No deployment cutover was performed.

The checked-in Dockerfile still packages the frozen Phase 1.6 Random Forest artifacts. Moving a registry alias does not replace those files. The historical promotion record is not a live lookup of the registry or a measurement of what an independently running API has loaded.

### Monitoring

The API writes separate service-request and prediction events. Prediction telemetry records the actual served-model identity, prediction context, feature values, and estimated RUL.

The drift monitor uses Population Stability Index (PSI) to compare the 36 input-feature distributions and the predicted-RUL distribution against frozen historical reference bins. It evaluates the latest 30 prediction events and checks that their model identity is compatible with the reference.

The monitor reports stable, warning, alert, insufficient-data, or reference-incompatible states. Its thresholds are operational heuristics. A drift alert is a reason to investigate, not proof that the model's prediction error has increased.

### Delayed labels and retraining

True RUL may not be available when a prediction is made. Once trustworthy outcomes are available and aligned with the original predictions, RMSE and MAE can be used to assess performance directly.

The retraining decision logic considers the quality of that evidence and the results of an investigation before authorizing a separate challenger fit. The existing model remains unchanged while a challenger would undergo evaluation, validation, promotion, and a separate deployment decision.

I tested this decision workflow with controlled scenarios. It does not ingest live outcome labels or automatically retrain and deploy models.

## Running the Project

### Prerequisites

- Git
- Python 3.13 (`>=3.13,<3.14`; developed using Python 3.13.1)
- Docker, if running the containerized API

The commands below assume a macOS or Linux shell and are run from the repository root. Windows users will need to adapt the shell and virtual-environment activation commands.

### Local installation

Clone the repository using its GitHub clone URL and change into the cloned directory. Create and activate a virtual environment:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python --version
```

Install the project with its development, demo, and MLOps dependencies:

```bash
python -m pip install -c requirements/constraints.txt -e ".[dev,demo,mlops]"
python -m pip check
```

For the notebooks and chart generation, install the notebook dependencies as well:

```bash
python -m pip install -c requirements/constraints.txt -e ".[notebook]"
```

### Data and model artifacts

The application and experiment workflows expect the following files at these locations:

**FD001 dataset**

```text
data/raw/CMAPSSData/
├── train_FD001.txt
├── test_FD001.txt
└── RUL_FD001.txt
```

If the raw dataset is not included in your checkout, obtain it from the [NASA dataset source](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) and place the FD001 files in the directory above.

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

The frozen fitted model allows the API to run without repeating training. The reference files allow the drift monitor to run without rebuilding the historical reference population. The Dockerfile packages the inference artifacts without the raw training data.

Only load serialized model artifacts from trusted sources. Hash verification alone does not make an untrusted serialized object safe.

### Start the API locally

In terminal 1, with the virtual environment active:

```bash
python -m uvicorn predictive_maintenance.api.main:app --host 127.0.0.1 --port 8000
```

Leave this running. The interactive API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) when the default FastAPI documentation is enabled.

In another terminal, check that the API responds:

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/metadata
```

These checks verify service availability and metadata, not prediction execution.

### Run the Streamlit client

With the API running, open a separate terminal at the repository root:

```bash
source .venv/bin/activate
python -m streamlit run src/predictive_maintenance/demo/app.py
```

The client defaults to `http://127.0.0.1:8000`. Open the local Streamlit URL printed in the terminal and follow the [demonstration guide](docs/demo_guide.md) to try a prediction.

### Run the API with Docker

Docker is an alternative to running Uvicorn directly. Stop any existing service using host port 8000 and make sure the Docker daemon is running.

```bash
docker build -t pm-api .
docker run --rm -p 127.0.0.1:8000:8000 pm-api
```

Leave the container running and check the endpoints from another terminal:

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/metadata
```

The local Streamlit client can connect using the same default API address. Press `Ctrl+C` in the Docker terminal to stop the container.

This image packages the API, not the entire MLflow and monitoring environment. Container-local telemetry is lost when the container is removed unless persistent storage is configured.

### Run automated tests

With the development dependencies installed:

```bash
python -m pytest -q
```

To run the coverage and dependency checks:

```bash
python -m pytest --cov=predictive_maintenance --cov-report=term-missing -q
python -m pip check
```

### Evaluate runtime drift monitoring

After generating successful predictions through the local API, run:

```bash
python scripts/phase33_monitor_runtime.py
```

This is an on-demand check, not a scheduled monitoring service. Fewer than 30 compatible prediction events are insufficient for a distribution assessment. A reference-incompatible window must be reconciled before evaluation. The reference files do not substitute for actual prediction telemetry.

### Regenerate the model-performance chart

With the notebook dependencies installed:

```bash
python scripts/build_model_performance.py
```

This reads `reports/phase_31_handoff_model_comparison.csv` and generates `docs/assets/model_performance.png` without retraining either model.

## Reproducibility

On December 8, 2026, I validated the application from a fresh remote Git clone on my Mac (macOS 26.7.3, ARM64, Python 3.13.1). I created a new virtual environment, installed the declared dependencies, checked the model artifacts, ran the tests, exercised the FastAPI and Streamlit application, and built and ran the Docker image. The checks passed on that environment.

The runtime monitor correctly returned `insufficient_data`: there were four prediction events, fewer than the 30 required for a drift assessment. No PSI distribution comparisons were performed on that window.

The validated repository commit was `0d37d0a4bfc5a5f615f05acf75ef4622eb8263cd`. See the [reproducibility validation record](docs/reproducibility_check.md) for the environment, checks, and limitations.

This was a same-machine fresh-clone validation, not an independent third-party or cross-platform reproduction. Running the application with the existing fitted artifact is also different from reproducing all the original training and evaluation experiments or restoring the historical local MLflow registry.

For experimental reproduction, start with the [experiment contract](reports/phase_31_experiment_contract.json), [fixed challenger recipe](reports/phase_31_tg3_fixed_challenger_recipe.json), and [experiment ledger](reports/phase_31_experiment_ledger.csv). The dataset, feature definitions, grouped splits, dependencies, and evaluation scripts are all relevant to that process.

## Repository Organization

| Location | Contents |
|---|---|
| `src/predictive_maintenance/data/` | Data loading, targets, and evaluation preparation |
| `src/predictive_maintenance/features/` | Feature definitions and temporal feature engineering |
| `src/predictive_maintenance/inference/` | Artifact loading, validation, and prediction |
| `src/predictive_maintenance/api/` | FastAPI application |
| `src/predictive_maintenance/demo/` | Streamlit client and HTTP integration |
| `src/predictive_maintenance/monitoring/` | Telemetry and drift monitoring |
| `src/predictive_maintenance/retraining/` | Performance assessment and retraining decisions |
| `data/` | Dataset resources |
| `notebooks/` | Exploratory modeling and analysis |
| `tests/` | Automated software tests |
| `scripts/` | Experiments, validation, and operational utilities |
| `reports/` | Evaluation records, policies, and model artifacts |
| `docs/` | Technical documentation |
| `docs/assets/` | Diagrams, charts, and screenshots |
| `requirements/` | Dependency constraints |
| `.github/workflows/` | Continuous integration configuration |

## Technical Documentation

- [Technical design](docs/technical_design.md) — modeling methodology, inference architecture, governance, monitoring, and retraining.
- [Model results and documentation evidence](docs/model_results_evidence.md) — exact metrics, estimator configuration, and lifecycle evidence.
- [Experimental comparison](reports/phase_31_handoff_model_comparison.csv) — underlying benchmark and challenger results.
- [Promotion decision](reports/phase_32_promotion_decision.json) — recorded approval and registry promotion, separate from deployment.
- [Drift policy](reports/phase_33_drift_policy.json) — reference and current-window monitoring rules.
- [Retraining contract](reports/phase_34_retraining_contract.json) — evidence requirements and retraining boundaries.
- [Demonstration guide](docs/demo_guide.md) — application walkthrough and MLOps examples.
- [Reproducibility validation](docs/reproducibility_check.md) — fresh-clone execution, environment reconstruction, artifact verification, and container validation.

## Limitations and Scope

- The dataset is simulated. The system has not served a live industrial fleet, and the experimental results do not establish maintenance cost savings or statistical significance.
- The official test set was used during initial development and is not a fresh holdout for subsequent challenger selection.
- Monitoring uses local telemetry and controlled drift scenarios rather than distributed production infrastructure.
- Delayed-label performance decisions use controlled examples, not an operational outcome-label pipeline or a representative production performance baseline.
- No actual production retraining, automatic challenger deployment, or executed production rollback has been demonstrated.
- Registry promotion, deployment configuration, and runtime serving identity are separate states.

If I were extending this project for industrial use, my priorities would be representative operating data, reliable outcome-label collection, centralized monitoring, and a controlled deployment and rollback mechanism. For this portfolio, I chose to focus on the engineering foundations and the reasoning behind those decisions.