## Ground rules for all five

- **One system:** The same AI system must meet all five criteria.
- **Independent testing:** The evaluator must be independent of the developer.
- **Held-out tasks:** Test tasks are created after the system's training cutoff.
- **Human-comparable cost:** Total cost per task must not exceed what it would cost to hire the comparable human.

---

1. **Broad professional competence**
   - **Criterion:** Across a representative sample of computer-based work from the whole economy, the AI's output is as good as that of experienced professionals.
   - **Threshold:** The test covers at least 1,000 held-out tasks drawn from at least 200 occupations, spanning every major occupational group that involves substantial computer-based work. Each task should take a professional 2–10 hours. Blinded expert graders compare the AI's output against work by professionals with 5+ years of experience. The AI must be rated "as good or better" in at least 50% of comparisons overall and at least 40% in every occupational group.
   - **Evidence that would confirm it:** A published evaluation from an independent body, such as a government AI institute or academic consortium, with the task list, grading protocol, and per-occupation results released.
   - **Why it matters for AGI:** "General" means competence that isn't confined to a few strong domains like coding or math. It has to extend to law, medicine, finance, design, writing, analysis, and the rest of cognitive work.

2. **Long-horizon autonomous execution**
   - **Criterion:** The AI can carry a month-long project from brief to finished deliverable without humans doing any of the work.
   - **Threshold:** The test uses at least 100 diverse held-out projects that take skilled professionals a median of about 160 working hours. The AI must deliver a result meeting pre-specified acceptance criteria in at least 60% of projects. Each project gets no more than 2 hours of total human interaction, limited to the kind of clarification a client would give a contractor. Each project must finish within one calendar month.
   - **Evidence that would confirm it:** Published evaluation reports with full interaction logs showing human involvement was limited to clarification, plus blinded acceptance judgments.
   - **Why it matters for AGI:** Real work requires sustained planning, staying on goal, noticing and recovering from errors, and managing complexity over weeks. Competence on short tasks does not automatically add up to this.

3. **Human-like learning of new skills**
   - **Criterion:** Faced with a skill it has never encountered, the AI learns it from about the same instruction and practice a human gets, and keeps it.
   - **Threshold:** The test uses at least 20 domains invented after the training cutoff, such as a constructed language, a new board game, unfamiliar proprietary software, or a fictional regulatory code. The AI and a cohort of at least 30 adults receive identical materials and an equivalent practice budget.
     - **Learning:** The AI must match or beat the human median in at least 80% of domains.
     - **Retention:** Retested 30 days later, after learning other domains, the AI must retain at least 90% of its score. The original materials cannot be re-supplied, and developers cannot retrain the system in between.
   - **Evidence that would confirm it:** A pre-registered study with the human comparison cohort, published materials and practice budgets, and documentation that the learning happened within the deployed system.
   - **Why it matters for AGI:** General intelligence is the ability to acquire new competence efficiently, not just a large stock of pre-trained skills. Humans constantly learn new jobs, tools, and rules on the fly.

4. **Physical-world competence**
   - **Criterion:** Controlling commercially available robot hardware, the AI can perform everyday physical tasks in real environments it has never seen.
   - **Threshold:** The test uses a pre-registered battery of at least 100 tasks across at least 30 unfamiliar homes and workplaces. Examples include making coffee in a strange kitchen, folding laundry, assembling flat-pack furniture, restocking shelves, and simple repairs.
     - **Hardware feasibility:** To test the intelligence rather than the body, the battery only counts tasks that human operators remotely controlling the same robot could complete.
     - **Success bar:** The AI must succeed on at least 80% of those tasks, with zero teleoperation, within 3× the human operators' median time, and with no serious safety incidents.
   - **Evidence that would confirm it:** Independent trials with continuous video, published site and task lists, and audits confirming no remote human control.
   - **Why it matters for AGI:** A system that only works through text and screens is not general. Perceiving, planning, and acting in real time in messy, unstructured environments is a core part of what human intelligence does.

5. **No easy-for-humans blind spots**
   - **Criterion:** Determined outsiders cannot find digital tasks that ordinary adults reliably solve but the AI reliably fails.
   - **Threshold:** A public bounty of at least $1M stays open for 12 months, and no valid submission is found.
     - **What a valid submission is:** A task type with at least 50 instances that can be delivered through text, image, audio, video, or computer use.
     - **Human bar:** Each instance must be solved by at least 80% of a sample of 100+ untrained adults within 15 minutes.
     - **AI bar:** The AI's success rate on the task type is 50% or lower.
   - **Evidence that would confirm it:** Published bounty rules, a log of all submissions, and independent adjudication of each claimed failure.
   - **Why it matters for AGI:** AI capability tends to be uneven, superhuman in some areas yet failing at things any adult finds trivial. This criterion catches gaps the other four benchmarks didn't anticipate, since a mind with glaring holes isn't general.
