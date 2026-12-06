## Phase 4.1 — Task Group 1 Active Recall

### Question 1
Why are we deliberately withholding exact model metrics and a statement like “Extra Trees is the production model” from the first version of the README, even though those details might make the project sound more impressive?

**Best sections to review: 1C — Metrics, 1F — Baseline vs. Challenger, 1J — Deferred Evidence**

*In the first version of the README, we are deliberately withholding exact model metrics and a statement like "Extra Trees is the production model" because that would be stating features of the project from memory rather than pairing claims with an evidence chain. Even though those details might make the project sound more impressive, we would also need to include details showing that the actual serving path proves our claim.*

Documentation claims should be supported by evidence appropriate to the claim. Experimental metrics require retained evaluation results, whereas serving-model claims require verification of the actual runtime artifact. Experimental superiority alone does not establish deployment.

### Question 2
Why is “production-oriented ML system” a more accurate description of this portfolio project than simply calling it a “production ML system,” and which implemented capabilities still justify emphasizing MLOps and production engineering?

**Best sections to review: 1D — README Opening, 1H — Production-Oriented Wording**

*"Production-oriented ML system" is a more accurate description of this portfolio project than simply calling it a "Production ML System" because we never served RUL predictions for actual production raw engine histories. We only exhibited production capabilities with simulated data, not data from the real world. Calling our application a production system would be a false claim in that regard.*

*As for which implemented capabilities still justify emphasizing MLOps and production engineering, there were many production patterns that we authentically implemented. These include API serving, tests, containerization, CI, artifact verification, model lifecycle governance, telemetry, monitoring, and retraining logic.*

ML experiment -> Train and evaluate the predictive model

Production-oriented ML system -> Engineer the surrounding software and capabilities

Operational production ML system -> Serve real workloads and manage the system under actual operational conditions

### Question 3
How does the new README opening implement progressive disclosure, and what information should a reader understand after the first minute that they do not yet need to understand in technical detail?

**Best sections to review: 1A–1B — README Goals and Information Architecture, 1K — Hiring-Manager Test**

*The new README opening implements progressive disclosure by implementing a framework of first having a set of facts that the reader should be able to understand after 15 seconds of reading, and then a deeper and more detailed set of facts for subject matter experts that a reader should be able to understand after 60 seconds of reading.*

*As for what information a reader should understand after the first minute that they do not yet need to understand in technical detail, they should understand a bit more than just the surface facts of the project. After 15 seconds, they should be able to understand that the project is an end-to-end production-oriented ML system that predicts remaining useful life of NASA turbojet engines. After 60 seconds, they should be able to understand the sequences of events that went into developing the system, starting with leakage-aware model development and ending with evidence-driven retraining.*

15 seconds -> Problem, objective, scope, and overall value

60 seconds -> Architecture, inference, serving, testing, governance, monitoring, and retraining capabilities

### Ideas to Retain

* The README opening should optimize for comprehension, not completeness. 

* "Production-oriented" is a more defensible description than implying real industrial production operation.

* Architecture should show that information enters the actual inference system, not merely say "data -> model."

* Technologies are more impressive when tied to concrete engineering responsibilities. 

* The first-minute of the README should explain the lifecycle without prematurely committing to unverified metrics or serving-state claims.

### Additional Ideas to Retain 

* Progressive disclosure is about prioritizing information according to the reader's needs, not simply increasing the amount of information presented.

* A reader can understand what a capability accomplishes without understanding precisely how it works. 

* Technical depth should be accessible without being mandatory. 

* A strong README minimizes the cognitive effort required to appreciate the project while preserving the evidence needed to scrutinize it.