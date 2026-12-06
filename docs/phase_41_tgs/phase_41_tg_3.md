## Phase 4.1 — Task Group 3 Active Recall

### Question 1
Why is it valuable to separate the README, technical design documentation, model-results evidence, and underlying implementation rather than placing every available detail into the README? How does this separation support progressive disclosure and evidence traceability?

**Best sections to review: 3A–3C — Documentation Structure and Engineering Decisions; 3E–3F — README Methodology and Production Capabilities**

*It is valuable to separate the README, technical design documentation, model-results evidence, and underlying implementation rather than placing every available detail into the README because putting everything in the README is an effort that works against progressive disclosure. The principle we want to embody here is that the README should be like the front door to the house that is our application/system, not the entire house.*

*As for how this separation supports disclosure and evidence traceability, it allows each document or folder of documents to have a different responsibility. So we're diffusing the complexity of the explanations of how the system works instead of putting it all into one bloated document.*

Separating documentation artifacts allows each to serve a distinct responsibility. The README communicates the project's purpose, architecture, and major results; the technical design explains engineering decisions; the evidence document connects claims to retained experimental and validation records; and the implementation and tests provide executable verification. This supports progressive disclosure while allowing technical claims to be traced back to their underlying evidence. 

### Question 2
What is the difference between repeatability and reproducibility, and between reproducing the application and reproducing the model-development experiments? Why is simply publishing the source code on GitHub insufficient to establish reproducibility?

**Best sections to review: 3H–3J — Reproducibility and Repository Dependencies; 3M–3N — Quickstart and Application vs. Experimental Reproduction**

*Repeatability is being able to obtain consistent results by repeating an operation under highly similar conditions.*

*Reproducibility is when you can provide sufficient information and artifacts for someone else to recreate results or behavior from documented conditions.*

*Reproducing the application entails using a description of many things associated with the application so another engineer can build it from scratch: environment, dependencies, data, artifact availability, configuration, execution commands, and expected results.*

*Reproducing the model development experiments entails taking the dataset identical to what was used in our development process, training a model using our documented procedures, and reproducing all the same metrics and behaviors that were observed during our development process.*

*As for why simply publishing the source code on GitHub is insufficient to establish reproducbility, there is more than just code that goes into reproducing the system and its behaviors. Documentation, among other things, is needed along with the code, i.e., environment, dependencies, data, artifact availability, configuration, execution commands, and expected results.*

Repeatability concerns obtaining consistent results under substantially unchanged conditions, whereas reproducibility concerns providing sufficient information and resources for another engineer to recreate those results. Application reproduction can use an existing fitted artifact to recreate inference behavior, while experimental reproduction requires repeating the model development and evaluation methodology. Publishing source code alone is insufficent because dependencies, data, artifacts, configuration, execution instructions, and expected behavior must also be available.

### Question 3
Why is using an engine's eventual failure cycle to construct retrospective RUL training labels legitimate, while using that same future information to construct prediction-time features would constitute leakage? How does this distinction relate to the principle "At cycle t, pretend the universe ends at t"?

**Best sections to review: 3C — Technical Design, Target Construction and Leakage-Aware Evaluation; 3D — Target Construction vs. Leakage**

*Using an engine's eventual failure cycle to construct retrospective RUL training labels is legitimate, while using that samae future information to construct prediction-time features would constitue leakage because we would be using information only available by proceeding past the current cycle. Using data past the current cycle when constructing features is not allowed.*

*This distinction relates to the principle "At cycle t, pretend the universe ends at t" as a result of making sure that no information past cycle t winds up in any of the features, otherwise a feature would have access to future information. When dealing with production data, the future that was assumed in training as part of letting data leakage occur would not yet exist.*

An engine's eventual failure cycle can legitimately be used to construct retrospective RUL targets because the target because the target represents the future the model is learning to predict. However, prediction-time features must be constructed exclusively from information available through the current cycle. Using later observations to construct those features would create temporal leakage and violate the information boundary that exists during actual inference.

### Ideas to Retain 

* The README is an entry point into the project, not a substitute for all technical documentation.

* Document engineering decisions by explaining the problem, risk, chosen solution, and intended benefit.

* Future outcomes can legitimately construct supervised targets without being permitted to contribute prediction-time inputs. 

* A file existing in your development machine does not guarantee that another engineer receives it when cloning the repository. 

* Application reproduction and experimental reproduction are different objectives with different requirements. 

* Reproducibility requires dependencies, data, artifacts, configuration, and execution instructions—not just code.

* A limitations section demonstrates awareness of the boundaries of your evidence rather than diminishing your engineering accomplishments. 

* Technical documentation should minimize duplication while preserving traceability to authoritative evidence.

### More Ideas to Retain

* Progressive disclosure servers different readers; evidence traceability enables independent scrutiny of technical claims. 

* Documentation should explain engineering decisions, not merely describe implementation details. 

* Repeatability and reproducibility are related but distinct properties. 

* Reproducing inference does not necessarily require reproducing model training.

* Reproducibility readiness is not the same as verified reproducibility.

* Future outcomes may define supervised targets but must not leak into prediction-time features. 

* Temporal causality is an information-availability constraint.

* During supervised training, X and y are available; during inference, only X is available.