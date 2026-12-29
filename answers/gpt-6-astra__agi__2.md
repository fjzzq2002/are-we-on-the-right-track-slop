I would use a **sufficient, capability-based bar: all five must be demonstrated by the same identified system**.

Shared measurement rules: the system’s architecture, tool access, and learning procedure are fixed before testing; learning is allowed, but task-specific developer modifications are not. Evaluations are independently administered and preregistered, using confidential test material, with protocols, results, outputs, and observable action records published afterward. Human comparisons use matched information, non-AI tools, and deadlines.

1. **Broad professional competence**
   - **Criterion:** The system performs established intellectual work at least as successfully as a typical experienced practitioner across a broad range of fields.
   - **Threshold:** On 100 independently authored tasks in **each of eight fields**—writing/editing, mathematics, software development, natural science, medicine, law, business operations, and visual–spatial reasoning—it passes at least **80 tasks** and matches or exceeds the median pass count of **30 humans with at least three years of relevant professional experience**. Task selection and pass conditions are specified before testing; strength in one field cannot compensate for failure in another.
   - **Evidence that would confirm it:** Published task sets, scoring rubrics, human-comparison data, system outputs, and independently audited scores for every field.
   - **Why it matters for AGI:** General intelligence must cover substantially different kinds of intellectual work, rather than excel within one specialty. This criterion measures breadth on tasks whose methods and success conditions are already established.

2. **Efficient acquisition of unfamiliar skills**
   - **Criterion:** The system learns unfamiliar rules, representations, and procedures from limited instruction and feedback, then applies them to unseen cases.
   - **Threshold:** Evaluators construct **20 new environments after the system is fixed**, four each involving invented formal systems, unfamiliar tool interfaces, novel games, diagnostic procedures, and artificial communication conventions. In at least **18 of 20**, the system achieves **80% accuracy or better** on 50 held-out tasks and matches or exceeds the median of 30 human novices, after no more than **eight hours and 100 instructional examples or practice interactions**; humans receive the same limits.
   - **Evidence that would confirm it:** Timestamped environment designs, complete instructional and interaction records, held-out test results, and human learning curves.
   - **Why it matters for AGI:** A sufficiently large collection of existing competencies is not enough. General intelligence should acquire skills that its developers did not specifically build or train it to perform.

3. **Sustained autonomous execution**
   - **Criterion:** The system independently turns high-level assignments into completed, externally usable deliverables over substantial, multistage projects.
   - **Threshold:** It undertakes **30 projects across six of the eight fields above**, five per field, and passes preregistered acceptance tests on **at least four projects in every field**. Each project is calibrated through five human comparison runs whose median effort is **40–160 work-hours**; the system receives the same deadline and external spending cap, with its compute budget separately disclosed. After the initial brief, no human may plan, perform, repair, or redirect its assigned work; only stakeholder responses explicitly permitted by the protocol are allowed.
   - **Evidence that would confirm it:** Project briefs, human baselines, complete action and human-contact records, spending records, delivered artifacts, and independent acceptance-test results.
   - **Why it matters for AGI:** Solving isolated questions differs from coordinating many dependent decisions and checking whether the overall objective was achieved. This measures sustained agency rather than short-task competence.

4. **Robustness under changed conditions**
   - **Criterion:** The system preserves its competence when familiar tasks are presented differently or encounter recoverable disruptions.
   - **Threshold:** Evaluators administer **100 matched task pairs for each of four perturbation classes**: paraphrased instructions, changed data formats, irrelevant information, and recoverable tool failures. Each class spans all eight fields from criterion 1 and requires no new domain knowledge. In **every class**, the perturbed-task pass rate must be at least **95% of the clean-task pass rate** and at least the median pass rate of 30 matched human practitioners facing the same perturbations.
   - **Evidence that would confirm it:** Public paired tasks, documented perturbations, tool-interruption records, and independently scored clean-versus-perturbed results.
   - **Why it matters for AGI:** Competence should not depend on a narrow presentation template or perfectly functioning surroundings. Unlike criterion 2, this tests resilient use of existing skills, not acquisition of new ones.

5. **Validated original contributions**
   - **Criterion:** The system produces original findings, designs, or methods that withstand independent checks of novelty, substance, and correctness.
   - **Threshold:** Within **12 months**, it produces **three qualifying contributions in three different fields** from criterion 1, without humans supplying the proposed solutions. Each contribution must pass a published prior-art review, receive affirmative judgments of both originality and substantive value from **at least four of five independent specialists** under a preregistered rubric, and have its central claim pass an independently executed, preregistered validation test or formal verification.
   - **Evidence that would confirm it:** Timestamped development records, disclosed human involvement, prior-art searches, specialist assessments, public artifacts or publications, and independent validation reports.
   - **Why it matters for AGI:** This tests whether the system can extend available knowledge or methods—not just succeed where evaluators already possess an answer key. The requirement is credible original work, not a historic breakthrough.
