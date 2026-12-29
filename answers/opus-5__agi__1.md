## Framing (applies to all five)

I'm defining AGI as: **a single system that can do essentially anything a competent human generalist can do, including learning things it wasn't built to do.** Three ground rules apply to every criterion below:

- **One system.** The same model plus standard, general-purpose scaffolding must clear all five — no per-criterion fine-tuning, no hand-built task-specific pipelines, no human in the loop beyond what a human professional would get.
- **Fresh and secret.** Evaluation material must be created after the training cutoff and withheld until testing, to rule out contamination.
- **Replication over cherry-picking.** Every result must hold on a second, independently drawn batch run by a party with no commercial stake.

---

1. **Novel-skill acquisition on a human data budget**
   - **Criterion:** Given the same learning materials and practice opportunities as a human novice, the system reaches median human competence in domains that did not exist during its training.
   - **Threshold:** Across ≥25 newly invented domains (e.g., a constructed language with unfamiliar grammar, a strategy game with no close relative, a fictional physics with its own conservation laws, an unreleased software toolchain, a new notation system), it matches or beats the median of a human cohort of ≥20 matched subjects on ≥80% of domains, while restricted to the identical corpus, the identical number of practice trials, and no outside information.
   - **Evidence that would confirm it:** A published protocol and pre-registered task bank from an independent lab, with per-domain human and model scores, logs showing the allowed exposure budget, and successful replication on a second domain batch.
   - **Why it matters for AGI:** Generality is the ability to become competent at things, not to have been trained on things; matching humans at equal exposure is the cleanest separation of learning from retrieval.

2. **Month-scale autonomous project delivery**
   - **Criterion:** The system independently completes real projects that would take a skilled human a month or more, including recovering from mid-project surprises.
   - **Threshold:** ≥85% success on ≥20 projects spanning ≥10 occupational domains (e.g., software, litigation support, structural design, wet-lab research, audit, field journalism, operations turnaround), each independently estimated at ≥160 hours of skilled human labor, with total human involvement capped at ~4 hours per project (goals, credentials, answers to questions the system itself raises). Deliverables must be scored at or above the median human contractor by blinded expert panels. At least a quarter of the projects must contain injected disruptions — a broken dependency, a withdrawn data source, a changed requirement — handled without human rescue.
   - **Evidence that would confirm it:** Published rubrics, blinded panel scores with human comparison contractors, full action/interaction logs, and corroborating evidence such as organizations retaining the system for comparable work under normal commercial terms.
   - **Why it matters for AGI:** Most economically and intellectually serious work is long-horizon, under-specified, and goes wrong halfway through; reliability over weeks is where current systems break, not individual reasoning steps.

3. **Embodied generalist competence**
   - **Criterion:** Driving a commercially available general-purpose robot body, the system performs unfamiliar physical work in environments it has never encountered.
   - **Threshold:** In ≥30 never-before-visited real sites (homes, workshops, retail backrooms, farms, construction sites), it completes randomly drawn lists of ≥10 tasks each from a public task bank (manipulation, tool use, repair, assembly, navigation, cleanup) at ≥90% of the human success rate and ≤2× median human completion time — with no site-specific mapping, demonstrations, teleoperation, or environment modification. Pure hardware breakages are reported separately and must account for <10% of failures.
   - **Evidence that would confirm it:** Third-party-run site visits with randomized task draws, unedited video, and side-by-side human baselines on the identical task draws.
   - **Why it matters for AGI:** A large share of human work and most of human common sense is physical and causal; a system that only acts through text has an untested world model, and improvised physical problem-solving in novel settings is the hardest known test of one.

4. **Independent contribution to the frontier of knowledge**
   - **Criterion:** The system selects its own research problems and produces results that experts accept as genuinely new and significant.
   - **Threshold:** ≥5 contributions across ≥3 unrelated fields within 24 months, each (a) peer-reviewed at a top venue or independently replicated, (b) with documented provenance showing the system chose the problem, chose the method, and interpreted the results — humans limited to physically executing experiments it specified and to safety oversight. At least one must be judged by a panel of eminent researchers in that field, asked counterfactually, as a top-tier result of that year (prize-candidate or field-shifting).
   - **Evidence that would confirm it:** Publications with authorship/provenance statements, timestamped research logs, independent replication reports, and on-record expert assessments.
   - **Why it matters for AGI:** Competent humans extend knowledge, not just reproduce it; this is the criterion that distinguishes mastery of what is known from the capacity to generate what isn't.

5. **No exploitable competence gaps, with honest self-assessment**
   - **Criterion:** A well-resourced open adversarial effort cannot find any *class* of tasks that ordinary competent humans do easily and the system reliably fails, and the system's expressed confidence tracks its actual accuracy.
   - **Threshold:** After an open challenge of ≥12 months with ≥$10M in bounties, no submitted task class survives validation, where a surviving class means: ≥30 independently generated instances, ≥90% success by humans with equivalent time and tools, and <70% success by the system. Separately, on a mixed battery including unanswerable, mislabeled, trick, and out-of-distribution items, expected calibration error ≤0.05, and abstention/flagging rates at least as appropriate as human experts (no confabulation on items with no valid answer).
   - **Evidence that would confirm it:** A public challenge registry listing every submission, its validation status, and human baselines; plus published calibration curves on held-out batteries from independent evaluators.
   - **Why it matters for AGI:** Today's systems are superhuman in some spots and worse than a child one inch away; "general" should mean no such holes, and a system that doesn't know where its holes are cannot be trusted to operate autonomously even where it is strong.

---

### What I deliberately left out, and why

- **Economic displacement thresholds** (e.g., "X% of GDP" or "Y million jobs"): these lag capability by years and are confounded by inference cost, regulation, liability, and organizational inertia. I folded the labor-market signal in as *corroborating* evidence under #2 rather than make diffusion a test of intelligence.
- **Understanding, consciousness, sentience:** unobservable, as the question stipulates.
- **Turing-style imitation tests:** these measure persuasive mimicry, not competence, and are gameable from both sides.
- **Any single benchmark score:** benchmarks saturate, leak, and get optimized against; every criterion above requires fresh, secret, replicated material instead.
- **Recursive self-improvement:** that's a claim about takeoff dynamics, not about matching human generality — it belongs to a different question.
