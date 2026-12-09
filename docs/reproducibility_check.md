# Application Reproducibility Check

## Validation scope

On December 8, 2026, the project author performed a same-machine fresh-clone validation of the application using a new clone from the remote Git repository, a newly created Python virtual environment, and a fresh Docker build. The objective was to reconstruct and exercise the application without relying on the original development checkout or its virtual environment.

## Validated repository and environment

| Property | Recorded value |
|---|---|
| Validation date | 2026-12-08 |
| Git branch | `main` |
| Validated commit | `0d37d0a4bfc5a5f615f05acf75ef4622eb8263cd` |
| Host operating system | macOS 26.7.3 (build 25G342) |
| Host architecture | arm64 |
| Python version | 3.13.1 |
| Dependency configuration | `pyproject.toml` and `requirements/constraints.txt` |
| Validation type | Same-machine remote clone, isolated Python environment, and Docker build |

The documented dependency installation command for the full local environment is:

```bash
python -m pip install -c requirements/constraints.txt -e ".[dev,demo,mlops,notebook]"
```

## Validation results

The project author reported that all application reproducibility checks passed. The table distinguishes those reported outcomes from the specific terminal evidence retained below.

| Check | Result |
|---|---|
| Fresh remote clone and commit consistency | Pass (reported) |
| New virtual environment and declared dependency installation | Pass (reported) |
| Package resolution from the fresh clone | Pass (reported) |
| Required dataset, inference artifacts, and monitoring references available | Pass (reported) |
| Frozen artifact integrity checks | Pass (reported) |
| Automated tests and configured coverage gate | Pass (reported) |
| Dependency consistency (`python -m pip check`) | Pass (reported) |
| Local FastAPI startup, health, and metadata | Pass (reported) |
| Streamlit end-to-end inference | Pass (reported) |
| Invalid-input handling | Pass (reported) |
| Runtime telemetry and monitoring | Pass; monitoring status retained below |
| Fresh Docker build | Pass (reported) |
| Containerized inference | Pass (reported) |

The exact pytest counts, measured coverage percentage, and individual command logs were not retained in this record. The configured coverage threshold is 60%; no measured percentage is asserted.

## Runtime monitoring evidence

The fresh-clone monitoring command, `python scripts/phase33_monitor_runtime.py`, produced the following status in `runtime/monitoring/current_status.json`:

| Property | Observed value |
|---|---|
| Monitoring state | `insufficient_data` |
| Prediction events available | 4 |
| Prediction events in window | 4 |
| Minimum required prediction events | 30 |
| Evaluation window size | 30 |
| Window selection | `latest_prediction_events` |
| Distribution results | Empty list (`[]`) |

This is the expected policy outcome for a window below the minimum sample requirement. The monitoring workflow executed and withheld a distributional assessment rather than reporting unsupported PSI results. It does not establish that the current population is stable or drifting.

The runtime status recorded the following reference identities:

- Frozen model artifact SHA-256: `bb5825d198d6eda27d1e720e67837a469ac7d126dfdd2e832bd9b5374514596b`
- Locked model specification SHA-256: `34cdf9c7b844f71dba555b0bdc6206ee849eee7e5634e2ee4a8d6d4ed99f4c8e`

These match the previously established frozen artifact identities. The reference fields in the monitoring status are not a substitute for independently hashing the loaded artifact; the fresh-clone integrity checks were separately reported as passing.

## Working-tree state after validation

The final `git status --short` output was:

```text
 M reports/phase_33_tg5_runtime_monitoring_integration.json
```

The runtime monitoring utility updates a tracked integration report. This is consistent with the known behavior of the utility; the working tree was therefore not clean at the end of validation. The modified report is a local execution output, not part of the original validated commit. This reproduction record does not authorize replacing historical integration evidence with that output.

## Reproduction instructions and evidence

- [Application quickstart](../README.md#running-the-project)
- [Demonstration guide](demo_guide.md)
- [Technical design](technical_design.md)
- [Model results and documentation evidence](model_results_evidence.md)
- [Dependency declarations](../pyproject.toml)
- [Dependency constraints](../requirements/constraints.txt)
- [Container definition](../Dockerfile)
- [Drift monitoring policy](../reports/phase_33_drift_policy.json)

## Conclusion and limitations

The reported validation outcomes support same-machine fresh-clone reproducibility of the application at the recorded commit. The monitoring output additionally provides concrete evidence that the reconstructed environment generated prediction events and applied the minimum-window policy.

This record does not claim independent third-party reproduction, cross-platform compatibility, bit-for-bit environment reconstruction, or complete reproduction of historical model-development experiments. The original local MLflow registry was outside the validation scope, as were real production retraining and deployment. Dataset redistribution permissions are a separate release consideration.

Future changes to dependencies, source code, model artifacts, or runtime configuration may require renewed validation. The recorded results apply to the tested repository version and environment.
