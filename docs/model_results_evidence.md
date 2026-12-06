# Model Results and Documentation Evidence

This document connects the project's reported model comparison and lifecycle decisions to retained evidence. The underlying reports remain authoritative; this document summarizes their contents and the limits of the verification.

## Evaluation methodology

- Dataset: NASA C-MAPSS FD001.
- Target: `rul`, remaining operating cycles.
- Evaluation grouping unit: engine identity (`unit_no`).
- Primary metric: pooled out-of-fold (OOF) RMSE, in cycles.
- Supporting metric: pooled OOF MAE, in cycles.
- Matched comparison conditions and temporal causality are required by the experiment contract.
- The incumbent recipe must be refitted within experimental training boundaries. The previously fitted serving artifact is not reused to generate development OOF predictions.
- The official test set was historically revealed during initial development; the Phase 3.1 contract excludes it from challenger selection.

Evidence: [experiment contract](../reports/phase_31_experiment_contract.json) and [Phase 3.1 handoff](../reports/phase_31_handoff.json). These record the methodology and conclusions; this documentation pass does not independently rerun the splits, model fits, or leakage checks.

## Final experimental comparison

| Metric | RandomForestRegressor (incumbent recipe) | ExtraTreesRegressor (fixed challenger) |
|---|---:|---:|
| Pooled OOF RMSE (cycles) | 37.83457213734644 | 37.47259616656695 |
| Pooled OOF MAE (cycles) | 26.62445294884782 | 26.33739448397378 |
| Feature count | 36 | 36 |
| Training objective | `unweighted_rows` | `unweighted_rows` |

Source: [handoff model comparison CSV](../reports/phase_31_handoff_model_comparison.csv). The values agree with the [handoff JSON](../reports/phase_31_handoff.json).

Absolute improvement = incumbent error − challenger error.

Relative improvement (%) = 100 × absolute improvement / incumbent error.

| Metric | Absolute reduction (cycles) | Relative reduction |
|---|---:|---:|
| RMSE | 0.36197597077949 | 0.9567333534669049% |
| MAE | 0.28705846487404 | 1.0781760114491377% |

The fixed unweighted Extra Trees recipe advanced to Phase 3.2. The recorded Phase 3.1 handoff states that engine-balanced weighting did not improve the primary pooled OOF RMSE and was rejected. The fixed-recipe comparison is not replaced by the lowest score from nested tuning, which evaluates a selection procedure rather than one fixed recipe.

Phase 3.1 development evidence participated in challenger selection. These scores therefore do not establish independent post-selection generalization or statistical significance.

## Challenger configuration

The [fixed challenger recipe](../reports/phase_31_tg3_fixed_challenger_recipe.json) records the modal best parameter configuration from Phase 3.1 TG2 nested CV:

```python
ExtraTreesRegressor(
    n_estimators=300,
    max_depth=20,
    max_features="sqrt",
    min_samples_leaf=2,
    min_samples_split=5,
    random_state=42,
)
```

This reproduces the explicitly recorded parameters, not an exhaustive inventory of implicit library defaults. The selected training objective is `unweighted_rows`, and the 36-feature contract is identified by the [locked specification](../reports/phase_16_locked_model_spec.json).

## Model lifecycle state

| State | Evidence-supported result | Evidence |
|---|---|---|
| Experimental | Fixed Extra Trees challenger has lower recorded pooled OOF RMSE than the incumbent recipe | [Phase 3.1 handoff](../reports/phase_31_handoff.json) |
| Registry, at the recorded promotion | `fd001-rul` version 3 (Extra Trees) approved; champion alias recorded as version 3 after promotion, replacing version 4 (Random Forest) | [Phase 3.2 promotion decision](../reports/phase_32_promotion_decision.json) |
| Deployment, at the recorded promotion | No cutover performed (`deployment_cutover_performed: false`) | [Phase 3.2 promotion decision](../reports/phase_32_promotion_decision.json) |
| Configured Docker serving artifacts | Phase 1.6 frozen Random Forest artifact, locked specification, and fit record explicitly packaged | [Dockerfile](../Dockerfile), [Phase 3.1 handoff](../reports/phase_31_handoff.json) |
| Current runtime serving identity | Not directly inspected in this documentation verification; the frozen files match their historical hashes | Local SHA-256 check below; runtime inspection is separate |

### Recorded promotion decision

- Registered model: `fd001-rul`.
- Candidate: Extra Trees, version `3`.
- Previous incumbent: Random Forest, version `4`.
- Candidate source run ID: `3f295e0647d74d9b880ef5d3b2a54e4c` (recorded status `FINISHED`).
- Candidate source artifact: `models:/m-6edd32280f314aa4ae51e9489ae23303`.
- Decision: `approved`; `promotion_performed: true`; `all_required_gates_passed: true`.
- Champion alias after decision: `3`.
- Deployment cutover: `false`.

The promotion record marks all eight listed gate results as true: candidate identity, predictive performance, artifact/feature compatibility, serving inference compatibility, software quality, provenance/versioning, final pip check, and final pytest. The report records Git commit `aa8f5bb27953210b523cfaa88db95768e5850763` with `dirty: true`. The recorded commit alone therefore does not identify every source change present at the time of promotion.

These are historical recorded outcomes, not a fresh registry query or a fresh execution of the gates. Registry version numbers are identifiers, not quality rankings.

## Frozen artifact identities

The following SHA-256 values were observed in the local repository on 2026-12-06 and match the historical frozen artifact identities:

| File | SHA-256 |
|---|---|
| [Fitted model](../reports/phase_16_final_fitted_model.joblib) | `bb5825d198d6eda27d1e720e67837a469ac7d126dfdd2e832bd9b5374514596b` |
| [Locked specification](../reports/phase_16_locked_model_spec.json) | `34cdf9c7b844f71dba555b0bdc6206ee849eee7e5634e2ee4a8d6d4ed99f4c8e` |

Recheck from the repository root:

```bash
shasum -a 256 \
  reports/phase_16_final_fitted_model.joblib \
  reports/phase_16_locked_model_spec.json
```

File identity does not independently establish runtime identity, predictive correctness, or the safety of untrusted serialized artifacts.

## Evidence index

| Evidence | Source |
|---|---|
| Experiment rules | [Phase 3.1 experiment contract](../reports/phase_31_experiment_contract.json) |
| Screening, tuning, weighting summaries | [Screening](../reports/phase_31_tg1_challenger_summary.csv), [tuning](../reports/phase_31_tg2_tuning_summary.csv), [weighting](../reports/phase_31_tg3_weighting_summary.csv) |
| Experiment lineage | [Ledger](../reports/phase_31_experiment_ledger.csv), [manifest](../reports/phase_31_experiment_manifest.json) |
| Final comparison and recipe | [Comparison](../reports/phase_31_handoff_model_comparison.csv), [recipe](../reports/phase_31_tg3_fixed_challenger_recipe.json), [handoff](../reports/phase_31_handoff.json) |
| Promotion policy and supporting gate records | [Contract](../reports/phase_32_promotion_contract.json), [gate results](../reports/phase_32_tg2_gate_results.json), [compatibility results](../reports/phase_32_tg3_compatibility_results.json) |
| Recorded promotion outcome and evidence hashes | [Promotion decision](../reports/phase_32_promotion_decision.json) |
| Frozen model provenance | [Fit record](../reports/phase_16_final_fit_record.json), [locked specification](../reports/phase_16_locked_model_spec.json) |

The index includes located supporting files; not all listed reports were read in this documentation verification. The evidence hashes recorded in the promotion decision have not been independently recomputed in this pass.

## Interpretation and verification boundaries

Verification date: 2026-12-06.

The final comparison CSV, fixed recipe, experiment contract, Phase 3.1 handoff, Phase 3.2 promotion record, and two local artifact hashes were inspected for this documentation update. The recorded values and decisions are consistent across the supplied evidence.

Remaining verification boundaries:

- The present MLflow alias and the loaded estimator of a currently running API were not queried during this pass.
- The promotion record's supporting evidence hashes and individual gate outcomes were not independently replayed.
- Fresh-clone reproducibility and independent experimental reproduction are separate checks.
- Lower RMSE is an error reduction, not an accuracy percentage; statistical significance and industrial cost savings are not established.
- Controlled monitoring and retraining examples do not establish live industrial performance or a genuine production retraining event.
- Registry approval, deployment, and actual runtime serving are distinct states.