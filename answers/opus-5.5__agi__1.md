# Five Criteria for AGI

**Ground rule for all five:** Evaluations must be run or audited by parties independent of the developer, use tasks created or kept secret until after the system's training cutoff, and publish their protocols.

---

1. **Broad Expert-Level Cognitive Work**
   - **Criterion:** Across nearly all occupations whose work can be done on a computer, the system produces deliverables at least as good as those of experienced professionals, at no greater cost.
   - **Threshold:** The task battery must cover ≥100 distinct occupations (as defined by O*NET) that together account for ≥80% of wages in computer-performable occupations. Tasks are real work products that take professionals 1–20 hours. In ≥90% of those occupations individually (not on average), the system wins or ties in ≥50% of blinded pairwise comparisons against professionals with ≥5 years' experience, graded by other professionals in that field. The total cost of the system's output must not exceed the professional's pay for the same task.
   - **Evidence that would confirm it:** A published evaluation by an independent body, such as a government AI institute or academic consortium, with per-occupation win rates, grading protocols, and cost accounting.
   - **Why it matters for AGI:** Generality means breadth without holes. The per-occupation requirement prevents strong performance in a few fields from masking failure in many others.

2. **Long-Horizon Autonomous Execution**
   - **Criterion:** The system completes large, open-ended projects end to end, with no more human involvement than a client gives a hired contractor.
   - **Threshold:** The system succeeds on ≥80% of a battery of ≥50 projects spanning ≥5 domains (e.g., software, research analysis, technical writing, business operations, design). Each project must take a skilled human ≥160 hours (one work-month). Human input is limited to an initial brief plus answers to at most 5 clarifying questions. Success means blinded expert reviewers accept the deliverable as meeting the specification.
   - **Evidence that would confirm it:** Published results from time-horizon evaluations (in the style of METR), with full project logs showing the extent of human intervention.
   - **Why it matters for AGI:** Sustaining coherent, goal-directed work over weeks requires abilities that short tasks don't test: planning, tracking state, noticing mistakes, and recovering from them.

3. **Efficient, Durable Learning of New Skills**
   - **Criterion:** Given a domain absent from its training data, the system reaches competence from the same materials and practice a human learner gets, and retains that skill without retraining by its developers.
   - **Threshold:** The battery consists of ≥20 newly created domains, such as an invented game, a constructed language with a grammar and dictionary, an unreleased software system with documentation, or a novel formal system. In ≥18 of the 20, the system must match the top quartile of a sample of capable adult learners who receive identical materials and equal or greater amounts of practice (examples, attempts, feedback). It must also retain ≥90% of that performance when retested 30 days later, after doing unrelated work in between. Automatic self-updating is allowed; manual retraining by developers is not.
   - **Evidence that would confirm it:** A published study with matched human-learner baselines, where test domains were constructed and kept secret until evaluation.
   - **Why it matters for AGI:** A general intelligence must be able to acquire skills, not just possess them. Retention ensures that learning accumulates rather than resetting.

4. **Original Discovery Across Fields**
   - **Criterion:** The system independently generates new knowledge that experts recognize as significant, in multiple disciplines.
   - **Threshold:** The system produces ≥10 results across ≥3 disciplines, including at least one in mathematics or theoretical computer science and at least one in an empirical science. Each result must meet one of two bars:
     - it resolves a problem publicly posed and open for ≥5 years despite documented expert attempts, or
     - it is accepted at a top-5 venue in its field. If venue policy bars AI authorship, a blinded panel of ≥3 field experts may instead judge that it meets that venue's acceptance bar.

     The hypothesis, method, and analysis must originate from the system. Documented human contribution is limited to logistics, such as executing lab steps as instructed, formatting, and submission.
   - **Evidence that would confirm it:** Publications or expert-panel reports, formal proof verification (e.g., in Lean) where applicable, independent replication, and contribution statements.
   - **Why it matters for AGI:** Extending the frontier of knowledge is a hallmark of human general intelligence. This criterion separates genuine generalization from skilled recombination of known material.

5. **Physical-World Competence**
   - **Criterion:** Controlling a general-purpose robot, the system performs everyday manual tasks in real environments it has never encountered.
   - **Threshold:** Testing covers ≥20 previously unseen homes and workplaces, with no prior mapping of the sites. The system must complete ≥80% of ≥100 tasks randomly sampled from a standard list, such as making coffee with whatever equipment is present, cooking a simple meal from available ingredients, washing and folding laundry, assembling flat-pack furniture, or replacing a faucet cartridge. Additional conditions:
     - no teleoperation or remote human help;
     - no property damage;
     - completion within 3× the median time of a competent adult;
     - one robot platform used for all tasks, with no task-specific hardware swaps.
   - **Evidence that would confirm it:** Independently run trials with third-party observers and unedited video of every attempt, including failures.
   - **Why it matters for AGI:** Human intelligence includes perceiving and acting in messy, unstructured physical settings. Tasks are chosen to be within the reach of commodity hardware, so this tests the control intelligence rather than the motors.

---

**Deliberately excluded:**
- **Consciousness and "understanding,"** because they are unobservable.
- **Economy-wide adoption,** because it lags capability for reasons of regulation, cost of integration, and trust that say nothing about the system itself.
