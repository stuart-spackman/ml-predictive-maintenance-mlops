## Phase 4.2 — Task Group 2 Active Recall

### Question 1
What does an end-to-end application demonstration establish that an isolated notebook prediction does not, and why does a successful end-to-end prediction still not independently establish predictive quality?

**Best sections to review: 2A — Demonstrating an End-to-End System; 2B — Demonstration Inputs vs. Evaluation Inputs; 2H — Functional vs. Predictive Correctness**

*An end-to-end application demonstration establishes that integration boundaries between multiple system components are functioning properly, which is not something that an isolated notebook prediction does. Displaying end-to-end behavior can entail demonstrating integrated system behavior, execution across an HTTP boundary, application-managed input preparation, and things such as validation, serialization, serving, and telemetry.*

*As for why a successful end-to-end prediction still does not independently establish predictive quality, a system can be functioning without any errors and still be scientifically wrong. Successfully getting an end-to-end prediction only means the system returned a numerical value without issue, this process exists independently of a model being set up to deliver accurate predictions and having passed evaluation. You can have successful demonstration inputs while having unsuccessful evaluation inputs.*

### Question 2
What are the respective responsibilities of frontend preflight validation, API schema validation, and domain inference validation? Why must the backend remain authoritative even when the Streamlit interface already prevents invalid inputs?

**Best sections to review: 2I–2K — Negative-Path Demonstration, Frontend Preflight vs. Backend Authority, and Controlled Failure Handling**

*Frontend preflight validation is responsible for making sure no data enters the pipeline that is structurally invalid or semantically invalid, depending on which part of the preflight system is enforcing the input contract requirement. First the system checks for schematic validity, then it checks for semantic validity. This part of the system is responsible for preventing obvious user mistakes and providing immediate feedback.*

*API schema validation is responsible for enforcing the HTTP request structure and supported types.*

*Domain inference validation is responsible for enforcing the actual ML prediction contract.*

*Ass for why the backend must remain authoritative even when the Streamlit interface already prevents invalid inputs, the Streamlit interfact cannot be our only line of defense. There are errors that can occur further down the pipeline and its important to also have mechanisms in place in the backend to make sure no invalid predictions are served to a client.*

### Question 3
What telemetry should we expect from a successful prediction request, a domain-level rejected prediction request, and an invalid input blocked entirely by Streamlit? Why might successful inference accompanied by missing telemetry represent a different system failure from unsuccessful inference?

**Best sections to review: 2J — Frontend Preflight vs. Backend Authority; 2L — Inspect the Generated Telemetry**

*The telemetry we should expect from a successful prediction request is the corresponding service and prediction telemetry.*

*The telemetry we should expect from a domain-level rejected prediction request is the service telemetry but no successful prediction event.*

*The telemtry we should expect from an invalid input blocked entirely by Streamlit is nothing, as an invalid input blocked by Streamlit may never generate an HTTP request, resulting in no backend event.*

*As for why a successful inference accompanied by missing telemetry represents a different system failure from an unsuccessul inference, the telemetry system exists independently of the inference system. Just because one is failing doesn't mean the other is also failing. It's possible to have a working prediction pipeline with a broken telemetry system.*

### Ideas to Retain 

* End-to-end demonstrations exercise integration boundaries rather than isolated component functionality.

* Demonstration inputs exhibit system behavior; evaluation inputs provide evidence of predictive performance.

* Multiple historical observations can provide supporting information for a single prediction event. 

* Frontent validation improves user experience, but backend domain validation must remain authoritative.

* Rejecting invalid inputs can represent successful system behavior rather than a software failure. 

* Functional correctness, predictive quality, and observability are distinct system properties requiring different evidence.

### Knowledge Gaps

* An end-to-end demonstration establishes correct integration behavior under exercised conditions, not a comprehensive integration correctness. 

* Frontend validation cannot guarantee backend input validity because other clients can bypass the frontend entirely.

* A request can satisfy the API schema while vilolating the domain inference contract. 

* Failure isolation prevents a subsystem failure from unnecessarily propagating into other system capabilities.