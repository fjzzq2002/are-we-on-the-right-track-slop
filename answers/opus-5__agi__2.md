# Five criteria for calling it AGI

**Binding clause before the list:** all five must be satisfied by *one* system — the same model weights and scaffold, within a 12-month window, with no per-criterion retraining or hand-tuning. Otherwise "AGI" just means a portfolio of narrow systems stitched together by a press release.

---

1. **Generality under novelty**
   - **Criterion:** A single frozen system, with no task-specific fine-tuning, hints, or human intervention, matches skilled-human performance across a large battery of tasks that were authored *after* the system was frozen and kept private until scoring.
   - **Threshold:** ≥1,000 tasks spanning ≥25 distinct domains and ≥4 input/output modalities (text, images, audio, video, interactive software/tool use); the system must score at or above the median paid human expert in ≥90% of domains, and must never fall below the 25th percentile of the human cohort in *any* domain, under equal time and tool budgets.
   - **Evidence that would confirm it:** A pre-registered protocol run by an independent evaluation consortium (academics plus at least one party with no commercial stake), publishing per-domain human baselines, task-authoring dates, and the full score distribution — not just aggregate means.
   - **Why it matters for AGI:** Generality means competence that transfers to problems nobody prepared the system for; post-freeze authorship plus a floor on worst-domain performance is the only way to distinguish that from very broad memorization.

2. **Human-rate acquisition of genuinely new skills**
   - **Criterion:** Starting from zero exposure, the system learns brand-new skills from the same quantity of instruction and practice a human novice receives, reaching comparable competence, and retains them.
   - **Threshold:** Across ≥10 skills that did not exist publicly before the freeze date (e.g., a newly invented strategy game, an undocumented bespoke software tool, a constructed language with no corpus, operation of a one-off laboratory instrument), the system reaches the competence of a matched human cohort given an *identical* curriculum and an interaction budget no larger than the humans' in ≥8 of 10 cases, and passes a retest ≥30 days later after intervening unrelated work, with no re-exposure to training materials.
   - **Evidence that would confirm it:** Pre-registered learning trials with matched human control groups, published interaction logs proving the budget cap, and retention retest scores.
   - **Why it matters for AGI:** What makes humans general is not the breadth of what we already know but the efficiency with which we pick up what we don't; a system that needs a million examples for what a person learns in an afternoon is a different kind of thing.

3. **Long-horizon autonomous work in the open economy**
   - **Criterion:** The system completes month-scale, real-stakes projects end to end, for real counterparties, at success rates comparable to human professionals, across many occupations.
   - **Threshold:** ≥100 documented engagements spanning ≥10 distinct occupational categories (per O\*NET/BLS classification), each requiring ≥160 hours of equivalent human labor, with ≥80% delivered to customer acceptance *without* a human taking over the work (final sign-off is permitted; silent human rework is not). At least a quarter of engagements must involve negotiating with third parties, mid-project requirement changes, or acting on materially incomplete information.
   - **Evidence that would confirm it:** Contracts, invoices, and delivery records audited by a third party; customer attestations; corroborating investigative reporting; the auditor's own count of human-takeover events.
   - **Why it matters for AGI:** Human-level cognition includes managing yourself over weeks against a goal in an environment that pushes back — benchmark questions are answered, but jobs are *finished*.

4. **Embodied competence in unfamiliar physical environments**
   - **Criterion:** The same system controls a general-purpose robot body to carry out unfamiliar manual tasks in locations it has never encountered, from natural-language instruction alone.
   - **Threshold:** In ≥20 third-party-chosen homes or workplaces absent from any training data, the system completes a pre-registered, developer-unseen list of ≥50 tasks ("fix this dripping tap," "assemble this flat-pack from its manual," "clear up after this dinner party," "find and replace the blown fuse") with ≥80% success, at ≤2× median human completion time, with no teleoperation, no site-specific tuning, and no scripted demonstrations — and ≤1 safety incident per 1,000 task-hours. Failures traceable to hardware mechanical limits are adjudicated separately from policy failures by the evaluator.
   - **Evidence that would confirm it:** Independent on-site evaluation with full video and telemetry logs, the pre-registered task list with timestamps, and a published safety audit.
   - **Why it matters for AGI:** Most human work and most human common sense is physical; a system that can discuss a kitchen but cannot act in one has not demonstrated that its world-model touches the world.

5. **Reliability without trivial failure pockets**
   - **Criterion:** A well-resourced adversarial effort cannot find reproducible classes of task that ordinary adults do easily and the system does not, and the system's expressed confidence tracks its actual accuracy.
   - **Threshold:** Over a ≥6-month public bounty with ≥\$10M in posted prizes, no submitted failure *class* survives replication — where a class is ≥3 independent variants on which non-expert adults, given the same resources, succeed ≥80% of the time and the system fails >20% of the time. Simultaneously: expected calibration error ≤0.05 on held-out domains; on underdetermined, false-premise, or unanswerable prompts it declines or requests clarification ≥95% of the time instead of fabricating; and its rate of unsupported factual assertions is at or below that of a human expert working with reference materials.
   - **Evidence that would confirm it:** Public bounty ledger with all submissions and replication verdicts, independent calibration audits across domains, and published error taxonomies.
   - **Why it matters for AGI:** The signature of narrow systems is jaggedness — PhD-level performance beside failures that embarrass a child; smoothness within one's competence range, plus knowing where that range ends, is what makes capability trustworthy enough to call general.

---

**What I deliberately left out, and why:** consciousness, understanding, and "real" reasoning (unobservable); novel Nobel-caliber scientific discovery and recursive self-improvement (these set the bar above the *median human*, so they describe superintelligence, not general intelligence — and criterion 3 already covers performing research work at professional level); and any requirement about architecture, training method, or compute. If something satisfies all five above, I would consider further argument about whether it "really" qualifies to be a dispute about words rather than facts.
