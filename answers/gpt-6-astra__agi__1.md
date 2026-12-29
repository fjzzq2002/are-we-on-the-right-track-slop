I would use a **sufficient operational definition**: if one system meets all five criteria below, I would call it AGI.

**Shared testing rules:** Independent evaluators must preregister task selection, scoring, resource limits, and human-comparison protocols, then publish the tasks, results, and auditable execution records. All five tests must use the same registered starting system; self-directed learning is allowed, but task-specific developer modifications and concealed human assistance are not.

1. **Broad human-level competence**
   - **Criterion:** The system must match competent human practitioners across a fixed range of substantially different intellectual fields.
   - **Threshold:** On **100 previously unreleased tasks in each of 10 fields**, its aggregate score must equal or exceed the median score of **30 practitioners with at least three years of relevant professional experience**, separately in every field. The fields are writing/editing, mathematics, physics, software engineering, data analysis, clinical reasoning, legal analysis, accounting, mechanical engineering, and business operations; comparisons use matched deadlines, information, and non-AI tools.
   - **Evidence that would confirm it:** Public task sets, scoring rubrics, anonymized practitioner qualifications and scores, system outputs, and independent evaluation reports.
   - **Why it matters for AGI:** Generality requires competence across different kinds of work—not exceptional performance in one specialty that compensates for major weaknesses elsewhere.

2. **Efficient acquisition of new skills**
   - **Criterion:** The system must learn unfamiliar skills from limited instruction and experience, rather than requiring developers to build a new specialist for each one.
   - **Threshold:** Evaluators create **20 new environments after the system is registered**: five artificial languages, five strategy games, five software interfaces, and five simulated machines. Given at most **20 demonstrations and 100 feedback-bearing practice attempts per environment**, the system must succeed on at least **80 of 100 held-out test cases** and match or exceed the median of **30 human learners given the same exposure**, in at least **18 environments**.
   - **Evidence that would confirm it:** Timestamped environment designs, complete instruction and practice histories, held-out test results, and matched human-learning results.
   - **Why it matters for AGI:** Existing competence measures what the system already has; this measures whether it can acquire capabilities when the relevant rules and interfaces are genuinely unfamiliar.

3. **Sustained autonomous execution**
   - **Criterion:** The system must independently complete substantial, multistep projects from an initial brief through a verified final deliverable.
   - **Threshold:** It must complete **40 of 50 projects**, including at least **7 of 10** in each of five areas: software delivery, data analysis, engineering design, business planning, and curriculum development. Each project must require a median of **40–80 working hours** from five qualified human controls, and the system must finish within **14 calendar days**, satisfy preregistered acceptance tests, and receive **no human prompting, corrections, or execution assistance after the initial brief**.
   - **Evidence that would confirm it:** Published briefs, human time measurements, timestamped action logs, deliverables, intervention records, and independent acceptance-test results.
   - **Why it matters for AGI:** Answering individual questions is different from maintaining a goal, organizing dependencies, and carrying work through to completion without a human acting as the executive.

4. **Robustness under changed conditions**
   - **Criterion:** The system must retain demonstrated capabilities when familiar tasks appear under unfamiliar but still solvable operating conditions.
   - **Threshold:** On **1,000 paired tests**, evenly divided among unfamiliar formats, irrelevant distractors, changed contextual details, and recoverable tool failures, success must be at least **90% on the original versions and 85% on the changed versions**, with a decline of **no more than five percentage points in each category**. No additional demonstrations or developer modifications are permitted between versions; each version is tested from a fresh copy of the registered system.
   - **Evidence that would confirm it:** Public original/modified task pairs, documentation that the modifications preserve solvability, execution logs, and category-by-category success rates.
   - **Why it matters for AGI:** Learning a new skill and reliably applying an existing skill are different capabilities. This criterion rules out competence that depends on familiar presentation, clean inputs, or unusually accommodating tools.

5. **Validated original contribution**
   - **Criterion:** The system must generate useful, field-new results rather than only reproduce or recombine answers whose value is already established.
   - **Threshold:** It must produce **three contributions in three different fields**. Each must achieve at least a **10% improvement over an independently selected, publicly archived state-of-the-art baseline** on a preregistered field-standard metric while satisfying the same constraints; receive a novelty finding from at least **four of five independent expert reviewers** blinded to authorship; and have its claimed improvement reproduced by **two independent organizations** without substantive corrections to the proposed solution.
   - **Evidence that would confirm it:** Complete research or design records, archived baselines, preregistered metrics and constraints, published reviewer votes and prior-art reviews, and independent replication reports.
   - **Why it matters for AGI:** This tests whether the system can extend what is known or achievable—not merely perform well on tasks with established solutions. It demands useful invention, not consciousness or an unverifiable claim of “understanding.”
