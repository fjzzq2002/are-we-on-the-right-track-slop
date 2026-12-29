## Ground rules I'm committing to

All five must be met by **one system** — the same deployed artifact or a single model family with shared weights, no per-task retraining or task-specific scaffolding built by humans for the evaluation — and within a rolling 24-month window. A portfolio of narrow systems that collectively tick the boxes does not count. I deliberately include one deployment/economic criterion, because lab demos are the easiest thing in the world to game.

---

1. **Novel-skill acquisition at human data efficiency**
   - **Criterion:** The system learns unfamiliar skills — across symbolic, linguistic, software, game, and physical domains — from the same instructions and the same or less practice given to human controls, and reaches at least median human performance.
   - **Threshold:** On a battery of ≥100 tasks constructed *after* the system's training cutoff by independent evaluators who did not share them in advance — including ≥20 real-robot manipulation tasks in environments and object sets the system has never encountered, a constructed language, a novel board/video game, and a novel software tool with only its own documentation — the system matches or exceeds the median of ≥20 skilled adults given identical instructions and equal-or-fewer practice trials and wall-clock time, with no fine-tuning, hints, or human-written task decomposition, and with ≥90% of tasks cleared at that bar (not just the mean).
   - **Evidence that would confirm it:** A pre-registered protocol, human control-group data, full interaction logs and robot video, and successful replication by a second independent lab on a freshly generated task set.
   - **Why it matters for AGI:** Generality is the ability to become competent at things that were not in the training set; matching human *sample efficiency* is what distinguishes acquiring a skill from retrieving one.

2. **Month-scale autonomous project completion**
   - **Criterion:** The system takes real projects from goal to delivered outcome over weeks, recovering from its own errors without being re-steered.
   - **Threshold:** ≥50 distinct projects whose human-expert baseline is ≥1 month of full-time work (e.g., ship and operate a non-trivial software product, run an experimental study start to finish, carry a legal matter through filing, stand up a functioning business process), with a completion-and-acceptance rate at least equal to matched human professionals and ≥70% in absolute terms, where human involvement is limited to stating the goal, legally required sign-offs, and physical acts the system cannot perform — fewer than one clarifying or corrective human intervention per 40 hours of system work, and zero human-authored subtask breakdowns.
   - **Evidence that would confirm it:** Third-party audited deployment records, intervention logs timestamped and verified, and confirmation from the project counterparties/clients against their own acceptance criteria.
   - **Why it matters for AGI:** Coherent goal pursuit over long horizons, with self-correction and no human holding the thread, is the difference between a tool and an agent — and it is where nearly all economic and scientific value actually lives.

3. **No easy holes (graceful, not jagged, degradation)**
   - **Criterion:** There exists no simply-describable class of tasks that ordinary adults do easily and the system fails.
   - **Threshold:** After a ≥6-month open bounty program against **frozen weights**, with ≥1,000 logged person-hours from ≥50 independent red-teamers (experts and non-experts) and meaningful cash prizes, no one produces a *reproducible failure class* — defined as a task type describable in two sentences on which ≥90% of ordinary adults succeed and the system succeeds <50% of the time. Additionally: on perturbed variants of benchmarks it already passes (renamed entities, altered numbers, rotated or recolored images, shuffled options, injected irrelevant context, long-context placement shifts), accuracy drops ≤3 percentage points, and paraphrase-consistency on factual questions is ≥95%.
   - **Evidence that would confirm it:** The public bounty registry including all unresolved submissions, published perturbation-suite results with per-item data, and confirmation that weights were unmodified during the window.
   - **Why it matters for AGI:** Human competence is uneven but has no cliffs of this kind; a system that is expert-level in twenty domains yet reliably trips on something a child handles is a collection of patterns, not a general intelligence.

4. **Broad, demonstrated economic substitution**
   - **Criterion:** The system actually performs, in the field and at competitive cost, the core work of a large fraction of the occupational spectrum — including physical work.
   - **Threshold:** Both prongs: (a) a task-level audit against an occupational taxonomy (O\*NET or equivalent) shows the system performing, at or above median-incumbent quality and at lower total cost, the core tasks of occupations accounting for ≥50% of paid working hours in a developed economy, with ≥20% of that coverage coming from occupations requiring physical presence or manipulation; and (b) independent economic analysis attributes primarily to AI substitution a ≥25% decline in employment, hours, or real wages in ≥25 distinct 3-digit occupational categories, sustained ≥3 years.
   - **Evidence that would confirm it:** Government labor statistics, firm-level deployment disclosures, published audits of task coverage with cost data, and peer-reviewed or central-bank economic studies isolating the AI channel.
   - **Why it matters for AGI:** Breadth claimed on benchmarks is cheap; breadth that survives contact with messy, adversarial, liability-bearing reality across half the economy is the hardest-to-fake evidence of general competence.

5. **Independently validated original contributions**
   - **Criterion:** The system originates new knowledge or artifacts that the relevant expert community judges significant, with provenance showing the system did the originating.
   - **Threshold:** Within 12 months, ≥10 contributions spanning ≥3 distinct fields, each satisfying all of: (a) logged provenance showing the system selected the problem, generated the approach, and produced the result, with human roles confined to goal-setting, physical execution, and compliance; (b) independent replication or formal verification by an unaffiliated group; and (c) a recognition marker — acceptance at a top venue with AI authorship disclosed, resolution of a previously open named problem, a granted and licensed patent, or substantive build-on citations from ≥3 independent groups.
   - **Evidence that would confirm it:** Publication and replication records, verification artifacts (e.g., machine-checked proofs, re-run experiments), patent filings, and expert-community statements or survey results on significance.
   - **Why it matters for AGI:** At the research frontier there is no answer in the corpus to interpolate, so sustained, cross-field, externally credited contribution is the clearest public signal of generating rather than recombining.

---

**What I'm deliberately leaving out:** consciousness, "true understanding," self-reports about inner life, resemblance to brains, and any requirement of superhuman performance. I'm also not requiring that the system be a single monolithic neural network — only that it be one system that isn't re-engineered per task. And I'm accepting that criterion 4 lags capability by years; I think that cost is worth paying, because a definition of AGI that can be satisfied entirely by evaluations the developer influences isn't a definition, it's a marketing opportunity.
