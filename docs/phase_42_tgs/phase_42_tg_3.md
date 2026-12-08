## Phase 4.2 — Task Group 3 Active Recall

### Question 1
What is the distinction between a successful demonstration and demonstration readiness, and why should different system capabilities be demonstrated using different forms of evidence?

**Best sections to review: 3A–3C — Demonstration Readiness, Portfolio Tour, and Evidence Formats**

*A successful demonstration is confined to a single instance of showing a system is working properly, it doesn't necessarily show that repeated demonstrations always result in signs that the system is working properly.*

*Demonstration readiness is readiness, on the other hand, requires both technical execution and preparation for communicating that execution.*

*As for why different system capabilities should be demonstrated using different forms of evidence, different parts of the system require different forms of evidence for showing their properties, or at least lend themselves to different forms of evidence to best show their properties. Some forms of evidence aren't compatible with certain parts of the system.*

### Question 2
What is the difference between runtime drift monitoring and controlled drift-detector validation? Why can an insufficient-data result be a successful demonstration of monitoring behavior, and why should we avoid manufacturing observations merely to obtain a stable result?

**Best sections to review: 3F–3G — Runtime Monitoring and Controlled Drift Detection**

*Runtime drift monitoring is the process of making sure the shape of the distributions across the inputs are sufficiently matched to the shapes that were observed during training. Drift can be a sign of a new operating regime or a broken sensor, among other things.*

*Controlled drift-detector validation is when you deliberately introduce data that is meant to cause a drift alarm to make sure the drift detection system is functioning properly.*

*As for why an insufficient data result can be a successful demonstration of monitoring behavior, monitoring systems need to account for what good behavior and bad behavior looks like. An insufficient data result can be a sign that the system is properly enforcing the input contract.*

*We should avoid manufacturing observations merely to obtain a stable result because it could mask an actual issue that would prevent the system from serving valid and/or accurate predictions.*

### Question 3
Why can a decision system demonstrate correct behavior by preventing an action? How does this principle apply to both our inference validation and evidence-driven retraining workflows?

**Best sections to review: 3H — Delayed-Label Performance and Retraining**

*A decision system can demonstrate correct behavior by preventing an action because it can show proper enforcement of a contract.*

*This applies to inference validation by showing that invalid values (e.g., a negative valued RUL) are not sent back to the user.*

*This applies to evidence-driven retraining workflows by failing-closed when the input distribution causes an alarm that's a sign of the system losing its ability to serve valid predictions.*