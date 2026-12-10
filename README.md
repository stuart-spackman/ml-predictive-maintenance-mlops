# Predictive Maintenance MLOps

I started this project after finishing my master's degree in computer science. With my background in semiconductor engineering and reliability, I was interested in predictive maintenance and wanted to learn what goes into building an ML application beyond training and evaluating a model.

The application uses NASA's C-MAPSS FD001 dataset to predict the remaining useful life (RUL) of turbofan engines. I worked through model development, inference, API serving, testing, containerization, model versioning, drift monitoring, and retraining decisions. I made extensive use of AI for code generation, with most of my time spent understanding the underlying concepts, architecture, design decisions, and how to validate the different parts of the system.

This is a locally run portfolio project using simulated engine data, not an industrial deployment.

## System Architecture

![System architecture](docs/assets/system_architecture.svg)

The application takes the observed operating history of an engine, checks the input, constructs 36 features, and estimates the RUL at the latest cycle. The inference pipeline is shared by the API rather than being reimplemented in the Streamlit client. The model is loaded when the API starts.

I kept model development, serving, and monitoring separate. This was particularly useful when working through the distinction between evaluating a challenger model, promoting it in a registry, and actually deploying it.

## Application Demo

![Streamlit application overview](docs/assets/streamlit_overview.png)

The Streamlit client sends engine history to the FastAPI backend. The input must contain a complete observed history for one engine, with at least 10 operating cycles.

![Successful RUL prediction](docs/assets/successful_prediction.png)

The application also checks for invalid input and insufficient history. See the [invalid input example](docs/assets/invalid_input.png), [insufficient history example](docs/assets/insufficient_history.png), and [demo guide](docs/demo_guide.md) for more detail.

## Machine Learning

FD001 contains simulated run-to-failure training trajectories and test trajectories that end before failure. For each training engine, I calculated RUL as the difference between the final failure cycle and the current cycle. The final failure cycle is not used as an input feature.

Some of the main considerations during model development were:

- Using engine-grouped cross-validation so that rows from the same engine do not appear in both training and validation folds.
- Constructing temporal features (lags, differences, and rolling means) using only information available through the current cycle.
- Comparing models on matched observations and keeping learned preprocessing within the training boundary.
- Using nested grouped cross-validation for tuning, and comparing weighted and unweighted training.

I started with a Random Forest model and later evaluated Extra Trees and Histogram Gradient Boosting. The final comparison below is between the refitted Random Forest benchmark recipe and the fixed, unweighted Extra Trees challenger recipe, using the same 36 features and compatible engine-grouped evaluation conditions.

| Model | Pooled out-of-fold RMSE (cycles) | Pooled out-of-fold MAE (cycles) |
|---|---:|---:|
| Random Forest | 37.835 | 26.624 |
| Extra Trees | 37.473 | 26.337 |

![Model performance comparison](docs/assets/model_performance.png)

Extra Trees achieved a 0.96% reduction in RMSE and a 1.08% reduction in MAE. The improvement was fairly small, so I moved on to the engineering work around model compatibility, governance, and monitoring rather than continuing to tune the models.

These are development-set results. The challenger recipe was selected using development data, and the official FD001 test set had already been examined during earlier development. I did not establish statistical significance or an operational benefit from the improvement. See the [model results and supporting evidence](docs/model_results_evidence.md) and [comparison CSV](reports/phase_31_handoff_model_comparison.csv) for the details.

## ML Engineering and MLOps

- **Inference:** Shared temporal feature construction, input validation, a fixed 36-feature contract, and verification of saved model artifacts.
- **Serving:** FastAPI endpoints for health (`GET /health`), metadata (`GET /metadata`), and prediction (`POST /predict`), with a Streamlit client.
- **Testing and packaging:** pytest, statement and branch coverage with a 60% minimum configured threshold, Docker packaging of the API, and GitHub Actions CI.
- **Model lifecycle:** MLflow experiment tracking, model versioning, and promotion gates based on performance, compatibility, and provenance.
- **Monitoring:** Structured request and prediction telemetry, with Population Stability Index (PSI) used to assess feature and prediction drift over a window of 30 compatible prediction events.
- **Retraining decisions:** Controlled examples of delayed-label performance assessment using RMSE and MAE, investigation, and authorization of a separate challenger fit when justified.

Extra Trees version 3 was promoted to the `champion` alias in the MLflow registry, as recorded in the [promotion decision](reports/phase_32_promotion_decision.json). The API still serves the frozen Random Forest artifact. I did not perform a deployment cutover, and changing the registry alias does not change the model packaged in the Docker image.

The monitoring and retraining scenarios were controlled examples. The project does not collect live outcome labels, monitor an actual fleet, or automatically retrain and deploy models. Drift is an indication that something may need investigation, not direct evidence that model performance has degraded.

## Running the Project

The following commands are intended for a macOS or Linux shell. The project requires Python 3.13 (developed using 3.13.1). Docker is optional.

### Installation

```bash
git clone https://github.com/stuart-spackman/ml-predictive-maintenance-mlops.git
cd ml-predictive-maintenance-mlops
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -c requirements/constraints.txt -e ".[dev,demo,mlops]"
python -m pip check
```

To run the notebooks or regenerate the performance chart:

```bash
python -m pip install -c requirements/constraints.txt -e ".[notebook]"
```

The FD001 data, frozen Random Forest model, and monitoring reference files are included in the current repository. The API can run without repeating model training. Only load serialized model artifacts from trusted sources.

### Run the API and Streamlit client

In the first terminal, with the virtual environment active:

```bash
python -m uvicorn predictive_maintenance.api.main:app --host 127.0.0.1 --port 8000
```

The API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). In a second terminal, from the repository root:

```bash
source .venv/bin/activate
python -m streamlit run src/predictive_maintenance/demo/app.py
```

Open the Streamlit URL shown in the terminal. Example inputs are available in [`examples/demo/`](examples/demo/), including a valid 20-cycle engine history. See the [demo guide](docs/demo_guide.md) for a walkthrough.

### Docker alternative

Stop the local API first if it is already using port 8000.

```bash
docker build -t pm-api .
docker run --rm -p 127.0.0.1:8000:8000 pm-api
```

The local Streamlit client can connect to the containerized API using its default address. The image packages the API and frozen model, not the entire MLflow and monitoring environment. Container-local telemetry is not retained unless persistent storage is configured.

### Tests and monitoring

```bash
python -m pytest --cov=predictive_maintenance --cov-report=term-missing -q
python -m pip check
```

After generating predictions through the host-based API, the runtime monitoring script can be run on demand:

```bash
python scripts/phase33_monitor_runtime.py
```

The monitor needs at least 30 compatible prediction events to assess drift. This script also updates a tracked integration report, so check your working tree before committing any generated output.

## Reproducibility

On December 8, 2026, I performed a fresh-clone validation on my Mac using a new virtual environment. This included installing the dependencies, checking model artifacts, running the tests, exercising the API and Streamlit client, and building and running the Docker image. The checks were reported as passing at the time.

The monitor returned `insufficient_data` because the validation generated only four prediction events. This was the expected behavior.

The [validation record](docs/reproducibility_check.md) contains the tested commit, environment, results, and limitations. This was a same-machine application reproduction, not an independent reproduction of all the training experiments or the original MLflow registry.

## Repository Structure and Documentation

| Directory | Contents |
|---|---|
| [`src/predictive_maintenance/`](src/predictive_maintenance/) | Data, features, inference, API, demo, monitoring, and retraining modules |
| [`notebooks/`](notebooks/) | Exploratory analysis and model development |
| [`tests/`](tests/) | Automated tests |
| [`scripts/`](scripts/) | Experiment, validation, and monitoring utilities |
| [`reports/`](reports/) | Model artifacts, evaluation results, policies, and decision records |
| [`docs/`](docs/) | Technical documentation and visualizations |
| [`requirements/`](requirements/) | Dependency constraints |

For more detail on the project:

- [Technical design](docs/technical_design.md)
- [Model results and evidence](docs/model_results_evidence.md)
- [Demonstration guide](docs/demo_guide.md)
- [Reproducibility validation](docs/reproducibility_check.md)
- [Experiment contract](reports/phase_31_experiment_contract.json)
- [Drift policy](reports/phase_33_drift_policy.json)
- [Retraining contract](reports/phase_34_retraining_contract.json)

## Dataset

A. Saxena and K. Goebel (2008). *Turbofan Engine Degradation Simulation Data Set*. NASA Ames Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA.

Source: [NASA C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data).

This is an independent educational project and is not affiliated with or endorsed by NASA. The dataset is third-party material, and its redistribution and reuse terms are separate from those of the project code.