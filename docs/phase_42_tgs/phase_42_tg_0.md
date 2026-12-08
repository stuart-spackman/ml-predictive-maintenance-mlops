## Phase 4.2 — Task Group 0 Active Recall

### Question 1
What is the distinction between documentation, demonstration, and validation? Why is a successful application demonstration insufficient by itself to establish that an ML system was engineered correctly?

**Best sections to review: 0A — Documentation vs. Demonstration; 0B–0C — Demo Audiences and Demonstration Strategy**

*Documentation is where you write explanations about a system's capabilities.*

*Demonstration is where you exhibit those capabilities.*

*Validation is where you establish that the capabilities you've documented or demonstrated behave as intended under tested conditions.*

*As for why a successful application demonstration is insufficient by itself to establish that an ML system was engineered correctly, showing correct engineering requires supporting experimental and implementation evidence that cannot comprehensively be shown in a demonstration.*

Documentation explains a system's capabilities and engineering decisions, demonstration exhibits those capabilities, and validation establishes whether they behave as intended under tested conditions. A successful prediction demonstration does not independently establish properties such as leakage prevention, generalization performance, artifact integrity, or reliable failure handling. Those require separate experimental and software verification evidence.

### Question 2
What are the three architectural planes we intend to distinguish in our system architecture diagram, what responsibilities belong to each, and why would representing the entire ML lifecycle as one uninterrupted execution pipeline be misleading?

**Best sections to review: 0C — Primary and Secondary Demonstrations; 0E — Architecture Diagram Strategy; 0H — Demonstrating MLOps Without Overclaiming**

*The three architectural planes we intend to distinguish in our system architecture diagram along with their respective resopnsibilities are:*

* Model development and governance, which has the responsibilities of developing, evaluating, and approving models. This plane is composed of grouped CV, experiments, and MLflow.

* Serving, which executes prediction requests. This plane is composed of Streamlit, FastAPI, the inference pipeline, and our serving fitted artifact.

* Operational feedback, which has the responsibilities of observing behavior and informing future decisions. This plane is composed of telemetry, PSI, delayed label evaluation, and the retraining policy.

*As for why representing the entire ML lifecycle as one uninterrupted execution pipeline would be misleading, there are components of this project that were developed and tested outside of the execution pipeline. The system we developed and the ML lifecycle cannot be confined to a single pipeline in the case of our work.*

The three architectural planes are model development and governance, inference and serving, and operational feedback. Each has distinct responsibilities and execution boundaries. Serving is request-driven, model development occurs through separate training and evaluation workflows, and operational feedback analyzes accumulated telemetry and available outcomes. Representing them as one uninterrupted execution pipeline would incorrectly imply that every prediction request triggers the entire model lifecycle.

### Question 3
What is the difference between positive-path and negative-path demonstrations, and why is demonstrating controlled failure handling particularly valuable in an ML engineering portfolio? What would these two types of demonstrations look like in our application?

**Best sections to review: 0G — Positive-Path vs. Negative-Path Demonstration; 0L — Demonstration Acceptance Criteria**

*A positive path demonstration is when you demonstrate the results of using valid inputs under expected operating conditions. It shows the application runs smoothly in its intended functions.*

*A negative path demonstration is when you deliberately show what happens when the system is given an invalid or unsupported condition.*

*As for why demonstrating controlled failure handling is particularly valuable in an ML engineering portfolio, controlled failure handling is an important component of a good ML application. A model that returns a numerical result no matter what the input is will have questionable reliability.*

*When it comes to what these two types of demonstrations would look like in our application, a positive path demonstration would show a valid input returning a valid prediction, thus showing functional correctness. For negative path demonstrations there are a lot more options. An example could be a rejection of an input with insufficient engine history, which would show that the enforcement of the input contract is working properly.*

Positive-path demonstrations exhibit intended system behavior under valid operating conditions, whereas negative-path demonstrations deliberately exercise invalid or unsupported conditions. Controlled failure handling is especially important in ML engineering because returning a prediction for invalid inputs can create misleading downstream decisions. In our application, a positive path demonstrates successful RUL inference from valid engine history, while a negative path demonstrates enforcement of the minimum-history requirement by rejecting insufficient input.

### Ideas to Retain 

* Documentation explains capabilities, demonstration exhibits capabilities, and validation establishes whether capabilities behave as intended under tested conditions.

* Progressive disclosure applies to demonstrations as well as documentation.

* Model development and governance, inference and serving, and operational feedback have distinct architectural responsibilities.

* A technically truthful visualization must preserve the meaning and magnitude of the underlying evidence.

* Positive path demonstrations exhibit intended functionality; negative path demonstrations exhibit controlled failure handling. 

* Explicit acceptance criteria and scope boundaries prevent diminishing returns during portfolio development. 

### Knowledge Gaps

* A functionally valid ML application can still contain a scientifically invalid model. 

* Architectural planes have different responsbilities, execution triggers, frequencies, and information boundaries. 

* Data flow, execution flow, and model lifecycle are related but distinct concepts.