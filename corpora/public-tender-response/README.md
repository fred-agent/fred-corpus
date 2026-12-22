# Public Tender Response

Fictional NOVA-DOC tender-response corpus: buyer requirements and supplier evidence in
`source/`, complemented by internal Acme procedures and decisions in `wiki/`.
The scenario is fixed at **22 January 2027**, regardless of the execution date.

## Content and intended use

- `source/`: documentary evidence. The W0 pilot uses the seven Markdown documents
  below; the staffing CSV remains available for other workflows, outside W0.
- `organization/` and `team/`: short English introductions and working practices for
  the [manual bid journey](../../use-cases/collaborative-bid-process/README.md).
  These fictional additions are outside the frozen W0 pilot and its evidence manifest.
- `wiki/`: 24 distinct French/English pages authored for the W0 pilot. They describe
  fictional internal practices, with dated authority, scope and active or superseded
  decisions in the body. Native Fred headers contain `type`, `description` and `tags`.
  All 24 pages are intended to be published in the test space, with the tested agent
  granted read access (mode `read`). A superseded decision remains a published historical
  page; its content status is not a draft/publication flag. This repository does not
  establish that publication has occurred.
- `validation/`: evaluation material, including the existing development dataset
  `dataset-public-tender-response.json`. Never ingest this directory, answer keys,
  expected sources, scoring instructions or run artifacts into documents or Wiki;
  keep them inaccessible to the tested agent. Existing ground truth is development
  material, not independent held-out evidence.

Load only the selected source documents into the document collection and only the
Wiki page files into the Wiki. Do not ingest this README or recursively ingest the
whole corpus directory. Wiki procedures complement evidence: they do not issue a
certificate, approve a price, reserve a person or create a customer reference.
Authority and explicit supersession determine precedence, not search rank or the
mere fact that a page is newer.

The pilot content must be frozen before independent evaluation questions are
worded. Retain content hashes outside the agent context. Extension to approximately
300 genuinely distinct pages, including long pages, is gated on pilot protocol
validation; these 24 pages do not claim to establish retrieval quality at that scale.
No model evaluation, ingestion or campaign result is supplied by this corpus update.

The independently worded [W0 pilot dataset](validation/dataset-wiki-pilot.json)
contains 20 questions: 6 Wiki-only, 4 document-only, 6 requiring both, 2 explicit
conflicts and 2 unanswerable cases. Its [evidence manifest](validation/wiki-pilot-evidence.json)
records all 31 frozen content hashes, H1 target titles, supporting passages,
forbidden claims and fixed lexical queries for inspecting existing evaluator exports.
Published identities/revisions are intentionally null until an authorised load;
bind them to the loaded content before measuring retrieval or citation support.
Relative `.md` links are repository navigation, not a claim that native Wiki links
work (W7 remains deferred). These are development pilot artifacts, not a held-out
set or a quality result; only question inputs belong in the tested agent context.
For a later authorised run, use the evaluator's existing custom criteria to assess
required facts and qualifications against `expected_output`, unsupported claims
against the manifest, citation support and explicit abstention. Review all 20
answers and their exported traces manually; distinguish source selection, evidence
retrieval and interpretation. A judge score alone does not establish these outcomes.

## Source documents

| File under `source/` | Content |
|---|---|
| `01-consultation-overview.md` | Buyer, dates, scope and submission rules |
| `02-technical-requirements.md` | Numbered functional and non-functional requirements |
| `03-evaluation-and-elimination.md` | Scoring and elimination rules |
| `04-buyer-clarifications.md` | Formal answers superseding conflicting initial text |
| `05-candidate-capabilities.md` | Candidate's current product and delivery capabilities |
| `06-references-and-evidence.md` | References, certifications and evidence dates |
| `07-staffing-plan.csv` | Proposed people, experience and availability; outside W0 |
| `08-commercial-estimate.md` | Estimate, assumptions and exclusions |

The Wiki's starting point is [the bid room](wiki/01-bid-room.md). Its pages cover
proof intake, certificate/reference checks, resource and price release, migration
readiness and reconciliation, retention decisions, delivery replanning, security,
accessibility and submission. Demo, training, incident-exercise and visitor pages
supply distinct adjacent contexts rather than copies of tender answers.

The [manual bid demo](../../use-cases/collaborative-bid-process/README.md#english-demo-material)
starts with short organization/team documents and the eight project source files. Seven
English Wiki pages remain available for a later detailed exercise. On 22 December 2026,
pages 01, 04 and 05 were translated
from French, and the French descriptions in pages 03 and 06 were translated. Business facts,
authorities and scenario dates are unchanged. The evidence manifest identifies the revised
source snapshot and updates its titles, passages and hashes. Dataset version 1.0.1
also aligns the fictional organization name to Acme in sources,
questions and expected answers. Questions remain bilingual; comparisons with the original
snapshot must account for the language and naming changes. No previous evaluation result carries over automatically.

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

The three documents in `organization/` and `team/` were authored by the Codex assistant
on 22 December 2026 for the manual three-person demo. They describe the same fictional
company and add simple internal working practices, without supplying new tender evidence
or changing the frozen pilot sources.

For the broader deliverable-production workflow, see the existing
[end-to-end scenario](../../use-cases/reliable-tender-work-completion/).

[Usage guide](../../docs/architecture/README.md)
