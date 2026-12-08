# Demonstration Guide

This guide presents the existing predictive-maintenance application and its supporting MLOps capabilities. The dataset is simulated NASA C-MAPSS FD001; the demonstration is not a live industrial deployment.

## 1. Two-minute portfolio tour

| Time | Show | Explain |
|---|---|---|
| 0:00–0:20 | [Architecture](assets/system_architecture.svg) | Model development and governance, serving, and operational feedback are separate architectural planes. |
| 0:20–1:00 | [Successful inference](assets/successful_prediction.png) | A complete observed engine history is transformed into the locked 36-feature representation and a latest-cycle RUL estimate is returned through FastAPI to Streamlit. |
| 1:00–1:20 | [Invalid input](assets/invalid_input.png) | Unsupported input is prevented or rejected rather than producing an unreliable prediction. Identify whether the displayed check is frontend preflight or backend rejection. |
| 1:20–1:40 | [Model comparison](assets/model_performance.png) | The fixed Extra Trees challenger reduced pooled out-of-fold RMSE by about 0.96% under the retained engine-grouped comparison. This is a modest development-set result, not an industrial performance claim. |
| 1:40–2:00 | [Model results and evidence](model_results_evidence.md) | Registry promotion, deployment, and runtime serving identity are distinct; monitoring and retraining decisions require separate evidence. |

The [application overview](assets/streamlit_overview.png) provides additional context. Screenshots illustrate specific executions; they do not replace automated tests or scientific evaluation.

## 2. Live application demonstration

Follow the installation instructions in the [README](../README.md). Use Python 3.13 with the project virtual environment active. Run the following commands from the repository root.

Terminal 1 — start the backend:

```bash
python -m uvicorn predictive_maintenance.api.main:app --host 127.0.0.1 --port 8000
```

Terminal 2 — start the frontend:

```bash
python -m streamlit run src/predictive_maintenance/demo/app.py
```

Open the local URL printed by Streamlit. The default backend address is `http://127.0.0.1:8000`. Stop any other process occupying that port before starting the backend.

Terminal 3 — check the API:

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/metadata | python -m json.tool
```

Submit a valid, complete history for one engine with at least ten cycles (for example, a 50-cycle prefix if available). Confirm that the reported engine and cycle match the input and the RUL result is finite. Then demonstrate an unsupported input, such as a five-cycle history, using the interface if it permits that input. If the frontend prevents submission, describe that as frontend validation. Backend rejection must be demonstrated separately with a direct API request or an applicable API test.

The prediction value depends on the actual input and fitted artifact. A successful request does not establish predictive accuracy.

## 3. Supporting MLOps evidence

### Experimentation and model governance

- [Phase 3.1 experiment contract](../reports/phase_31_experiment_contract.json): evaluation boundaries and comparison requirements.
- [Final comparison](../reports/phase_31_handoff_model_comparison.csv): Random Forest RMSE 37.834572; Extra Trees RMSE 37.472596, both measured in cycles.
- [Fixed challenger recipe](../reports/phase_31_tg3_fixed_challenger_recipe.json): selected Extra Trees configuration.
- [Promotion decision](../reports/phase_32_promotion_decision.json): records approval and promotion of Extra Trees version 3 to the `champion` alias of `fd001-rul`; no deployment cutover was performed.

The promotion record establishes a historical decision, not the current live alias. The documented serving configuration uses the frozen Phase 1.6 artifact rather than automatically resolving the registry alias. Inspect the running service and loader to establish current serving identity.

### Telemetry and drift monitoring

With the host-based API running and successful demo requests collected, inspect local telemetry:

```bash
tail -n 5 runtime/telemetry/events.jsonl
```

Prediction and service events can be associated by request ID. A frontend-blocked attempt generates no backend event. A domain-level rejection reaching the instrumented route should generate service telemetry without a successful prediction event, assuming the telemetry store works.

Run the local monitor on demand:

```bash
python scripts/phase33_monitor_runtime.py
```

The [drift policy](../reports/phase_33_drift_policy.json) defines the reference and window requirements. A small number of demonstration predictions may yield `insufficient_data`; this is appropriate policy behavior, not proof of stability. Older local events may also be present, so inspect the actual evaluated window. An incompatible model/reference identity must be reconciled rather than interpreted as drift.

The [controlled drift scenario summary](../reports/phase_33_tg3_monitoring_summary.json) documents detector validation using a control and injected distribution shifts. This is not evidence of actual fleet drift. A drift alert is not by itself proof of degraded predictive performance.

### Delayed labels and retraining decisions

- [Retraining contract](../reports/phase_34_retraining_contract.json): when investigation or retraining can be justified.
- [Decision validation](../reports/phase_34_tg2_retraining_decision_validation.json): controlled labeled performance scenarios.
- [Retraining handoff](../reports/phase_34_tg3_retraining_handoff.json): workflow boundary between eligibility and actual fitting.

Explain that trustworthy outcomes are required for direct RMSE/MAE assessment. Retraining eligibility, fitting, promotion, and deployment are separate decisions. No genuine newly labeled production dataset or production retraining event is claimed.

## 4. Verification and shutdown

From a free terminal with the virtual environment active:

```bash
python -m pytest --cov=predictive_maintenance --cov-report=term-missing -q
python -m pip check
git status --short
```

Inspect the five screenshots/figures and their README links. Check that the demo guide links resolve locally and that each caption accurately describes the evidence. Do not commit local telemetry, temporary demo inputs, or private information captured in screenshots. Stop Streamlit and FastAPI with `Ctrl+C` in their respective terminals.

A successful local demo and passing tests establish behavior under the exercised conditions. Fresh-clone validation and final repository polish are separate tasks.
