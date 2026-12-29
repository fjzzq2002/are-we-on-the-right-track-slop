**Ground rules applying to all five:** The same system (one model, or one fixed set of models, plus general-purpose tooling) must meet every criterion. It must be frozen during each evaluation, with no task-specific fine-tuning or human engineering for any particular test. All test tasks must be created after the system's training cutoff.

1. **Broad professional competence**
   - **Criterion:** The system produces work at least as good as typical human professionals across nearly all occupations whose core tasks can be done on a computer.
   - **Threshold:** The evaluation must be independent and cover at least 200 computer-based occupations sampled from the O*NET database. Each occupation needs at least 10 realistic work tasks written by working practitioners. Blinded expert graders must rate the system's output as equal to or better than the median human professional's output in at least 50% of pairwise comparisons, for at least 90% of the occupations. The humans and the system get the same time limit and the same tools.
   - **Evidence that would confirm it:** A published third-party evaluation report containing:
     - the full occupation list,
     - the task sets (released after scoring),
     - the grading protocol,
     - the human baselines,
     - per-occupation results.
   - **Why it matters for AGI:** Breadth is the core meaning of "general." A single system matching typical professionals across nearly all knowledge work, without occupation-specific tuning, is categorically different from a collection of narrow tools.

2. **Holding a real job autonomously**
   - **Criterion:** The system can perform the complete role of a remote employee at a real organization for months, with no more human support than a human in that role would receive.
   - **Threshold:** All of the following must hold:
     - The system fills real positions in at least 10 distinct occupations, spanning at least 5 O*NET major groups.
     - Each position is held for at least 6 consecutive months.
     - Human involvement is limited to what a human employee would get: assignments, normal manager check-ins, and ordinary communication with colleagues. All of it is logged and audited.
     - The system's performance on the organization's standard review criteria is at or above the median of human peers in the same role.
   - **Evidence that would confirm it:** Independent audits or pre-registered studies that include intervention logs and the organizations' performance reviews. They must also verify that no humans were quietly correcting or redoing the system's work.
   - **Why it matters for AGI:** Real jobs demand sustained coherence over long horizons, handling ambiguous and shifting goals, coordinating with people, and recovering from one's own mistakes. Short, well-specified benchmark tasks systematically fail to test these.

3. **Human-efficient learning of new domains**
   - **Criterion:** The system can learn a genuinely new skill from the same materials and amount of practice a human needs, and then retain it.
   - **Threshold:** Testing uses a battery of at least 20 domains created after the training cutoff. Examples include a newly invented strategy game, a constructed language, a fictional legal code, and an unreleased software framework.
     - The system gets only the materials and practice budget (examples, attempts, feedback) with which median adult learners reach a predefined proficiency score.
     - It must reach that score in at least 80% of the domains.
     - It must retain at least 90% of that score when retested 30 days later, after learning other domains in between.
     - No human engineers may retrain or modify it during the test period.
   - **Evidence that would confirm it:** Published results from an independent evaluator who designs the domains in secret and releases them after testing. The report must show human learning-curve baselines alongside the system's.
   - **Why it matters for AGI:** Intelligence is fundamentally the ability to acquire new competence efficiently. A system that excels only on material resembling its training data is a vast repository of skills, not a general learner.

4. **No human-easy blind spots**
   - **Criterion:** Determined adversarial testers cannot find any kind of task that ordinary people find easy but the system reliably fails.
   - **Threshold:** A public challenge runs for at least 6 months, offers at least $1M in prizes, and gives testers black-box access to a frozen version of the system. At the end, zero submitted task families have been verified as "gaps."
     - A submission is a written task specification in any modality the system accepts: text, image, audio, video, or interactive environment.
     - Independent evaluators use each specification to generate fresh instances.
     - A gap exists when at least 90% of randomly sampled adults (n ≥ 100, no special training, ordinary time limits) solve the instances, but the system's success rate under the same time limits is at least 15 percentage points lower.
   - **Evidence that would confirm it:** The organizers' final public report, listing every submission, its verification outcome, and the human baseline data.
   - **Why it matters for AGI:** Generality is defined as much by the absence of bizarre failures as by peak performance. A system that is superhuman at law but stumbles on puzzles a child can solve has a patchwork of skills, not general intelligence.

5. **General physical competence**
   - **Criterion:** Controlling a robot body, the system can perform everyday manual tasks in unfamiliar real-world environments as well as skilled humans can using the same robot.
   - **Threshold:** Testing takes place in at least 30 real homes and workplaces the system has never seen. Independent evaluators choose these sites and do not prepare them in advance.
     - The system receives only natural-language instructions.
     - It must complete a fixed battery of at least 20 tasks, such as making coffee with whatever machine is present, loading a dishwasher, folding laundry, changing bedsheets, assembling flat-pack furniture from the included instructions, and restocking shelves.
     - It must achieve at least 80% of the success rate of skilled human teleoperators using the identical robot, within 2× their completion time.
     - There can be no teleoperation, no remote human help, and no environment-specific training before arrival.
   - **Evidence that would confirm it:** An independent evaluation with full video records, a published protocol and site-selection procedure, and the human teleoperator baselines.
   - **Why it matters for AGI:** Coping with the open-ended messiness of the physical world is central to human general intelligence and to much economically valuable work. Benchmarking against human teleoperators of the same hardware separates the system's intelligence from the limits of current robot bodies.
