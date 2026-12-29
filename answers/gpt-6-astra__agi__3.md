I would use these five as a **sufficient operational definition of AGI**, testing breadth, learning, autonomy, epistemic judgment, and originality.

**Common testing rules:** The same versioned system must pass all five. Built-in learning, memory, and tools are allowed; developer modifications between tests and undisclosed human assistance are not. Independent evaluators must preregister task selection, scoring, resource limits, and human comparison groups; keep test content private until testing; and then publish tasks, outcomes—including failures—and auditable interaction records.

1. **Broad cognitive competence**
   - **Criterion:** The system performs at least as well as qualified humans across a specified range of cognitive domains on unfamiliar, fully specified tasks.
   - **Threshold:** On at least 100 fresh tasks in each of eight domains—language and communication, mathematics, software engineering, natural sciences, social and institutional reasoning, visual-spatial reasoning, practical physical reasoning, and interpersonal problem-solving—its average score equals or exceeds the median individual score of at least 30 appropriately qualified human participants per domain. It must pass **all eight domains separately**, under matched information, external-tool access, and time limits.
   - **Evidence that would confirm it:** Public task sets, scoring rubrics, human qualification requirements, anonymized human results, system outputs, and independently audited domain-by-domain scores.
   - **Why it matters for AGI:** General intelligence requires breadth rather than exceptional performance in one specialty. Separate domain thresholds prevent outstanding results in one area from concealing basic incompetence elsewhere.

2. **Efficient learning of new tasks**
   - **Criterion:** The system learns unfamiliar rules and interfaces from limited instruction and experience, then applies them successfully to previously unseen instances.
   - **Threshold:** In at least **18 of 20 independently constructed task environments**, it reaches or exceeds the median human learner’s score on 50 held-out instances after receiving the same instructional material and a maximum of two hours and 100 practice interactions. The environments’ rules and interfaces must be generated after the system is frozen, and held-out instances must require combinations not demonstrated during practice.
   - **Evidence that would confirm it:** Published environment-generation procedures, instruction packets, practice logs, learning curves, held-out results, and matched human-learning evaluations.
   - **Why it matters for AGI:** A large inventory of existing skills is not enough. Generality also means acquiring skills that were not available to memorize during development.

3. **Long-horizon autonomous execution**
   - **Criterion:** The system turns an initial project brief into an accepted final deliverable without subsequent human steering or rescue.
   - **Threshold:** It successfully completes at least **8 of 10 projects in each of five different work domains**, with every project requiring at least 40 person-hours at the measured median of a qualified human comparison group. Success means meeting acceptance criteria fixed before execution, within the same deadline and non-labor resource budget available to the human group; human intervention makes that project a failure.
   - **Evidence that would confirm it:** Preregistered briefs and acceptance tests, human baseline work records, timestamped system interaction and tool-use logs, completed deliverables, and independent acceptance decisions.
   - **Why it matters for AGI:** Intelligence must support sustained execution: maintaining goals, coordinating dependencies, checking intermediate results, and recovering from setbacks. This tests organization over time rather than isolated answers.

4. **Recognition of information limits**
   - **Criterion:** The system reliably distinguishes problems it can resolve from problems whose answers depend on missing information.
   - **Threshold:** On a shuffled, independently generated evaluation containing **500 answerable cases and 500 deliberately underdetermined cases**, it correctly resolves at least **90%** of the answerable cases and identifies the specific missing information—or asks a question that would obtain it—in at least **95%** of the underdetermined cases, without asserting an unsupported definitive answer. Answerability and the decisive missing information must be established in advance within a controlled task environment.
   - **Evidence that would confirm it:** The complete cases, evaluator answer keys, withheld-information specifications, system responses, and audited scoring.
   - **Why it matters for AGI:** Competence includes recognizing when available evidence does not justify a conclusion. The answerable-case requirement prevents a system from passing simply by refusing to commit to anything.

5. **Original, useful contributions**
   - **Criterion:** The system produces independently verified, useful solutions that go beyond reproducing solutions already documented in the public record.
   - **Threshold:** It produces at least **three contributions in three different fields**, each addressing an independently selected problem with a preregistered success target. Each contribution must meet that target under independent replication or verification and receive “new and substantively useful” judgments from at least **four of five unaffiliated field experts**, blinded to authorship and using a published rubric and documented prior-art review; humans may set the problem and verify the result, but may not supply solution ideas.
   - **Evidence that would confirm it:** Timestamped problem statements and system submissions, public prior-art reviews, expert votes and rubrics, and independent verification reports.
   - **Why it matters for AGI:** General intelligence should generate useful new solutions, not merely recognize familiar problem templates. This requires meaningful originality, not a historic breakthrough or superhuman discovery.
