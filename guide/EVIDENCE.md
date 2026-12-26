**English | [Русский](EVIDENCE.ru.md)**

[← UAP Reverse Engineering Study](../README.md) · [Guide index](README.md)

<div align="center">

# Evidence: claimed versus shown

</div>

## Claimed versus shown

<div align="center">
<a href="assets/diagrams/claimed-vs-shown.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/claimed-vs-shown-mobile.en.svg"><img src="assets/diagrams/claimed-vs-shown.en.svg" width="100%" alt="Eight rows: ECP session (claimed: function, system, material identified; shown: 7 of 10 parameters match in the report's summary, 6 in its table, descriptive only, blinding compromised for 2 of 3; partly), reference object (claimed only), AI visual result (0.98 is a crop score, the full photo scores 0.89; partly), lab analysis (absent), archives 2, 3 and 10 (claims recorded), outreach nodes (claimed only, graph JSON), patent (absent), course (not live)."></picture></a>

<details><summary>Figure description</summary>

Eight rows, left to right: topic, what is claimed, what the repository shows, a state word. ECP session: 7 of 10 reference parameters match in the report's summary, 6 in its table; descriptive only; blinding compromised for 2 of 3; no chance baseline; Reference object: Reference statements of the Program Director; no SEM, XRF or gamma report is committed; AI visual result: 0.98 is a crop score; the full photo scores 0.89, inside the fossil range; neither confirms nor excludes anomalous origin; Lab analysis: Recommended in the control-test report; no laboratory result in the repository; Archives 2, 3, 10: Testimony and interviews recorded as claims; no physical material in public hands; Outreach nodes: Only in the graph JSON; no letter or reply in the corpus, no document for the dates; Patent: README: no patent filing; the oncology text is a book speculation; Course: Described as in development, pending course-page confirmation; no date, no credential

</details>
</div>

The one experiment in this study gives a **descriptive overlap**, not a validation: <!--n:ref_exact-->7<!--/n--> of <!--n:ref_params-->10<!--/n--> reference parameters match, <!--n:ref_partial-->2<!--/n--> partly and <!--n:ref_miss-->1<!--/n--> not at all, while blinding was compromised for <!--n:blinded_compromised_n-->2<!--/n--> of <!--n:percipient_reports-->3<!--/n--> percipients and there is no chance baseline. These are the totals of the report's summary; its own table of parameters (section 4.1) shows <!--n:tab_exact-->6<!--/n--> exact, <!--n:tab_partial-->2<!--/n--> partial or indirect and <!--n:tab_none-->2<!--/n--> without a match. The AI pipeline classifies the artifact photo as looking like a fossil: the headline 0.98 is a crop score, the full photo scores 0.89 and sits inside the range of real echinoid fossils. The ten other tracks record claims and public records; none of that is validated here. The repository's own words for the limit: the control test "neither confirms nor excludes anomalous origin"; <!-- claim:f-track1-experiment-ecp-hypothesis-generation-only -->the ECP is "a structured hypothesis-generation tool", not validation.<!-- /claim:f-track1-experiment-ecp-hypothesis-generation-only -->

Every row below names the file it comes from (paths of the previous README point to the archived copy, `archive/README_2026-11-19_pre-showcase.md`, whose line numbers are the old ones).

## What the repository shows

- *Statement:* **The ECP session produced descriptive overlap counts only: <!--n:ref_exact-->7<!--/n--> exact, <!--n:ref_partial-->2<!--/n--> partial, <!--n:ref_miss-->1<!--/n--> miss of <!--n:ref_params-->10<!--/n--> reference parameters in the report's summary (<!--n:tab_exact-->6<!--/n-->, <!--n:tab_partial-->2<!--/n--> and <!--n:tab_none-->2<!--/n--> in its own table 4.1); the report itself denies independent convergence.**<br>*Source:* `analysis/ecp_validation_report.md:93`
- *Statement:* **Blinding was compromised for 2 of 3 percipients (the same group call); future sessions must be individual.**<br>*Source:* `analysis/ecp_validation_report.md:162`
- *Statement:* **In the AI control test the artifact is visually inside the range of echinoid fossils (n=5 similar fossils) and far above the non-biological negative controls.**<br>*Source:* `reports/ai_reports/AI-2026-04-09-control-test.md:141`
- *Statement:* **The control test itself says <!-- claim:f-track1-experiment-ai-control-cannot-resolve -->the visual classifier cannot tell a fossil from a non-biological look-alike; only laboratory analysis can.<!-- /claim:f-track1-experiment-ai-control-cannot-resolve -->**<br>*Source:* `reports/ai_reports/AI-2026-04-09-control-test.md:157`
- *Statement:* **The control test neither confirms nor excludes anomalous origin.**<br>*Source:* `reports/ai_reports/AI-2026-04-09-control-test.md:241`
- *Statement:* **A <!--n:pipeline_stages-->10<!--/n-->-stage computer-vision pipeline exists as runnable code (Grounding DINO, SAM2, DINOv2, SigLIP2, EfficientAD, CLIP, Depth-Anything) and its stage outputs are committed in data/processed.**<br>*Source:* `pipeline/run.py:45`
- *Statement:* **OSINT method applied to the Lazar narratives: <!-- claim:f-gershtein-osint-people-corporate-osint-lazar-narratives-fail -->only Element 115 passes, and as standard physics<!-- /claim:f-gershtein-osint-people-corporate-osint-lazar-narratives-fail --> (the JINR+LLNL synthesis is a published external result).**<br>*Source:* `osint-intelligence-analysis/analysis/uap-application.md:21`
- *Statement:* **<!-- claim:f-track1-experiment-taxonomy-vocabulary-not-finding -->The origin taxonomy is explicitly a vocabulary, not a research finding.<!-- /claim:f-track1-experiment-taxonomy-vocabulary-not-finding -->**<br>*Source:* `analysis/uap-taxonomy.md:130`
- *Statement:* **Chernobrov's <!-- claim:f-lazar-chernobrov-core-chernobrov-patent-discontinued -->Russian patent application was discontinued and never granted<!-- /claim:f-lazar-chernobrov-core-chernobrov-patent-discontinued --> (an external fact recorded in the archive).**<br>*Source:* `chernobrov-archive/README.md:209`
- *Statement:* **<!-- claim:f-gershtein-osint-people-corporate-people-no-causal-claim -->Track 6 records public sources only and does not attribute any of the eleven cases to UAP-related activity.<!-- /claim:f-gershtein-osint-people-corporate-people-no-causal-claim -->**<br>*Source:* `people-analysis/README.md:177`
- *Statement:* **<!-- claim:s-uap-track7-no-re-assertion -->Track 7 does not assert that any named company performed UAP reverse engineering.<!-- /claim:s-uap-track7-no-re-assertion -->**<br>*Source:* `corporate-economic-analysis/README.md:177`

## Claimed, not proven

- *Statement:* **<!-- claim:f-track1-experiment-ecp-reference-unverified -->The artifact's function (navigation beacon, triangulation system) rests only on the Program Director's disclosed reference<!-- /claim:f-track1-experiment-ecp-reference-unverified -->; no independent measurement or document is in the repository.**<br>*Source:* `analysis/ecp_validation_report.md:53`
- *Statement:* **'Biometal' and 'variable radioactivity' are reference statements only; no SEM, XRF or gamma report is committed.**<br>*Source:* `analysis/ecp_validation_report.md:58`
- *Statement:* **The key AI findings table gives the biological-family confidence as 0.98; that is the score of the cropped image, while the control test scores the full photo 0.89, inside the fossil range.**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:221`
- *Statement:* **<!-- claim:f-track1-experiment-taxonomy-temporal-placement -->Placing the artifact in the 'temporal' origin category rests on a single phrase from the Program Director and is a working hypothesis.<!-- /claim:f-track1-experiment-taxonomy-temporal-placement -->**<br>*Source:* `analysis/uap-taxonomy.md:116`
- *Statement:* **<!-- claim:f-track1-experiment-ecp-signal-hypothesis-label -->The previous README's hypothesis table labels the signal/navigation function 'Supported' although blinding was compromised for 2 of 3.<!-- /claim:f-track1-experiment-ecp-signal-hypothesis-label -->**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:181`
- *Statement:* **<!-- claim:f-track1-experiment-ecp-temporal-single-wording -->The 'temporal navigation' hypothesis has weak indirect support from one percipient's wording only.<!-- /claim:f-track1-experiment-ecp-temporal-single-wording -->**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:186`
- *Statement:* **ECP is described as a hypothesis-generation tool, not validation.**<br>*Source:* `analysis/ecp_validation_report.md:180`
- *Statement:* **Lazar's <!-- claim:s-uap-s4-single-witness -->S-4 and gravity-propulsion statements remain single-witness claims with no physical material in public hands.<!-- /claim:s-uap-s4-single-witness -->**<br>*Source:* `analysis/uap-taxonomy.md:46`
- *Statement:* **The fuel-supply-chain loop (Lazar, element 115, JINR/LLNL, Amentum) <!-- claim:f-gershtein-osint-people-corporate-corp-fuel-loop-no-pipeline,f-lazar-chernobrov-core-lazar-fuel-chain-is-hypothesis-mapping -->is a hypothesis-space mapping, not an institutional pipeline.<!-- /claim:f-gershtein-osint-people-corporate-corp-fuel-loop-no-pipeline,f-lazar-chernobrov-core-lazar-fuel-chain-is-hypothesis-mapping -->**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:329`
- *Statement:* **<!-- claim:f-dubna-element115-refs-kz-tests -->The Kazakhstan geology and UAP link is a conjecture that must become falsifiable before it is a claim.<!-- /claim:f-dubna-element115-refs-kz-tests -->**<br>*Source:* `dubna-element-115-analysis/analysis/kazakhstan-uap-geological.md:3`
- *Statement:* **Chernobrov's <!-- claim:s-uap-time-shift-3pct-claim -->time shift of about -3 percent over 30 minutes is an archive-recorded claim, not a verified measurement.<!-- /claim:s-uap-time-shift-3pct-claim -->**<br>*Source:* `chernobrov-archive/README.md:207`
- *Statement:* **<!-- claim:s-uap-pursue-qa-self-assessment -->The PURSUE 'Stage-9 QA' certifying 100 percent record coverage is the repository's own self-assessment.<!-- /claim:s-uap-pursue-qa-self-assessment -->**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:378`
- *Statement:* **Four outreach nodes appear only in graph/uap_kumu.json: a DoE / Los Alamos 'first-reader event', Stanford, NCI SBIR and Cortical Labs; no letter or reply exists in the corpus, and no document supports the dates that three of the four nodes give (February 2026, 2025-10-01, 2026-Q2).**<br>*Source:* `graph/uap_kumu.json:361`
- *Statement:* **The graph says the FBHFS patent anchors a 'UAP-adjacent oncology' frame, while the README says no patent underlies this study.**<br>*Source:* `graph/uap_kumu.json:202`
- *Statement:* **The research, course, license, patron-income loop is a stated model; the repository does not claim the course is live (it states: in development, pending course-page confirmation).**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:390`

## Not yet done

- *Statement:* **Only one ECP session exists (3 percipients); no repeat or individually blinded session is recorded.**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:148`
- *Statement:* **Laboratory analysis (SEM-EDS, XRF, gamma spectroscopy over time) is recommended and not done.**<br>*Source:* `reports/ai_reports/AI-2026-04-09-control-test.md:225`
- *Statement:* **A chance baseline for the response overlap is not computed; the protocol carries only a TP/FP template.**<br>*Source:* `experiments/protocol_ecp.md:154`
- *Statement:* **OSF preregistration: status 'To be determined', no ID.**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:547`
- *Statement:* **No patent filing exists for this study.**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:554`
- *Statement:* **The UAP course on Arcanum-12 is in development, pending a course page: the repository does not claim it is live; no date, no credentials.**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:390`
- *Statement:* **The source photograph data/raw/UAP-FRAG-001.jpg required by the pipeline is not in the repository (Issue #4).**<br>*Source:* `pipeline/README.md:32`
- *Statement:* **The investment-inquiry URL is still pending.**<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:37`

## Claims found only in the graph

The knowledge graph (`graph/uap_kumu.json`, <!--n:graph_nodes-->499<!--/n--> nodes, <!--n:graph_edges-->896<!--/n--> links, <!--n:graph_facts-->83<!--/n--> facts of which <!--n:graph_facts_high-->55<!--/n--> are rated high confidence) carries <!--n:graph_outreach-->4<!--/n--> nodes of type outreach and a few others that read like events or access. They have a description and no source field. They are **claimed in the graph; not shown** in the corpus: no letter or reply exists in the repository, and no document supports the dates in the table below.

| What the graph says | Source |
|---|---|
| <!-- claim:s-uap-graph-doe-first-reader -->DoE / Los Alamos: 'first-reader event' on this repository after publication<!-- /claim:s-uap-graph-doe-first-reader --> | `graph/uap_kumu.json:355` |
| Stanford / Nolan Lab: <!-- claim:s-uap-graph-stanford-handoff -->'active outreach track', admin handoff in February 2026<!-- /claim:s-uap-graph-stanford-handoff --> | `graph/uap_kumu.json:367` |
| <!-- claim:s-uap-graph-nci-sbir -->NCI SBIR FY26: submission, then programme-wide cancellation on 2025-10-01<!-- /claim:s-uap-graph-nci-sbir --> | `graph/uap_kumu.json:379` |
| <!-- claim:s-uap-graph-cortical-labs -->Cortical Labs: 'active negotiations (2026-Q2)'<!-- /claim:s-uap-graph-cortical-labs --> | `graph/uap_kumu.json:391` |
| <!-- claim:s-uap-graph-boeing-line -->Boeing: a DARPA BAA reverse-engineering line of about $40M a year, labelled illustrative<!-- /claim:s-uap-graph-boeing-line --> | `graph/uap_kumu.json:295` |
| <!-- claim:s-uap-graph-darpa-portal -->'ASRP holds DARPA BAA proposal-portal access'<!-- /claim:s-uap-graph-darpa-portal --> | `graph/uap_kumu.json:343` |

Shown as claimed, not as shown: the names of institutions and programmes in this table are what the graph says, not what the repository documents. Outreach, access and funding statements are not carried to the front page as facts.

## Limits of the evidence

- **Blinding.** One group call, sequential questioning; the first percipient had also seen the object earlier. The responses of the last two cannot be independent observations.
- **Scoring.** <!-- claim:f-track1-experiment-ecp-scoring-post-hoc-no-baseline -->The ten reference parameters were scored after the reference was disclosed<!-- /claim:f-track1-experiment-ecp-scoring-post-hoc-no-baseline -->; the cross comparison has a different 14-theme table with HIGH, MEDIUM and LOW levels; no chance baseline exists.
- **Sample.** Three percipients, one session, one object.
- **Reference.** "Biometal" and "variable radioactivity" are statements of the Program Director; <!-- claim:f-track1-experiment-ai-biometal-vs-ai-result -->the AI result (a dark echinoid-like object) is not reconciled with them.<!-- /claim:f-track1-experiment-ai-biometal-vs-ai-result -->
- **Controls.** Five similar fossils from mixed sources; no identical-condition photograph; one model; RGB only.
- **Archives.** Testimony and interviews are recorded as said; <!-- claim:s-uap-no-cross-archive-import -->the track READMEs state that claims are not imported between archives.<!-- /claim:s-uap-no-cross-archive-import -->
