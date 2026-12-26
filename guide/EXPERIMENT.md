**English | [Русский](EXPERIMENT.ru.md)**

[← UAP Reverse Engineering Study](../README.md) · [Guide index](README.md)

<div align="center">

# Track 1: the artifact experiment

</div>

## Track 1 at a glance

One object (`UAP-FRAG-001`), one percipient session, a <!--n:pipeline_stages-->10<!--/n-->-stage computer-vision pipeline and a control test. The numbers below are the previous README's table; the right-hand column says what kind of number each is.

- *Parameter:* **Artifact ID**<br>*Value:* `UAP-FRAG-001`<br><!-- claim:s-uap-artifact-active-case -->*Status:* Active case<!-- /claim:s-uap-artifact-active-case -->
- *Parameter:* **Primary ECP session**<br><!-- claim:s-uap-ecp-session-completed -->*Value:* `ECP-2026-04-04`<!-- /claim:s-uap-ecp-session-completed --><br>*Status:* Completed
- *Parameter:* <!-- claim:s-uap-percipient-reports-3 -->**Recorded percipient reports**<!-- /claim:s-uap-percipient-reports-3 --><br>*Value:* 3<br>*Status:* Available
- *Parameter:* **Verifiable reference parameters**<br>*Value:* 10<br>*Status:* <!-- claim:s-uap-reference-params-compared -->Compared with the percipients' answers; the reference values themselves are statements without an independent measurement in the repository<!-- /claim:s-uap-reference-params-compared --> (the previous README said "Validated")
- *Parameter:* **Exact matches**<br>*Value:* 7/10<br>*Status:* Descriptive; from the report's summary, its own table 4.1 shows <!--n:tab_exact-->6<!--/n-->/10
- *Parameter:* **Partial or indirect matches**<br>*Value:* 2/10<br>*Status:* Descriptive
- *Parameter:* **Complete misses**<br>*Value:* 1/10<br>*Status:* Descriptive; from the report's summary, its own table 4.1 shows <!--n:tab_none-->2<!--/n-->/10 (radioactivity and stationary placement)
- *Parameter:* **Repeated themes across all 3 responses**<br>*Value:* 4<br>*Status:* Descriptive
- *Parameter:* **Known methodological limitation**<br>*Value:* Compromised blinding for 2 later percipients<br>*Status:* Critical
- *Parameter:* <!-- claim:s-uap-protocol-version-2 -->**Protocol version**<!-- /claim:s-uap-protocol-version-2 --><br>*Value:* 2.0<br>*Status:* Synchronized

<div align="center">
<a href="assets/diagrams/ecp-validation.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/ecp-validation-mobile.en.svg"><img src="assets/diagrams/ecp-validation.en.svg" width="100%" alt="Ten reference parameters in rows against three percipients P1 to P3: exact, partial, incorrect or no data, with a summary per row. Six of ten parameters have an exact match, two a partial or indirect one, two none (variable radioactivity, stationary placement); the report's summary counts 7, 2 and 1. Descriptive only because blinding was compromised for P2 and P3."></picture></a>

<details><summary>Figure description</summary>

Ten reference parameters in rows, three percipient columns P1 to P3 (exact, partial, incorrect, no data) and a summary. Beacon: 2 exact, 1 partial. System: 3 exact. No consciousness: 3 exact. Terrain: 1 exact. Non-terrestrial: 3 exact. Stationary: 1 incorrect. Temporal navigation: 1 indirect. Biometal: 3 partial. Variable radioactivity: not detected. Courier: 2 exact. Totals: 6 of 10 with an exact match, 2 partial or indirect, 2 without a match; the report's summary counts 7, 2 and 1. Descriptive only because blinding was compromised.

</details>
</div>

**Key metrics.**

- *Metric:* **Percipient count**<br>*Value:* 3<br>*Interpretation:* Small exploratory session
- *Metric:* **All-response repeated themes**<br>*Value:* 4<br>*Interpretation:* <!-- claim:s-uap-themes-4 -->Beacon-like function, larger system, no consciousness, non-terrestrial origin<!-- /claim:s-uap-themes-4 -->
- *Metric:* **Exact-or-partial coverage**<br>*Value:* 9/10<br>*Interpretation:* <!-- claim:s-uap-exact-or-partial-9of10 -->Broad descriptive overlap with disclosed reference<!-- /claim:s-uap-exact-or-partial-9of10 -->; from the report's summary, its own table 4.1 gives <!--n:tab_exact_or_partial-->8<!--/n-->/10
- *Metric:* **Direct contradiction count**<br>*Value:* 1<br>*Interpretation:* <!-- claim:f-track1-experiment-ecp-flight-incorrect -->Flight vs stationary placement<!-- /claim:f-track1-experiment-ecp-flight-incorrect -->
- *Metric:* <!-- claim:f-track1-experiment-ecp-radioactivity-not-detected -->**Undetected reference property**<!-- /claim:f-track1-experiment-ecp-radioactivity-not-detected --><br>*Value:* 1<br>*Interpretation:* Variable radioactivity
- *Metric:* **Later percipients with compromised blinding**<br>*Value:* 2/3<br>*Interpretation:* Limits independent interpretation

The current Track 1 material is strongest where it separates raw percipient records, descriptive overlap analysis, and later validation against disclosed reference data.

The study's own validation report states the limit in one sentence: "These counts are descriptive only and do not establish independent convergence because blinding was compromised for two percipients." <!-- claim:f-track1-experiment-ecp-scoring-post-hoc-no-baseline -->No chance baseline is computed; the ECP protocol carries only an empty true-positive / false-positive template<!-- /claim:f-track1-experiment-ecp-scoring-post-hoc-no-baseline --> (`experiments/protocol_ecp.md`).

## The session and its blinding

In session `ECP-2026-04-04` three percipients assessed the unidentified artifact `UAP-FRAG-001` under the ASRP ECP Protocol v2.0. <!-- claim:f-track1-experiment-ecp-reference-after-responses -->After all assessments were collected, the Program Director disclosed reference data about the object, and the report compares the answers with it.<!-- /claim:f-track1-experiment-ecp-reference-after-responses --> The moderator is the Chief AI Engineer; the reference source is the Program Director.

<div align="center">
<a href="assets/diagrams/blinding-sequence.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/blinding-sequence-mobile.en.svg"><img src="assets/diagrams/blinding-sequence.en.svg" width="100%" alt="Sequence of one group call: the moderator prompts P1 first, then P2 after P1's answer, then P3 after both. P1 is partly blind (saw the object earlier without explanation); P2 and P3 are compromised because they heard earlier answers."></picture></a>

<details><summary>Figure description</summary>

Sequence diagram of one group call with a moderator and three percipients P1, P2, P3, names withheld. The moderator prompts P1 first and receives a raw response; prompts P2 after P1's answer, so P2 heard P1; prompts P3 after both, so P3 heard both. P1 is partly blind (saw the object earlier without explanation); P2 and P3 are compromised. Future sessions must be individual.

</details>
</div>

The percipients are P1, P2 and P3 in the order they answered; names are withheld here. The first one had seen the object earlier without explanation (partial blinding); the other two answered after hearing earlier responses in the same group call. The report concludes that later responses cannot be read as independent observations and that <!-- claim:s-uap-future-sessions-individual -->future sessions must be conducted individually, with control objects, exact timing and a recorded pre-session state.<!-- /claim:s-uap-future-sessions-individual -->

Only this one session exists in the repository; no repeat or individually blinded session is recorded.

## Responses against the reference

The reference the Program Director disclosed after the session <!-- claim:s-uap-reference-description -->describes the object as a navigation beacon (an element of a triangulation navigation system for temporal navigation), part of a large stationary installation<!-- /claim:s-uap-reference-description -->, made of a "biometal" with variable radioactivity, never flown. These are reference statements: no electron-microscope, XRF or gamma report is committed in the repository.

<div align="center">
<a href="assets/diagrams/ecp-agreement.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/ecp-agreement-mobile.en.svg"><img src="assets/diagrams/ecp-agreement.en.svg" width="100%" alt="Eight themes against three percipients P1 to P3: signal function, part of a larger system, no consciousness, non-terrestrial origin, mineral material, upward channel, no danger, dynamic movement; each cell present, partial, absent or contradictory, with an overlap level high, medium or low. Overlap of recorded responses only, not independent convergence."></picture></a>

<details><summary>Figure description</summary>

Eight rows (themes), three columns (P1, P2, P3) with the words present, partial, absent or contradictory, and an overlap level. Signal function: present, partial, present, medium. Part of a larger system: present three times, high. No autonomous consciousness: present three times, high. Non-terrestrial origin: partial, partial, present, medium. Non-standard mineral material: partial three times, medium. Channel upward: present three times, high. No danger: present three times, high. Dynamic movement: contradictory, partial, absent, low. Percipient names are withheld. Blinding was compromised for P2 and P3.

</details>
</div>

The two matrices of the previous README (`charts/ecp_response_agreement_matrix.svg` and `charts/ecp_reference_validation_matrix.svg`) name the percipients in their column heads, so they are redrawn here with P1 to P3; the originals stay in `charts/`.

**Working hypotheses.** The previous README labels each hypothesis; the last column says how to read it.

- *Hypothesis:* **Artifact functions as a signal or navigation component**<br>*Status in the previous README:* Supported<br>*Basis:* Repeated in all 3 responses; exact or partial match to reference<br>*Reading here:* Overlap only; blinding was compromised for 2 of 3, so "supported" is not independent support
- *Hypothesis:* <!-- claim:s-uap-part-of-system-3of3 -->**Artifact is part of a larger system**<!-- /claim:s-uap-part-of-system-3of3 --><br>*Status in the previous README:* Repeated in all responses<br>*Basis:* Exact match in all 3 responses<br>*Reading here:* Repeated theme, descriptive
- *Hypothesis:* <!-- claim:s-uap-non-autonomous-3of3 -->**Artifact is a non-autonomous tool**<!-- /claim:s-uap-non-autonomous-3of3 --><br>*Status in the previous README:* Repeated in all responses<br>*Basis:* Exact match in all 3 responses<br>*Reading here:* Repeated theme, descriptive
- *Hypothesis:* **Artifact origin is non-terrestrial**<br>*Status in the previous README:* Repeated theme<br>*Basis:* <!-- claim:f-track1-experiment-ecp-divergent-details -->Present in all 3 responses, but with divergent details<!-- /claim:f-track1-experiment-ecp-divergent-details --><br>*Reading here:* Details diverge; no independent evidence
- *Hypothesis:* **Material is non-standard and mineral-like**<br>*Status in the previous README:* Partial support<br>*Basis:* <!-- claim:f-track1-experiment-ecp-biometal-partial -->Broad overlap only; precise "biometal" identification absent<!-- /claim:f-track1-experiment-ecp-biometal-partial --><br>*Reading here:* Partial; the AI result points to a fossil-like look
- *Hypothesis:* **Artifact relates to temporal navigation**<br>*Status in the previous README:* Weak indirect support<br>*Basis:* Present only in one percipient's wording<br>*Reading here:* One wording; the origin category rests on a single phrase
- *Hypothesis:* **Artifact has detectable radioactivity via ECP**<br>*Status in the previous README:* Not supported<br>*Basis:* No percipient detected it<br>*Reading here:* Not supported

The report calls ECP "a structured hypothesis-generation tool within the ASRP research framework, not standalone validation".

## AI and computer-vision results

A <!--n:pipeline_stages-->10<!--/n-->-stage pipeline (`pipeline/`) <!-- claim:f-track1-experiment-ai-pipeline-runnable-code -->runs on one photograph of the artifact: preprocessing, detection (Grounding DINO), segmentation (SAM2), features (DINOv2), material families (SigLIP2), two anomaly detectors (EfficientAD, CLIP) and depth (Depth-Anything), then a report stage.<!-- /claim:f-track1-experiment-ai-pipeline-runnable-code --> <!--n:pipeline_outputs-->9<!--/n--> JSON files with its stage outputs are committed in `data/processed/`; the <!--n:control_outputs-->2<!--/n--> other JSON files there are results of the control test of 2026-04-09. <!-- claim:f-track1-experiment-ai-source-photo-missing -->The original source photograph `data/raw/UAP-FRAG-001.jpg` is not in the repository (Issue #4)<!-- /claim:f-track1-experiment-ai-source-photo-missing -->; a copy sits in `data/raw/control-images/`.

**Key AI findings.**

- *Finding:* **Biological/coral material family**<br>*Confidence:* 0.98 sigmoid (cropped image)<br>*Method:* SigLIP2<br>*Report:* [AI-2026-04-07-001](../reports/ai_reports/AI-2026-04-07-001.md)
- *Finding:* <!-- claim:f-track1-experiment-llm-visual-fossil-echinoid -->**Sea urchin fossil (Cidaridae) visual match**<!-- /claim:f-track1-experiment-llm-visual-fossil-echinoid --><br>*Confidence:* High<br>*Method:* LLM visual<br>*Report:* [AI-2026-04-07-001-llm](../reports/ai_reports/AI-2026-04-07-001-llm-visual.md)
- *Finding:* <!-- claim:s-uap-no-surface-anomalies -->**No surface anomalies detected**<br>*Confidence:* Expected; not a calibrated test (the EfficientAD stage is a gradient placeholder without an anomaly threshold)<!-- /claim:s-uap-no-surface-anomalies --><br>*Method:* EfficientAD + CLIP<br>*Report:* [AI-2026-04-07-001](../reports/ai_reports/AI-2026-04-07-001.md)
- *Finding:* **<!-- claim:f-track1-experiment-ai-cross-method-convergence -->Converges with ECP data ("coral-like")<!-- /claim:f-track1-experiment-ai-cross-method-convergence -->**, as the AI report states<br>*Confidence:* Cross-method; the word "coral" occurs in one of the three answers<br>*Method:* AI + ECP<br>*Report:* [Cross-comparison](../analysis/cross_comparison.md)

> **Limitation:** <!-- claim:s-uap-rgb-limitation -->RGB analysis cannot determine chemical composition, alloy type, or radioactivity.<!-- /claim:s-uap-rgb-limitation --> See [AI Protocol v3.1](../experiments/protocol_ai.md#limitations--ограничения).

**The 0.98 is a crop score; the full photograph scores 0.89.** The 0.98 belongs to the cropped artifact image at pipeline stage 5. The control test of 2026-04-09 (`reports/ai_reports/AI-2026-04-09-control-test.md`) <!-- claim:f-track1-experiment-ai-siglip-full-photo-0-89 -->re-scored the full photograph: <!--n:score_full4-->0.8912<!--/n-->.<!-- /claim:f-track1-experiment-ai-siglip-full-photo-0-89 --> It compared the artifact with <!--n:control_images-->13<!--/n--> <!-- claim:f-track1-experiment-ai-control-design -->control images in three groups (similar echinoid fossils, dissimilar biological specimens, non-biological objects)<!-- /claim:f-track1-experiment-ai-control-design -->. Against the <!--n:control_n_similar-->5<!--/n--> similar fossils (mean <!--n:fossil_mean-->0.7320<!--/n-->, standard deviation <!--n:fossil_std-->0.1738<!--/n-->) <!-- claim:f-track1-experiment-ai-control-within-fossil-range -->the artifact has Z = <!--n:fossil_z-->0.916<!--/n-->, the <!--n:fossil_pct-->80<!--/n-->th percentile, so it is not statistically distinguishable from them<!-- /claim:f-track1-experiment-ai-control-within-fossil-range -->; <!-- claim:s-uap-control-nearest-and-negatives -->the nearest dark fossil scores <!--n:score_nearest_fossil-->0.9870<!--/n-->, above the artifact. It lies far above the non-biological negative controls (maximum <!--n:score_max_negative-->0.023<!--/n-->).<!-- /claim:s-uap-control-nearest-and-negatives --> <!-- claim:f-track1-experiment-ai-control-limitations -->The test lists five limitations (small sample, mixed image sources, no identical-condition controls, one model, RGB only)<!-- /claim:f-track1-experiment-ai-control-limitations --> and ends: "The control test neither confirms nor excludes anomalous origin." <!-- claim:s-uap-lab-analysis-absent -->Laboratory analysis (SEM-EDS, XRF, gamma spectroscopy) is recommended and not in the repository.<!-- /claim:s-uap-lab-analysis-absent -->

<div align="center">
<a href="assets/diagrams/ai-control.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/ai-control-mobile.en.svg"><img src="assets/diagrams/ai-control.en.svg" width="100%" alt="Dot plot of the SigLIP2 bio/organic score from 0 to 1: the artifact's cropped image at 0.98, a different input, and its full photograph at 0.89 inside the band of the mean of five similar fossils plus or minus one standard deviation; similar fossils A1 to A6, dissimilar biological B1 to B5 and non-biological C1 and C2 below."></picture></a>

<details><summary>Figure description</summary>

Dot plot of the SigLIP2 bio/organic score from 0 to 1 in five lanes. Artifact, cropped photo from pipeline stage 5: 0.98, a different input. Artifact, full photograph from the control test: 0.89. Similar fossils A1 to A6 range from 0.44 to 0.996, the nearest dark fossil scores 0.9870. Dissimilar biological specimens score up to 0.209; non-biological controls up to 0.0226. A band marks the mean of the five similar fossils, 0.7320, plus or minus one standard deviation, 0.1738; the full photo lies inside it (Z=0.916). The test neither confirms nor excludes anomalous origin.

</details>
</div>

The previous README states the visual finding as "Biological/coral material family" with confidence 0.98 and says the AI result "converges" with the percipients' "coral-like"; given the blinding and the control test, <!-- claim:s-uap-ai-result-appearance-only -->read both as description of appearance, not as evidence of origin or composition.<!-- /claim:s-uap-ai-result-appearance-only -->

## Timeline

<div align="center">
<a href="assets/diagrams/timeline.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/timeline-mobile.en.svg"><img src="assets/diagrams/timeline.en.svg" width="100%" alt="Timeline in two lanes. Upper lane to scale, April to July 2026: first commit 2026-04-01, ECP session 2026-04-04, validation report 2026-04-06, AI report 2026-04-07, control test 2026-04-09, FBI claim 2026-04-19, PURSUE releases 2026-05-08 and 2026-05-22, last commit before the showcase 2026-07-18. Lower lane, dates the archives record: 1989, 2004, 2021-09-28, 2025-12-09."></picture></a>

<details><summary>Figure description</summary>

Two lanes. Upper lane to scale, 2026-04-01 to 2026-07-18: 2026-04-01 First commit of the repository; 2026-04-04 ECP session ECP-2026-04-04, three percipients; 2026-04-06 Validation report: reference compared with responses; 2026-04-07 AI report: segmentation, SigLIP2, anomaly, depth; 2026-04-09 AI control test: full photo, 13 controls; 2026-04-19 FBI consolidation claim (recap; unverified); 2026-05-08 PURSUE Release 01: 161 records; 2026-05-22 PURSUE Release 02: 64 records; 2026-07-18 Last commit before the showcase. Lower lane not to scale, dates the archives record: 1989 Lazar appearances begin (corpus 1989-2026); 2004 JINR+LLNL element 115 synthesis published (Phys. Rev. C); 2021-09-28 Dubna interview recorded; 2025-12-09 Dubna interview published.

</details>
</div>

## Original diagrams

The previous README drew four Mermaid diagrams for Track 1; each is redrawn below as an SVG, with a link to the original PNG.

**Research overview** (end-to-end pipeline map):

<picture><source media="(max-width: 600px)" srcset="assets/diagrams/overview-pipeline-mobile.en.svg"><img src="assets/diagrams/overview-pipeline.en.svg" width="100%" alt="overview pipeline"></picture>

<details><summary>Figure description</summary>

Flow diagram. UAP-FRAG-001 artifact imagery feeds three branches: AI visual and material analysis leading to material and structure hypotheses; archival and comparative analysis leading to context and provenance hypotheses; and ECP percipient sessions leading to three recorded percipient reports, cross-response comparison and reference validation. All three branches meet in the cross-pipeline synthesis.

</details>

Original figure: [`charts/mermaid/root_1.png`](../charts/mermaid/root_1.png) (Mermaid: [`root_1.mmd`](../charts/mermaid/root_1.mmd))

**Evidence synthesis flow:**

<picture><source media="(max-width: 600px)" srcset="assets/diagrams/evidence-flow-mobile.en.svg"><img src="assets/diagrams/evidence-flow.en.svg" width="100%" alt="evidence flow"></picture>

<details><summary>Figure description</summary>

Flow diagram, left to right. Raw percipient statements become normalized themes, then cross-response agreement, then reference validation, then repository-level hypotheses. A second path runs from the raw statements through the primary reports into the cross-response agreement.

</details>

Original figure: [`charts/mermaid/root_3.png`](../charts/mermaid/root_3.png) (Mermaid: [`root_3.mmd`](../charts/mermaid/root_3.mmd))

**AI pipeline summary:**

<picture><source media="(max-width: 600px)" srcset="assets/diagrams/ai-pipeline-mobile.en.svg"><img src="assets/diagrams/ai-pipeline.en.svg" width="100%" alt="ai pipeline"></picture>

<details><summary>Figure description</summary>

Flow diagram, left to right. The input photo is segmented (IoU 0.977). The segment goes to three methods: SigLIP2 (coral or sea urchin fossil, 0.98 sigmoid), EfficientAD (no surface anomalies) and Depth Anything (relative depth map). SigLIP2 feeds the LLM visual step (Cidaridae match), which leads to the box cross-method convergence, AI plus ECP: coral-like.

</details>

Original figure: [`charts/mermaid/root_4.png`](../charts/mermaid/root_4.png) (Mermaid: [`root_4.mmd`](../charts/mermaid/root_4.mmd))

**Timeline:**

<picture><source media="(max-width: 600px)" srcset="assets/diagrams/timeline-flow-mobile.en.svg"><img src="assets/diagrams/timeline-flow.en.svg" width="100%" alt="timeline flow"></picture>

<details><summary>Figure description</summary>

Chain of six steps, left to right: ECP session 2026-04-04, cross-comparison 2026-04-06, validation 2026-04-06, AI pipeline 2026-04-07, LLM analysis 2026-04-07, report published 2026-04-07. The first and the last are marked.

</details>

Original figure: [`charts/mermaid/root_5.png`](../charts/mermaid/root_5.png) (Mermaid: [`root_5.mmd`](../charts/mermaid/root_5.mmd))

The fifth diagram of the previous README, the session blinding sequence (`charts/mermaid/retry_1.png`), names the percipients; it is redrawn above without names.

## Research pipelines

| Pipeline | Description | Status |
|---|---|---|
| **AI Analysis** | Computer vision, material estimation | Active |
| **Archival** | Database comparison, pattern matching | Active |
| **ECP** | Human perception protocols | Active |

"Active" is the previous README's word. <!-- claim:s-uap-only-ai-is-code -->Of the three, only the AI pipeline exists as code with committed outputs; the ECP side is one session.<!-- /claim:s-uap-only-ai-is-code -->

## Where the Track 1 files are

| Piece | What it is |
|---|---|
| [Cross Comparison](../analysis/cross_comparison.md) | Detailed descriptive overlap analysis |
| [Validation Report](../analysis/ecp_validation_report.md) | Parameter-level check against the disclosed reference |
| [Percipient Reports](../reports/percipient_reports/) | Primary session records (<!--n:percipient_reports-->3<!--/n--> reports; contain participant names and personal impressions) |
| [AI Analysis Reports](../reports/ai_reports/) | AI visual and material analysis results (<!--n:ai_reports-->3<!--/n--> reports) |
| [AI Report: CV Pipeline](../reports/ai_reports/AI-2026-04-07-001.md) | Segmentation, SigLIP2, anomaly detection, depth |
| [AI Report: LLM Visual](../reports/ai_reports/AI-2026-04-07-001-llm-visual.md) | LLM-based visual identification |
| [AI Report: Control Test](../reports/ai_reports/AI-2026-04-09-control-test.md) | SigLIP2 control validation with 14 reference images |
| [ECP Protocol](../experiments/protocol_ecp.md) | Percipient session protocol v2.0 |
| [AI Protocol](../experiments/protocol_ai.md) | AI analysis pipeline protocol v3.1 |
