# Acme validation and provenance

Reviewer-only material. **Do not ingest this directory or give its rubrics and
answer keys to the tested agent.** The shared setup procedure is the
[Acme journey](../README.md). The scenario date is **22 January 2027**, regardless
of the execution date. These are development exercises, not held-out benchmarks
or evidence of a passing release.

## Choose a review

| Review | Material |
| --- | --- |
| Organization knowledge, assistants and collaborative Bid journey | [Manual journey rubric](manual-journey.md) |
| Tender eligibility answers | [Three-case dataset](dataset-public-tender-response.json) and [ground truth](GROUND-TRUTH.md) |
| Wiki/document evidence selection | [20-case W0 pilot](dataset-wiki-pilot.json), [one-case smoke subset](dataset-w0-smoke.json) and [evidence manifest](wiki-pilot-evidence.json) |
| Autonomous delivery of real files and human decision handoff | [Tender deliverables exercise](tender-deliverables/README.md) |

Only the selected question or canonical user prompt goes to the tested agent.
Keep expected answers, forbidden claims, source selection, scores and run artifacts
outside its knowledge. Record reception in the existing issue or PR, not among
importable files. A judge score alone does not establish correct tool use.

## W0 Wiki pilot

Use the seven Markdown files in
[project documents](../teams/bid/projects/nova-doc-2027/documents/) and all 24 pages in
[project Wiki](../teams/bid/projects/nova-doc-2027/wiki/). The staffing CSV, organization
references, organization Wiki, Cyber workbook and Bid playbook are outside W0.
Publish the pilot pages separately with Wiki read access for the tested agent;
this collection is not the four-page organization bundle. Superseded decisions
remain published historical pages. Repository links do not establish native Wiki
navigation; W7 remains deferred.

The 20 questions cover six Wiki-only, four document-only, six combined, two
conflicting and two unanswerable cases. Authority and explicit supersession set
precedence, not search rank or the mere fact that a page is newer. A procedure
cannot issue a certificate, approve a price, reserve a person or create a reference.

The manifest retains 31 frozen source hashes, target titles, supporting passages,
forbidden claims and fixed lexical queries. All source paths are relative to
`acme/`. Reorganization changes paths only; source bytes, hashes, dataset identities
and answers are retained. Published identities/revisions remain null until an
authorized load binds them to the actual content. Verify that binding before
measuring retrieval or citation support. Review all answers and exported traces,
distinguishing source selection, retrieval and interpretation. Extending to about
300 distinct pages remains gated on pilot protocol validation.

On 22 December 2026, Wiki pages 01, 04 and 05 were translated to English, and the
French descriptions in pages 03 and 06 were translated. Business facts, authorities
and dates were unchanged. The manifest identifies that revised snapshot; dataset
version 1.0.1 also aligns the supplier name to Acme. Questions remain bilingual.
Earlier evaluation results do not carry over automatically.

## Provenance and rights

The pre-existing source files identify the organisations, people, projects and
identifiers as fictional. Their authorship and licensing were not independently
verified during W0 preparation; no redistribution licence for them is inferred
from the word “synthetic”. Their business facts are retained; the fictional supplier
name is aligned to Acme as described above.

The 24 Wiki pages were newly authored by the Codex assistant on 23 November 2026
for this requested synthetic evaluation scenario, using the pre-existing tender
prose as context. They are invented internal practices, not actual Acme, Thales,
NMA or Fred company policies, and contain no imported private company material.
They do not claim scientific benchmark provenance or a third-party licence.
Confirm applicable rights before redistributing the assembled corpus.

The initial organization introduction and two team documents were authored by the
Codex assistant on 22 December 2026. On 23 December, the organization introduction
was expanded into five references, four organization Wiki pages and a six-sheet
workbook. They describe the same fictional company without changing the frozen
pilot sources or supplying new eligibility evidence. The January 2027 workbook
findings are invented exercises, not real CVEs or a live vulnerability feed. Its
evidence register distinguishes supplied text, synthetic summaries and described
records whose underlying attachments are absent.

Public sources informed the structure: GitLab's
[onboarding handbook](https://handbook.gitlab.com/handbook/company/culture/all-remote/onboarding/),
[communication practices](https://handbook.gitlab.com/handbook/communication/) and
[security handbook](https://handbook.gitlab.com/handbook/security/), and
[Thoughtworks' company presentation](https://www.thoughtworks.com/about-us).
The original Acme cyber practices are grouped by the six NIST CSF 2.0 functions;
see [NIST organizational profiles](https://www.nist.gov/cyberframework/profiles).
[CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and
[FIRST EPSS](https://www.first.org/epss/) are reference sources for the operating
model, not sources of the invented finding rows. No external handbook or licensed
ISO control catalogue is reproduced. Response targets and status assessments are
fictional Acme choices, not a compliance determination, audit or certification.

[Acme journey](../README.md) · [General evaluation workflow](../../docs/architecture/03-evaluation.md)
