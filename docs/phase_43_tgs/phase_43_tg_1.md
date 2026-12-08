## Phase 4.3 — Task Group 1 Active Recall

### Question 1
What is a hidden dependency, and why does validating an application in a fresh remote clone with a newly created virtual environment provide stronger reproducibility evidence than repeatedly executing it in the original development environment?

**Best sections to review: 1A–1C — Reproducibility, Hidden Dependencies, and Environment Isolation; 1F–1H — Fresh Clone and Dependency Reconstruction**

*A hidden dependency is something required for successful execution that is not adequately declared, distributed, or documented.*

*As for why validating an application in a fresh remote clone with a newly created virtual environment provides stronger reproducibility evidence than repeatedly executing it in the original development environment, being able to run it in a newly created virtual environment offers confirmation that we didn't accidentally introduce any hidden dependencies during development.*

### Question 2
What is the difference between reproducing application behavior, reproducing model-development experiments, and restoring historical operational state? Why can our inference application be reproducible even when the original MLflow registry is absent from a fresh clone?

**Best sections to review: 1D — Reproduction Scope; 1I — Artifact Availability; 1M — MLflow Reproducibility Boundary**

*Reproducing application behavior is...*

*Reproducing model-development behavior...*

### Question 3
What additional reproducibility evidence does a fresh Docker build provide compared with a fresh Python virtual environment, why does Docker not independently guarantee reproducibility, and why should our reproduction evidence record identify the exact validated Git commit?

**Best sections to review: 1E — Repository Identity; 1N — Docker Validation; 1P — Reproduction Evidence**