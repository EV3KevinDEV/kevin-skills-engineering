# How engineering teams choose their next test

This review covers 16 organizations and practices. For Skunk Works leadership, see the [historical evidence and applications](../skills/skunk-works/references/practice.md). The linked accounts describe particular programs, publications or periods. Company reports establish what the organization says it did. They cannot isolate the cause of success, establish typical outcomes across teams or supply cost and schedule targets for another product.

The **record** paragraphs summarize the sources. The **decision** paragraphs and examples are original engineering interpretations. All numerical examples are hypothetical. Sources reviewed on 2026-12-14.

## Choosing which uncertainty deserves funding

### Bell Labs

**Record.** [Bell Labs’ institutional history](https://www.nokia.com/bell-labs/about/awards/1956-nobel-prize-physics/) connects the semiconductor program to a practical problem in telephone networks. In [his 1956 Nobel lecture](https://www.nobelprize.org/uploads/2018/06/bardeen-lecture.pdf), John Bardeen explains how negative results from an early field-effect proposal directed attention to surface phenomena. The mechanism behind a failed prediction became a research question.

**Decision.** Preserve room to investigate an anomaly if a repeatable observation contradicts a model used in multiple designs. Fund one discriminating experiment with a time limit. Ask what the team would know even if the commercial concept fails. If the discrepancy vanishes with instrument calibration, close that line of inquiry.

### X, the moonshot factory (Google X)

**Record.** In [Tackle the Monkey First](https://x.company/blog/posts/tackle-the-monkey-first/), X describes Foghorn’s decisive uncertainty as a credible route to competitive cost within a defined horizon. The team ended the project. [Moonshot Compost](https://x.company/blog/posts/moonshot-compost/) describes how discontinued investigations can inform later ones.

**Decision.** Find the assumption whose failure would remove the reason to invest. For an ambitious AI service, calculate the cheapest plausible cost per **accepted** task, including retries and review. If even that exceeds what customers can pay, pause expansion. Keep reusable experiments and name the price or capability change that would justify reopening.

### Xerox PARC

**Record.** In [Alto: A Personal Computer, CSL-79-11](https://bitsavers.computerhistory.org/pdf/xerox/parc/techReports/CSL-79-11_Alto_A_Personal_Computer.pdf#page=4), the designers describe a 1973 experiment in replacing shared computing facilities with a personal machine. By 1979 they reported regular use by researchers, engineers and secretaries, with memory and cost improvements during that period.

**Decision.** When value depends on tools working together, build one real workflow early enough that people outside the design team can use it repeatedly. Observe handoffs, workaround frequency, recovery and abandonment. Internal adoption supports a usability hypothesis. Establish willingness to pay, distribution and support economics separately before commercial launch.

## Choosing the right fidelity

### IDEO

**Record.** [IDEO’s design thinking methods](https://www.ideo.com/methodology/design-thinking) recommend showing people inexpensive, easily changed representations and observing their responses. The authors flag how a polished prototype can discourage frank feedback.

**Decision.** For an unfamiliar control, offer two rough layouts in varied order with the same goal and no coaching. Record the first action, completion and requests for help. A paper layout can expose a mistaken mapping. It cannot determine grip comfort, glare or force.

### Apple Industrial Design Group

**Record.** [Apple’s 2008 MacBook announcement](https://www.apple.com/newsroom/2008/10/14New-MacBook-Family-Redefines-Notebook-Design/) quotes industrial design lead Jonathan Ive on the relationship between a consolidated aluminum enclosure, structural behavior and finish. The performance judgments come from a product announcement.

**Decision.** Translate a visual preference into a visible or tactile feature and its manufacturing consequence. Compare a single shell and a joined assembly under the same lighting, handling and service task. Inspect seam variation and finish on process-representative samples. Count scrap, refinishing and repair costs before paying to remove a seam.

### Dyson

**Record.** [Dyson’s testing account](https://www.dyson.com/discover/innovation/behind-the-invention/dyson-relentless-engineerin) describes structural simulation, subcomponent iteration and tests in labs and homes. Its retrospective prototype count conveys persistence but provides no estimate of the value of one more trial.

**Decision.** Start with a fixture that reproduces the observed failure. Change one suspected cause if interactions are unlikely. If two factors plausibly interact, compare combinations with repeats and control for drift. Move a promising version into the full product and check a realistic use cycle. Stop repeating the same trial when it cannot distinguish competing explanations.

### Boston Dynamics

**Record.** In [Inside the Stretch Lab](https://bostondynamics.com/blog/inside-the-stretch-lab/), product manager Sharon Aluma describes reproducing customer dock layouts, testing actual or reconstructed freight, examining changeover and using separate cells for repetitive endurance work.

**Decision.** Capture the variation that governs success. For a robotic vacuum, test multiple room transitions, interrupted runs, recovery and dock return. Count interventions per completed room and elapsed time including resets. Reserve unfamiliar layouts for transfer checks. A large cycle count on one layout leaves coverage of the others open.

### Amazon Lab126

**Record.** [Reliability engineer Xijia Duan’s Kindle test account](https://www.aboutamazon.com/news/devices/amazon-kindle-testing-photos) explains how user studies inform touch force and twisting estimates and how carrying a device in a bag motivates a combined pressure and vibration test.

**Decision.** Link each exposure to a user action, frequency distribution, failure mode and post-test function check. Document sample identity and failed units. An aggressive screening test can find weaknesses. A lifetime claim also needs a justified link to field exposure, representative samples and quantified uncertainty.

## Managing integration under time pressure

### NASA Jet Propulsion Laboratory

**Record.** [Keith Warfield’s Team X presentation abstract](https://ntrs.nasa.gov/citations/20130009192) describes concurrent concept work by specialists using shared data in real time. Separately, the [NASA Systems Engineering Handbook, sections 5.3–5.4](https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf#page=109) distinguishes evidence against specified requirements from evidence of fitness for intended use.

**Decision.** Convene the owners of a coupled trade around one versioned set of inputs. When a compute module changes, update power, cooling, noise, enclosure, lead time and cost together. Resolve units, operating conditions and double-counted margins before selecting a configuration. Keep the verification method for each limit and a separate end-to-end user task. A concurrent feasibility estimate leaves both checks outstanding.

### CERN

**Record.** [HL-LHC configuration and quality slides, pp. 15–19](https://indico.cern.ch/event/1156041/contributions/5135764/attachments/2586494/4462807/HL-LHC-Configuration-Quality-Layout.pdf#page=15) link scope, schedule and cost baselines and describe approval of changes to the product breakdown. [CERN’s EDMS overview](https://edms-service.web.cern.ch/faq/EDMS/pages/usage.html) describes manufacturing records and access tailored to the work package.

**Decision.** Once another team relies on an interface, record the old and new values, affected revisions and lots, owner, effective date, changed evidence and disposition of work in progress. A reversible private mockup may need only a revision note. A connector change after a supplier order needs an explicit compatibility and stock decision.

### SpaceX

**Record.** SpaceX describes overlapping development and testing in its [seventh flight report](https://www.spacex.com/launches/starship-flight-7/) and lists discrete demonstration outcomes in the [tenth flight report](https://www.spacex.com/launches/starship-flight-10). These two observations rely on indexed excerpts because the live pages did not return readable text to the research tool. [NASA’s account of collaborative ground testing](https://www.nasa.gov/directorates/esdmd/artemis-campaign-development-division/human-landing-system-program/nasa-spacex-advance-wind-tunnel-tests-for-starship-rocket/) also documents repeated facility tests and joint analysis.

**Decision.** For a controlled civilian prototype, define separate objectives, capture state at each handoff and assign each objective a result, including “unobserved.” Prepare reversible work on the next build while awaiting results. Delay irreversible commitments if the current test could invalidate them. A useful failure can justify another experiment without granting release approval.

### Formula One engineering

**Record.** [Mercedes’ 2021 development account](https://www.mercedesamgf1.com/news/how-do-teams-develop-an-f1-car) describes allocating scarce simulation and tunnel time under cost constraints and asking drivers for targeted feedback. [McLaren reliability engineer Abbie Robison](https://www.mclaren.com/racing/partners/dell-technologies/a-day-in-the-life-of-an-f1-trackside-reliability-engineer-with-abbie-robison/) describes extra Friday logging and experimental parts removed after practice.

**Decision.** Before a scarce test slot, record the predicted direction and size of change, a known baseline, conditions, instrumentation and a rollback point. If instrumented results and operator reports disagree, replay matched conditions and check whether they measure the same outcome. A quieter workstation may still produce an objectionable tone. Preserve the baseline if the difference is smaller than measurement uncertainty.

### NVIDIA

**Record.** The [CUDA C++ Best Practices Guide, APOD and application profiling](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) advises measuring representative workloads, identifying suitable opportunities, testing improvements and repeating the cycle. This is published developer guidance, with limited evidence about internal corporate organization.

**Decision.** Bound the end-to-end gain before optimizing. If a serial step takes 20% of elapsed time and becomes four times faster, unchanged work still takes 80%. Under unchanged load and zero new overhead, total time becomes `0.8 + 0.2 / 4 = 0.85` of baseline, a 15% reduction. Remeasure complete task latency, correctness, resource cost and workload mix. Parallel overlap or queuing can invalidate the simple sum.

## Choosing what to own and how to deliver

### Tesla

**Record.** [Master Plan, Part Deux](https://www.tesla.com/master-plan-part-deux) treats the factory as an engineering design problem and presents a first-principles improvement forecast. [Tesla’s 2025 Form 10-K](https://ir.tesla.com/_flysystem/s3/sec/000162828026003952/tsla-20251231-gen.pdf) describes localization, in-house refining and work with partners. A forecast and a reported investment provide different kinds of evidence.

**Decision.** Derive throughput from the constrained operation. With one station, 420 available minutes per shift and 3 minutes per unit, the ideal ceiling is 140 units per shift. At an assumed 90% first-pass yield, expect 126 first-pass good units before any additional downtime. A demand of 150 exceeds even the ideal ceiling. Test cycle reduction, parallel capacity or buying a subassembly under the same demand and quality conditions.

### ASML

**Record.** [ASML’s case study with ZEISS](https://www.asml.com/en/company/stories/2023/novel-lens-manipulator) describes jointly developing a lens adjustment system and integrating hardware and software. Its [2025 annual report, risk factors](https://ourbrand.asml.com/m/71076aaad607de4d/original/Exhibit%252015.2.pdf#page=69) identifies dependence on a sole optics supplier and its production capacity.

**Decision.** Bring a specialist supplier into the trade while the interface is still negotiable. Agree on the test artifact, measurement conditions, evidence delivered, change notification and capacity. Compare joint development with catalog purchase and in-house work on total qualified cost and interruption exposure. A nominal alternate helps only after compatibility and availability are established.

### Toyota Production System

**Record.** [Toyota’s description of its production system](https://global.toyota/en/company/vision-and-philosophy/production-system/) couples stopping when an abnormality appears with synchronizing production to demand. [Its plant tour](https://global.toyota/en/company/plant-tours/production-system/) places that practice in the context of operator workload.

**Decision.** Inspect a feature at the last step where it remains visible. Define the defect signal, affected quantity since the last good check, containment, corrective action and restart evidence. Match replenishment to demand only after checking lead-time variation, replacement options and cost of interruption. Long and uncertain replenishment can justify a buffer.

## When the practices point in different directions

| Disagreement | Evidence that decides | Practical response |
| --- | --- | --- |
| Bell Labs investigation or X termination | Does a reproducible discrepancy affect other valuable designs? Is there a credible path to acceptable economics? | Close an uneconomic product track. Keep a bounded experiment if the research question independently warrants it. |
| IDEO roughness or Apple finish | Is the open question about meaning, or about a physical property customers perceive? | Use rough alternatives for comprehension. Require representative material and process for finish or tactile acceptance. |
| F1 or SpaceX iteration versus Toyota containment | Can failure be isolated and reversed without exposing customers or polluting a production lot? | Continue isolated learning. Quarantine suspect output, preserve traceability and verify correction before resuming delivery. |
| Team X concurrency or CERN change control | Who has committed resources against this revision? | Explore alternatives concurrently in a shared study. Propagate one approved revision and its evidence to downstream owners. |
| Tesla integration or ASML partnership | Where is the bottleneck, who can improve it, and who carries fixed cost and supply risk? | Compare at forecast volume and a downside case. Keep interface acceptance and integration accountability with the product owner in either case. |
| Dyson persistence or NVIDIA profiling | Would another trial change the decision or only improve a local metric? | Recheck the whole task. Switch focus when the remaining possible gain cannot reach the acceptance threshold. |

### Example of resolving a disagreement

A keyboard team wants a seamless aluminum body, an ambitious retail price and easy field replacement of the USB board. The design owner wants a machined shell. Manufacturing prefers a standard extrusion. Service has seen no prototype.

1. Establish whether the promise concerns the seated viewing angle or every surface. Compare neutral mockups from that angle before paying for finish samples.
2. Use a representative corner with the real board and tool path to test replacement. A clear view of the fastener alone cannot establish extraction clearance.
3. Compare qualified cost at the same production volume, including rejects, finish, tooling and replacement time. Unknown supplier yield stays open.
4. Keep the extrusion if it meets the accepted appearance and service criteria at lower qualified cost. Reopen the shell if the visible seam fails the agreed comparison or a credible quote reverses the economics. Hold tooling while the decisive evidence is missing.
