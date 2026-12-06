## Phase 4.1 — Task Group 2 Active Recall

### Question 1
Why should the final README compare the frozen Random Forest benchmark against the fixed Extra Trees challenger rather than simply selecting the lowest Extra Trees RMSE observed throughout experimentation, and what evaluation properties must match for that comparison to be defensible?

**Best sections to review: 2B–2G — Experimental Progression, Tuning vs. Fixed Recipes, Comparable Evaluation, and Pooled OOF RMSE**

*The final README should compare the frozen Random Forest benchmark against the fixed Extra Trees challenger rather than simply selecting the lowest Extra Trees RMSE observed thoughout experimentation because there's a documentation rule we need to follow: Compare equivalent experimental quantities that answer the same evaluation question. The goal is not to find the most impressive number. The goal is to present the most defensible comparison, and there's a lot more than just a number that goes into that.*

*As for what evaluation properties must match for that comparison to be defensible, there are as many as 10 (dataset, target definition, evaluation population, etc.). The most significant one is likely metric aggregation, which uses pooled out-of-fold-RMSE as the expected condition for defensible comparison.*

The fixed Extra Trees challenger should be compared against the frozen Random Forest benchmark because the nested tuning result evaluates a hyperparameter selection procedure rather than one specific model recipe. A defensible fixed-recipe comparison requires compatible evaluation populations, target definitions, engine-grouped splits, temporal constraints, and metric aggregation. We should report the result that answers the intended experimental question rather than cherry-pick the lowest observed RMSE.

### Question 2
How do we calculate absolute and relative RMSE improvement, why is it more accurate to describe our result as approximately 0.96% lower RMSE rather than 0.96% greater accuracy, and what additional claims about the improvement would require further evidence?

**Best sections to review: 2H–2K — Challenger Improvement, Metric Interpretation, and Supporting Metrics; 2S–2T — Results Documentation**

*We calculate absolute and relative RMSE improvement by subtracting the challenger RMSE from the incumbent RMSE. We calculate relative RMSE as a percentage based around how much the RMSE went up from incumbent to challenger.*

*As for why it is more accurate to describe our result as approximately 0.96% lower RMSE rather than 0.96% greater accuracy, it's because the RMSE went down moving from incumbent measurement to challenger measurement, which is a good thing.*

*As for what additional claims about the the improvement would require further evidence, we would need to conduct additional testing to show that the RMSE improvement is statistically significant. RMSE is an error metric, not an accuracy percentage. Unless we performed an uncertainty analysis, we should not claim that the change in RMSE is statistically significant,i.e., not likely to be due to random chance.*

Absolute RMSE improvement is calculated by subtracting the challenger RMSE from the incumbent RMSE. Relative improvement divides that reduction by the incumbent RMSE and multiplies by 100. Our historical results indicate approximately 0.96% lower RMSE, which is relative reduction in prediction error rather than an increase in an accuracy percentage. Claims of statistical significance, practical significance, or improved production performance would require additional evidence.

### Question 3
What are the four distinct model states we need to verify before documenting the model lifecycle, what kind of evidence supports each state, and how could Extra Trees be the MLflow champion while Random Forest remains the model actually serving predictions through FastAPI?

**Best sections to review: 2A — Four Model States, 2M–2Q — Registry, Artifact, Deployment, and Runtime Verification**

*The four distinct model states we need to verify before documenting the model lifecycle along with the evidence that supports them are:*

* Experimental state -> Which model demonstrated stronger predictive performance under controlled evaluation.

Evidence: grouped CV results, OOF predictions, experiment reports

* Registry state -> Which model versions are registered, validated, or assigned the champion alias? 

Evidence: MLflow registry, version metadata, promotion records

* Deployment state -> Has an approved model actually been selected for serving through a deployment cutover? 

Evidence: deployment configuration, serving-loader implementation

* Runtime serving state -> Which fitted artifact did the running inference application actually load? 

Evidence: loaded estimator, verified artifact identity, runtime metadata

*As for how Extra Trees could be the MLflow champion while Random Forest remains the model actually serving predictions through FastAPI, changing the MLflow champion only requires a simply pointer switch while changing the model actually serving predictions throught FastAPI requires a change to which model gets loaded by the inference pipeline. The two processes are independent of each other.*

Experimental state describes comparative model performance, registry state describes model registration and approval, deployment state describes the intended serving configuration, and runtime state describes the artifact actually loaded and used for inference. Extra Treees could hold the MLflow champion alias while FastAPI continues serving Random Forest because the current inference loader uses a separate frozen artifact path rather than automatically resolving the registry alias.

### Ideas to Retain

* An evidence path must support the specific type of claim being made.

* The performance of a tuning procedure is not necessarily the performance of the final fixed model recipe.

* Pooled OOF RMSE and mean fold RMSE are different aggregation methods and should not be treated as interchangeable. 

* A modest, methodologically defensible improvement is more valuable than an impressive but cherry-picked result.

* A 0.96% reduction in RMSE is not the same as a 0.96% increase in accuracy. 

* Statistical significance, experimental superiority, production suitability, and actual deployment are separate claims. 

* Supporting metrics should not silently replace a precommitted primary selection metric. 

* Registry state, deployment configuration, and actual runtime serving identity require independent verification.

### More Ideas to Retain 

* Nested CV evaluates a model selection procedure; fixed-recipe CV evaluates a particular estimator configuration.

* Using the same metrics does not make two experiments comparable if their evaluation populations or data boundaries differ.

* Absolute improvement is the reduction itself; relative improvement expresses that reduction as a proportion of the original benchmark. 

* Statistical significance, practical significance, and production improvement are three different claims. 

* Pooled OOF RMSE is not interchangeable with mean fold RMSE.

* Experimental state, registry state, deployment state, and runtime state each require their own evidence.

* The serving-loader implementation determines the relationship between the model registry and the running inference system.