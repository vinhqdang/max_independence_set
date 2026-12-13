# Revision notes

State of the manuscript in `paper/` after the second round of work.

* `paper/cascade-mis.tex` builds with `make` in `paper/` (needs `elsarticle`).
* `paper/response-letter.tex` lists every reviewer point, what changed and what is
  still open.
* New experiments are in `results/revision.jsonl`, produced by
  `scripts/revision_bench.py` and tabulated by `scripts/revision_tables.py`.
* `results/instance_checksums.sha256` has SHA-256 of every instance file used.

Open items (also in the response letter): no baseline newer than 2019 has been
run; no baseline has been run on the independent Delaunay graphs; BHOSLIB kernel
statistics were not measured; bibliographic details of the InfVC and the two
arXiv entries should be checked.

## Submission record

Submitted to the European Journal of Operational Research on 4 November 2026
(manuscript built from the commit that follows `9c70c82`).

Title, abstract and keywords as in `paper/cascade-mis.tex`; highlights in
`paper/highlights.txt`; cover letter in `paper/cover-letter.txt`.

If the journal asks for a revision, in this order:
1. Run ReduMIS, FastVC and InfVC on the independent Delaunay graphs
   (`results/instance_checksums.sha256` lists the files; seeds 1-6 and DIMACS10).
2. Add InfVC to the main benchmark under the same rules.
3. Check the InfVC author list and the two arXiv entries in `paper/refs.bib`.

## EJOR technical check (5 November 2026)

Sent back for: (1) more than 35 pages at 1.5 line spacing, (2) more than 5 keywords.
Resubmitted version: `paper/cascade-mis.tex` is 30 pages at 1.5 spacing (11 pt, A4, 2.5 cm
margins, references included) with 5 keywords. Material that does not fit is in
`paper/supplement.tex` (19 pages): proofs of the standard reduction rules, per-family tables,
convergence, exact solvers, replication, other parameters, implementation notes and the
instance appendices. Build the main file first, then the supplement (it cross-references the
main file's labels through `xr`).

Resubmitted to EJOR after the technical check (EJOR-D-26-05254) on 5 November 2026:
main manuscript (30 pp) plus supplement (19 pp), 5 keywords. Next step is the editor's
scientific assessment; the open items above (InfVC, baselines on the independent Delaunay
graphs) still apply.

## EJOR outcome (reported 7 November 2026)

EJOR-D-26-05254 was desk-rejected. The editor's stated reason was fit: the paper is better
suited to a computing-oriented journal than to EJOR. No scientific assessment was made, so
there are no new reviewer comments.

Next: transfer to a computing / operations-research journal (named by the author as
"Computers and Operations Research"; note that the first submission, CAOR-D-26-02865, was
rejected by that journal on 23 September 2026 reviews, so confirm whether this is the same
journal or a different one before reformatting).

Submission history:

| date | journal | reference | outcome |
| --- | --- | --- | --- |
| 23 Sep 2026 | Computers & Operations Research | CAOR-D-26-02865 | rejected after review (four reports) |
| 4 Nov 2026 | European Journal of Operational Research | EJOR-D-26-05254 | sent back at technical check (35 pages at 1.5 spacing, 3-5 keywords) |
| 5 Nov 2026 | European Journal of Operational Research | EJOR-D-26-05254 | resubmitted, 30 pp + 19 pp supplement, 5 keywords |
| 7 Nov 2026 | European Journal of Operational Research | EJOR-D-26-05254 | desk-rejected on fit (editor: better suited to a computing journal) |

The EJOR-format manuscript (30 pages, 5 keywords, separate supplement) and the response
letter remain valid for a new target; only the journal name in `\journal{}`, the cover letter
and the highlights/keyword limits need checking against the new guide for authors.

## Computational Optimization and Applications (Springer), 7 November 2026

The target is *Computational Optimization and Applications* (the author's clarification: not
Computers & Operations Research, which already rejected the paper). Springer Nature template
(`sn-jnl`, numbered references, `sn-mathphys-num`).

* Main manuscript: `paper/cascade-mis-coap.tex` (27 pp). Abstract 167 words (limit 150-250),
  5 keywords (limit 4-6), declarations section before the references, AI use documented in
  Section 5.1 (Methods), supplement cited as Online Resource 1.
* Online Resource 1: `paper/supplement-coap.tex` (19 pp; build the main file first).
* Cover letter: `paper/cover-letter-coap.txt`.
* The Elsevier-format files (`cascade-mis.tex`, `supplement.tex`) are kept for reference.
* Springer wants editable source: submit the `.tex`, `sn-jnl.cls`, `sn-mathphys-num.bst`,
  `refs.bib`/`.bbl`, tables, figures and the compiled PDF.

Submission history addendum:

| date | journal | outcome |
| --- | --- | --- |
| 7 Nov 2026 | Computational Optimization and Applications | submitted (Springer Nature template, 27 pp + Online Resource 1, 19 pp) |

Submitted to Computational Optimization and Applications on 7 November 2026. Next step: the
editor's decision. If reviewers ask for it: run ReduMIS, FastVC and InfVC on the independent
Delaunay graphs (checksums in `results/instance_checksums.sha256`), add InfVC to the main
benchmark, and check the InfVC author list and the two arXiv entries in `paper/refs.bib`.

## COAP outcome (reported 11 December 2026)

Computational Optimization and Applications declined the manuscript without review. The
handling editor (William Hager) wrote that after five unsuccessful attempts over a month he
could not find a reviewer, and returned the paper so it can go elsewhere. There are no
reviewer reports, so nothing in the manuscript was assessed or criticised.

Submission history (complete):

| date | journal | reference | outcome |
| --- | --- | --- | --- |
| 23 Sep 2026 | Computers & Operations Research | CAOR-D-26-02865 | rejected after review (four reports) |
| 4 Nov 2026 | European Journal of Operational Research | EJOR-D-26-05254 | sent back at technical check (page limit, keywords) |
| 5 Nov 2026 | European Journal of Operational Research | EJOR-D-26-05254 | resubmitted; desk-rejected 7 Nov on fit (editor: better suited to a computing journal) |
| 7 Nov 2026 | Computational Optimization and Applications | - | submitted |
| 11 Dec 2026 | Computational Optimization and Applications | - | returned without review: no reviewer could be found after five invitations |

The Springer-format files (`paper/cascade-mis-coap.tex`, `paper/supplement-coap.tex`) can be
reused for another Springer journal with only the cover letter changed.

## Journal of Heuristics (Springer), prepared 11 December 2026

Same Springer Nature template as COAP, switched to author-year references (`sn-mathphys-ay`,
alphabetical reference list) as the journal requires, and the declarations heading renamed
"Statements and Declarations" with the compliance-with-ethical-standards item.

* Main manuscript: `paper/cascade-mis-joh.tex` (27 pp).
* Online Resource 1: `paper/supplement-joh.tex` (19 pp; build the main file first).
* Cover letter: `paper/cover-letter-joh.txt` (states the three earlier outcomes).
* Author contributions and competing interests must also be entered in the submission form.

Submitted to the Journal of Heuristics on 11 December 2026 (27 pp + Online Resource 1, 19 pp).

| date | journal | outcome |
| --- | --- | --- |
| 11 Dec 2026 | Journal of Heuristics | submitted |

## Journal of Heuristics outcome (reported 12 December 2026)

Rejected by the editor (Manuel Laguna) without reviewer reports: "if published, would only be
of marginal interest to the readership". A transfer to another Springer journal was offered;
the email did not name one.

| date | journal | outcome |
| --- | --- | --- |
| 12 Dec 2026 | Journal of Heuristics | rejected by the editor (marginal interest), transfer offered |

Pattern across four venues: one review (CAOR) found the contribution not distinct from prior
work; the other three did not reach review (scope, no reviewers, marginal interest). The
recurring issue is the size of the contribution over Borowitz et al. (2025), not formatting.

## Round 2 experiments: pre-registered plan (12 December 2026, written before the runs)

Question: does Cascade's lead on Delaunay graphs hold on independent graphs and against a
2025 solver? Same machine (4-core Xeon, cloud container), three single-threaded runs at a
time, 60 s wall-clock budget, every solver on the same files (SHA-256 verified against
`results/instance_checksums.sha256`).

* Solvers: Cascade, ReduMIS (KaMIS 2e4b386), FastVC (LibMVC cbcbd53), InfVC (authors'
  released executable, github.com/yiyuanwang1988/InfVC 29e1413; it prints the cover size
  and checks it itself, so its values are marked unverified).
* E1 (Delaunay): 17 graphs - generator seeds 1-6 at 2^16 and 2^18, seeds 1-3 at 2^20, and
  DIMACS10 delaunay_n16/n18/n20 - with solver seeds 1, 2, 3.
* E2 (main benchmark on this machine): the other 24 instances of the 27, solver seed 1.
* Primary test, fixed in advance: per graph, the mean over solver seeds; paired Wilcoxon
  signed-rank test over the 17 Delaunay graphs on relative gaps to the best mean, Cascade
  against each baseline, Holm-corrected over three comparisons, alpha = 0.05. The Delaunay
  claim survives only if Cascade is significantly ahead of every baseline. Whatever the
  outcome, the result is reported.
* Smoke test before the runs (10 s, del16): InfVC 20654, Cascade 20647, FastVC 20633,
  ReduMIS 20617. Not part of the results.

### Round 2, E1 result (13 December 2026)

Correction to the plan above: the Delaunay set has 18 graphs, not 17 (6 at 2^16, 6 at 2^18,
3 at 2^20, 3 DIMACS10); the count was written wrongly before the runs, and the test uses all 18.

Pre-registered test (mean over three seeds, relative gaps, Holm over three baselines):

| Cascade vs | win | tie | loss | p_Holm |
| --- | --- | --- | --- | --- |
| ReduMIS | 18 | 0 | 0 | 2e-5 |
| FastVC | 18 | 0 | 0 | 2e-5 |
| InfVC | 0 | 0 | 18 | 2e-5 |

InfVC has the best mean on all 18 graphs; Cascade is second on all 18 (mean gap 0.040% to
InfVC), ahead of FastVC (0.123%) and ReduMIS (0.761%). The claim "ahead of every solver on
Delaunay graphs" is refuted by the 2025 baseline. InfVC overran the budget slightly on the
2^20 graphs (about 63 s against 60 s). Raw runs: `results/round2_delaunay.csv`.

### Round 2, E2 and fairness check (13 December 2026)

E2 (27-instance benchmark, all four solvers on one machine, seed 1; `results/round2_main.csv`):
InfVC best on 22 instances, mean gap 0.068% over the 26 instances all four solved (ReduMIS
returned nothing on soc-pokec); FastVC 0.223%, ReduMIS 0.365%, Cascade 0.519%. Cascade vs
InfVC: 2 wins (roadNet-CA +21, as-skitter +6), 13 ties, 11 losses, p_Holm = 0.032. Cascade vs
ReduMIS and FastVC: not significant (p_Holm = 0.32).

Fairness check (`results/round2_cascade66.csv`): InfVC ran slightly over budget (median 61.5 s,
max 65.9 s on the Delaunay set). Cascade rerun at 66 s on all 18 Delaunay graphs, three seeds:
mean improvement 0.0002%, still behind InfVC on all 18, mean gap unchanged (0.040%).

## Operations Research Forum (Springer), prepared 13 December 2026

Transfer from the Journal of Heuristics. Springer Nature template with numbered citations in
square brackets and the Springer Basic reference list (`sn-basic.bst` with
`\setcitestyle{numbers,square}`), MSC codes 90C27, 90C59, 05C69, 05C85, "Statements and
Declarations". The round-2 results are integrated: new abstract (207 words), Section 5
"Comparison with a 2025 solver and on independent Delaunay graphs" replacing the
Cascade-only Delaunay table, revised threats and conclusions.

* Main manuscript: `paper/cascade-mis-orf.tex` (29 pp); Online Resource 1:
  `paper/supplement-orf.tex` (19 pp); cover letter: `paper/cover-letter-orf.txt`.

Submitted to Operations Research Forum, Special Issue on Network Models and Applications
(guest editors V. A. Kalyagin, G. M. Neshchetkin, P. M. Pardalos; deadline 31 December 2026),
on 13 December 2026: 29 pp + Online Resource 1 (19 pp), with the round-2 InfVC comparison.

| date | journal | outcome |
| --- | --- | --- |
| 13 Dec 2026 | Operations Research Forum (SI Network Models and Applications) | submitted |
