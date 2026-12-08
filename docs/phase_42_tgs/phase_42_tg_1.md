## Phase 4.2 — Task Group 1 Active Recall

### Question 1
Why is an architecture diagram considered a purposeful abstraction, how do we determine the appropriate level of abstraction, and why is it important to distinguish implemented information flows from conditional architectural relationships?

**Best sections to review: 1A–1D — Architecture Diagrams, Abstraction, Architectural Planes, and Conditional Relationships**

*An architectural diagram is considered an purposeful abstraction because it can be used to communicate the components of a system and their relationships in ways that are relevant to an unfamiliar reader's objective to understand the project.*

*As for how we determine the appropriate level of abstraction, we need to base it on what the reader needs to understand.This is another situation where we need to be mindful of progressive disclosure.*

*As for why it is important to distinguish implemented information flows from conditional architectural relationships, we need to be mindful of how arrows in architectural diagrams are themselves technical claims. We don't want to imply one part of the architecture needs flow from another part of the architecture if that isn't the case, and we need to be mindful of the fact that an architectural relationship doesn't necessarily imply an implemented automation mechanism.*

An architecture diagram is a purposeful abstraction because it selectively represents components and relationships relevant to a particular communication objective. The approrpriate level of abstraction depends on the audience and the questions they need answered. Implemented information flows must be distinguished from conditional relationships because architectural connections can otherwise imply execution dependencies or automation mechanisms that do not actually exist.

### Question 2
Why could a model-performance chart contain completely correct numerical values while still being misleading? What visualization decisions did we make to preserve the actual meaning and magnitude of our experimental results?

**Best sections to review: 1F–1G — Quantitative Visualization Integrity and Axis Scaling**

*A model performance chart could contain completely correct numerical values while still being misleading as a result of not properly communicating the relative scale of the numerical values. This could be the case for starting our RMSE values for our two competing models at 37.4 instead of 0. If we started the scale at 0, the less than 1% difference between the two RMSE measurements would appear tiny. If we started the scale at 37.4 though, then the difference between their respective values of 37.835 and 37.473 would appear massive.*

*As for what visualization decisions we made to preserve the actual meaning and magnitude of our experimental results, we decided to use a grouped bar chart with a vertical axis baseline that starts a zero. This reporting a modest improvement should look like a modest improvement.*

A chart can contain correct numerical values while misleading readers through inappropriate scaling, ambiguous labels, or omitted evaluation context. Our grouped bar chart uses zero baseline, explicit error metrics and units, benchmark and challenger labels, relative improvement annotations, and grouped CV pooled OOF methodology context. These decisions preserve both the magnitude and the meaning of the experimental results.

### Question 3
Why did we generate our model-performance visualization directly from the retained evaluation CSV rather than hard-code the verified metrics into the visualization script? What does this approach establish, and what aspects of scientific correctness does it not independently establish?

**Best sections to review: 1H–1I — Reproducible Visualization Generation and Implementation**

*We generated our model performance visualization directly from the retrained evaluation CSV rather than hard code the verified metrics into the visualization script because it wouldn't be desirable to introduce another independently maintained copy of the experimental results. We don't want to worry about needing to account for multiple areas of the project that need value changes in the event of a new reportout. We want to preserve the single source of truth principle.*

*As for what aspects of scientific correctness it does not independently establish, it doesn't perform any additional model training or model evaluation. The principle at play with this answer is that a ML application can be functioning properly when it comes to serving numerical values while at the same time being scientifically wrong.*

Generating the visualization directly from the retained evaluation CSV preserves a single authoritative source of experimental results while improving traceability, consistency, reproducibility, and maintainability. However, the visualization pipeline establishes the faithful transformation of retained evidence, not the scientific correctness of the experiments that produced it. Leakage prevention, evaluation comparability, and statistical significance require separate verification.

### Ideas to Retain

* An architecture diagram is a purposeful abstraction, not an exhaustive representation of every implementation detail.

* The appropriate level of abstraction depends on the audience and the question the visualization intends to answer. 

* Arrows in architecture diagrams represent technical claims; implemented information flows must be distinguished from conditional relationships. 

* Quantitative visualizations must preserve the actual magnitude and meaning of the experimental results.

* Generating visualizations from authoritative evidence preserves a single source of truth and reduces documentation inconsistencies.

* Relative paths make repository documentation portable across development environments.

### Knowledge Gaps

* Visualization integrity requires numerical, perceptual, and semantic accuracy. 

* Derived artifacts support traceability, consistency, reproducibility, and maintainability, but must be regenerated when their authoritative inputs change. 

* Accurately representing evidence is not the same as validating the process that produced that evidence.