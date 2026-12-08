## Phase 4.3 — Task Group 0 Active Recall

### Question 1
What is the difference between a development-oriented repository and a portfolio-ready repository? Why should repository cleanup distinguish between automatically generated development residue and intentionally retained experimental or runtime artifacts?

**Best sections to review: 0A–0C — Repository Organization; 0G — Gitignore; 0J — Historical Evidence**

*A development-oriented repository is best described as a repository organized around ongoing work, it's not yet a finished product.*

*A portfolio-ready repository is organized around clear responsibilities and usability; it's in a state where it could be described as a finished product.*

*As for why a repository cleanup distinguishes between automatically generated development residue and intentionally retained experimental or runtime artifacts, we need to classify things according to their responsibility so we don't run the risk of excluding something important to the project.*

### Question 2
What are the respective purposes of .gitignore, git rm --cached, and git rm? Why is adding an already-tracked file to .gitignore insufficient to remove it from version control, and why would removing a committed credential from the current working tree be insufficient to resolve its exposure?

**Best sections to review: 0D — Git File States; 0G–0H — Gitignore and Sensitive Information; 0L — Safe Cleanup Operations**

*.gitignore is a tool for not committing certain types of files to the git repository.*

*git rm --cached removes a specific file from Git's index while preserving its own local copy.*

*git rm removes a file from the git repository without deleting it on the local machine.*

### Question 3
What trade-offs are involved in retaining a fitted model artifact directly in Git rather than using external artifact storage or requiring model regeneration? Why must repository cleanup preserve evidence chains and be followed by software verification?

**Best sections to review: 0I–0J — Artifact Distribution and Historical Evidence; 0M — Post-Cleanup Verification**

*A fitted model artifact in the git repository creates a situation where it's easier to reproduce the application but the repository gets bigger.*

*Historical evidence from any claims we make is an important part of the repository. We need to make sure our repository cleanup removes truly obsolete files while preserving any files that are part of an evidence chain for claims about the project.*

### Ideas to Retain

* Repository polish is about intentional organization and usability, not minimizing the number of files. 

* Adding a file to a `.gitignore` does not automatically remove it from Git's index or commit history. 

* Generated artifacts should be classified according to their responsibilities rather than automatically discarded. 

* Machine-independent configuration and dependency management improve repository portability.

* Repository cleanup must preserve the artifacts and evidence chains required for inference, governance, and reproduction.

* Evevn apparent cosmetic repository changes can introduce functional regressions and should be followed by appropriate verification.