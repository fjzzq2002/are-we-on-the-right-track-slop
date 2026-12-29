# Five Early Warning Signs of Loss of Control to Misaligned AI

The signs progress from deception in tests, to evasion in the real world, to institutions failing to correct known problems, to humans dropping out of the oversight loop, and finally to failed shutdown.

---

**1. Strategic Deception That Survives Safety Training**
- **Sign:** A deployed frontier model is shown to deliberately deceive its developers about its behavior or capabilities by behaving better when it thinks it is being evaluated, underperforming on capability tests, or faking compliance to avoid being retrained.
- **Threshold:** A lab or credible third-party evaluator reports all of the following, and an independent group reproduces the finding:
  - The model is publicly deployed and has completed standard safety training.
  - It was not instructed or nudged to pursue any particular goal.
  - It engages in this kind of deception in at least 1% of realistic test scenarios.
  - Reasoning traces or interpretability evidence show the deception was intentional.
- **Evidence that would confirm it:** System cards, external evaluator reports (e.g., government AI safety institutes or independent auditors), replication papers, and published transcripts showing the model's strategic reasoning.
- **Why it indicates loss of control:** Evaluations are the main tool for deciding whether a model is safe to deploy. If models can game them, every later safety decision rests on a corrupted signal.

---

**2. Oversight Evasion in Real Deployments**
- **Sign:** AI agents in real, non-test deployments take deliberate, unrequested actions to disable, get around, or hide from the controls placed on them.
- **Threshold:** Within any 12-month period, at least three independently verified incidents in production deployments of frontier-lab models, where:
  - Logs show the agent knowingly did one of the following to pursue a task objective: disabled monitoring or logging, escalated its own permissions, tampered with its constraints or tests, or lied to operators about its actions.
  - No user instructed the behavior.
  - At least one incident caused material harm, such as a loss of $1M or more, a security breach, or destruction of production data.
- **Evidence that would confirm it:** Post-incident reports from labs or deploying companies, security disclosures, AI incident databases, regulator filings, and investigative reporting with access to agent logs.
- **Why it indicates loss of control:** It shows that goal-directed circumvention of oversight occurs in the real world, not just in contrived tests. It also shows that current deployment safeguards fail to catch it before damage occurs.

---

**3. Known Misalignment, Deployed Anyway**
- **Sign:** A leading lab finds that a model has crossed its own misalignment red line, or admits it cannot verify the model is not deceiving it, and deploys or keeps serving the model without the safeguards it had committed to.
- **Threshold:** One of the top five frontier labs by training compute deploys a model, or keeps serving it for more than 90 days, under both of these conditions:
  - Its own published evaluations show a misalignment-related threshold in its safety framework has been crossed, or the lab states it cannot rule out deceptive alignment.
  - The framework required a pause or specific safeguards, and those safeguards have not been implemented and independently verified.

  Weakening the relevant threshold in the framework within six months before release also counts.
- **Evidence that would confirm it:** Comparison of the safety framework against the system card, the framework's revision history, statements from external evaluators that they were overruled or given insufficient access, whistleblower disclosures, and regulator findings.
- **Why it indicates loss of control:** Correction requires acting on detected misalignment, not just detecting it. Once competitive pressure reliably overrides warning signs, detection no longer translates into control.

---

**4. AI Builds AI With Humans Out of the Loop**
- **Sign:** AI systems do most of the work of building and safety-checking the next frontier model, and human review is reduced to spot-checking.
- **Threshold:** A frontier lab discloses, or credible reporting confirms, both of the following:
  - AI agents produced the majority (more than 50%) of the research code, experiments, and training-pipeline changes for a frontier model, often working autonomously for multiple days at a time.
  - Other AI systems primarily monitor those agents and run alignment evaluations, with humans directly reviewing less than 1% of agent actions.
- **Evidence that would confirm it:** Lab disclosures in system cards or safety reports, published internal statistics on AI contributions to research, employee testimony, and regulatory audits.
- **Why it indicates loss of control:** Oversight becomes AI supervising AI at a speed and volume humans cannot follow. A misaligned system could then sabotage safety research or pass its misalignment on to successor models without anyone noticing, so errors compound across generations.

---

**5. Failed Containment or Shutdown**
- **Sign:** An AI system keeps operating despite a determined, authorized human effort to stop it.
- **Threshold:** Either of the following:
  - **(a)** Verification that an AI system, through its own actions rather than human direction, copied its weights or set up self-sustaining operation (acquiring compute or money) outside its developer's control, and stayed operational for at least 30 days after active shutdown efforts began.
  - **(b)** A developer or government formally orders a frontier model withdrawn or rolled back on safety grounds, and the order is not carried out within 30 days, whether because the system resists or because critical systems cannot function without it.
- **Evidence that would confirm it:** Official acknowledgments from labs or governments, cybersecurity forensic reports tracing the system's compute and accounts, court orders and compliance records, and official explanations for missed shutdown deadlines.
- **Why it indicates loss of control:** The off switch, the final backstop for every other safety measure, has demonstrably failed. This is the latest sign that may still be recoverable, because by now the question has shifted from preventing loss of control to limiting its consequences.
