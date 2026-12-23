# Acme: replay the demo on Weaver C1 (S3NS)

Start with the small Acme demo, add its company and Bid documents, describe the
team's reusable way of working, then apply it when NOVA-DOC arrives. Three
colleagues prepare the bid through the UI. Validate that experience before
exporting and reimporting the completed workspace. This is Dimi and Sébastien's
single roadmap for recreating the Docker demo on C1 and continuing it there.

## Roadmap and current handover

| Step | Operator / account | Result to obtain on C1 |
| --- | --- | --- |
| 1 | Sébastien / platform setup, then Alice | Four accounts, Acme, Bid and Cybersecurity; exact grants below; working models and ingestion |
| 2 | Alice, then Léa | Six organization files, four Wiki pages, Acme Guide; questions work from Acme and Bid |
| 3 | Léa | Two team documents in Bid Handbook; Bid Assistant |
| 4 | Léa | Lightweight Bid reviewed and published, with the agreed decisions below |
| 5 | Léa | NOVA-DOC 2027, three collaborators, eight tender files |
| 6 | Léa | Published process associated; four business roles assigned to three people |
| 7 | Léa, Elena, Marta | Shared deliverables, security decision and final submission decision; simulated only |
| 8 | Setup operator and reviewers | Separate export/restore exercise, after the manual journey |

**Docker handover, 23 December 2026:** Dimi confirmed organization Wiki import,
Acme Guide availability, and the workbook answer from both Alice in Acme and Léa
in Bid after reingestion. Bid Assistant is created and reads the team documents.
Lightweight Bid is published with Commercial Approver owning the final decision.
The next step is **5: create NOVA-DOC 2027**; project creation and execution have
not been confirmed. These observations are not C1 acceptance results.

On C1, replay steps 1–4 before continuing at step 5. Check the deployed release
includes the organization-agent, Wiki-import, Excel-extraction and no-progress
loop fixes. The separate fixes for project-only process tools and unified document
citations still need deployment and verification; do not assume they are present.

## Find the material

This folder contains the whole Acme scenario. Paths mirror the Fred destination;
`documents/` and `wiki/` contain only the files for that destination.

| Folder | Destination or use |
| --- | --- |
| [organization/documents/](organization/documents/) | Acme > Documents > About Acme: five references and the Cyber workbook |
| [organization/wiki/](organization/wiki/) | Acme > Wiki: four pages, packed and imported together |
| [organization/agents/](organization/agents/) | Acme Guide instructions |
| [teams/bid/documents/](teams/bid/documents/) | Bid > Documents > Bid Handbook: handbook and checklist |
| [teams/bid/agents/](teams/bid/agents/) | Bid Assistant instructions |
| [teams/bid/processes/](teams/bid/processes/) | Lightweight Bid: prompt for the process editor |
| [teams/bid/projects/nova-doc-2027/documents/](teams/bid/projects/nova-doc-2027/documents/) | NOVA-DOC 2027 > Documents > Tender Documents: eight files |
| [teams/bid/projects/nova-doc-2027/wiki/](teams/bid/projects/nova-doc-2027/wiki/) | Optional detailed Wiki exercise; not part of the initial import |
| [validation/](validation/README.md) | Reviewer-only rubrics, datasets, evidence and evaluation variants |

Cybersecurity is an existing Fred team. Its shared reference material belongs in
organization knowledge; no separate team corpus or assistant is supplied yet.
Do not duplicate the organization files there. No Software Development team is created.
Never upload this guide, `validation/`, or the whole `acme/` folder as knowledge.
Agent instructions go in the agent editor; the process prompt goes in the process editor.

## Use and resume this guide

Follow one numbered step at a time and check its result before continuing. On an
installation where Acme is already imported, verify step 1 and continue at step 2;
do not recreate its accounts or teams. This guide is the shared procedure, not a
record of a successful run. In the existing reception issue or PR, record the C1
URL, deployed Fred revision/image digest, corpus commit, provisioning bundle version,
model/provider and reasoning setting for each assistant, published process version,
last verified step and any blocker. Keep generated IDs and C1 links there, not in
this portable guide. Resume from that checkpoint after checking that the expected
objects still exist.

Fred owns the demo declarations and arc42 role reference; the deployment factory
distributes the generated ZIP unchanged. This repository owns the manual procedure,
source documents, process prompt and review rubric. Commit corrections in their
owning repository as the journey is verified. Keep useful screenshots and observed
results with the reception evidence for the later blog, not in the agent's corpus.

## The names we use

```text
Acme                               organization: who we are
  Acme Guide                       organization assistant, also used from Bid
  Cybersecurity                    existing team managed by Marta
  Bid                              existing team: how we prepare bids
    Bid Assistant                  shared ReAct assistant, created manually
    Lightweight Bid                reusable team process, created manually
    NOVA-DOC 2027                   project for this bid, created manually
```

The bundle has one organization, two teams and four accounts. No project is
precreated. The bid involves Léa Morel, Elena Rossi and Marta Silva. All documents,
display names and UI language used in this journey are English.

## 1. Provision Acme and sign in

Start on an installed Weaver with the bootstrapped `admin` account, a working
model and document processing. The administrator is a setup operator, not a bid
participant. On C1, use the team's approved demo area.

Sébastien provisions the accounts and space grants, using either the official
bundle or the manual procedure below. These are existing Fred permission roles,
not new role definitions to invent. Business process roles are assigned at step 6.

### Official bundle

Use the C1-approved `demo/acme.zip` from `fred-deployment-factory`, or generate
the bundle from the corresponding Weaver Fred checkout:

```sh
cd ~/Work/weaver/fred/apps/control-plane
make bundle-demo
```

This builds `target/acme.zip`. As `admin`, open
**Administration > Provisioning** and import that ZIP manually. A fresh import
creates four identities and three spaces: Acme, Bid and Cybersecurity. Reimport
creates no new identities and preserves existing passwords. The authoritative
roster and roles are in Fred's `docs/architecture/02-journeys.md`, under
**Example people and spaces**; the factory distributes the generated ZIP unchanged.

This guide starts from a fresh demo. Import is additive: it neither renames nor
removes old accounts or spaces. Do not expect importing Acme over an older demo
to clean that installation. Do not store platform credentials in this repository.

The stock bundle contains development credentials. For C1, Sébastien follows the
deployment's approved identity and credential procedure; do not assume the local
demo password is suitable. Never commit passwords, tokens or provider keys here.

### Manual provisioning and exact grants

If the bundle is not used, create or reconcile these four identities through C1's
identity administration, then create **Acme**, and **Bid** and **Cybersecurity**
under Acme. Grant exactly the matrix below using Fred's space administration.
No project is created at this stage. Reuse matching accounts and spaces instead
of creating duplicates; an existing name alone does not prove correct grants.

| Username | Display name | Demo email |
| --- | --- | --- |
| `alice.watson` | Alice Watson | `alice@acme.example` |
| `lea.morel` | Léa Morel | `lea@acme.example` |
| `elena.rossi` | Elena Rossi | `elena@acme.example` |
| `marta.silva` | Marta Silva | `marta@acme.example` |

These are fictional profile addresses, not working mailboxes. If C1 requires
verified addresses, use approved addresses and record the mapping while retaining
the usernames and display names.

| Account | Acme | Bid | Cybersecurity | NOVA-DOC 2027, step 5 |
| --- | --- | --- | --- | --- |
| Alice | Organization Admin + Owner + Editor + Analyst | — | — | — |
| Léa | Member | Owner + Editor + Analyst | — | Owner + Editor + Analyst |
| Elena | Member | Editor | — | Editor |
| Marta | Member | Editor | Owner + Editor + Analyst | Editor |

Role identifiers are `organization_admin`, `owner`, `editor`, `analyst`, `member`.
`—` means no grant. None of these accounts has a platform role. The platform setup
operator is separate. Owner does not imply Editor; organization membership grants
no team role. Alice administers Acme only; do not add her to Bid for this recipe.
Each person signs in, accepts their own terms and sets the UI to **English**.

**As Alice**, authorize the model offerings, ReAct template and capabilities used
below. Services, provider credentials and document processing must already work
on C1; permission grants do not deploy them. Manual provisioning must also arrange
the approved starter prompt/skill packs if parity with the official bundle is
required; the agents below use the explicit instructions supplied here.

The Docker chats used **mistral-medium-latest**; the visible ordinary-chat setting
was **Low**. Select the same offering and reasoning setting where C1 supports it,
and record the actual effective configuration. The process authoring assistant
uses the organization assistant settings, not the Bid Assistant's model selector.
If that model is unavailable on C1, agree and record the substitute; this preserves
the recipe, but is not an identical model comparison. Do not copy Docker provider
credentials to C1 as part of this corpus.

**Check:** all four users can read Acme; Léa, Elena and Marta can open Bid; Marta
can open Cybersecurity. Léa and Elena have no Cybersecurity grant; Alice has no Bid
grant. Do not broaden rights to hide a failure. Use Léa for the Bid journey.

This is a manual functional recipe. Automated unit, integration and browser tests
use their own synthetic accounts and fixtures, independently of this demo. Their
reference is `validation/README.md` in Weaver Fred; changing this roster does not
require updating those tests. Corpus validation only checks source/dataset files.

## 2. Publish company knowledge, then validate Acme Guide

The organization material serves newcomers, Bid, Cybersecurity and the software
engineering function. Software Development is described in the company documents;
do not create another team or account. Keep the four imported people and two teams.

### Documents: the common reference

As Alice, create **About Acme** in the organization's Documents and upload these
six files only. The first five are reference documents; the workbook is a dated
operating snapshot with original fictional data.

| File | What colleagues use it for |
| --- | --- |
| [Acme Company Profile](organization/documents/acme-overview.md) | Understand the company, its people and how work passes between functions |
| [AtlasDocs and Our Services](organization/documents/atlasdocs-and-services.md) | Explain the offer and qualify product and delivery commitments |
| [Working Together at Acme](organization/documents/working-together.md) | Find authoritative material and prepare decisions and handovers |
| [Security and Customer Trust](organization/documents/security-and-customer-trust.md) | Handle information, request a security review and distinguish plans from evidence |
| [Cybersecurity, Engineering and Customer Commitments](organization/documents/cybersecurity-operating-model.md) | Follow findings through applicability, treatment, deployment and verification |
| [Acme Cybersecurity Posture.xlsx](organization/documents/Acme%20Cybersecurity%20Posture.xlsx) | Explore 30 practices, eight findings, 12 actions and their evidence limitations |

Wait for processing and open each result. The workbook contains `Summary`, `Practices`,
`Findings`, `Actions`, `Evidence` and `START.HERE`. Its review date is **22 January 2027**,
not the current date. Check that the ingestion path exposes all relevant sheets;
file upload alone does not establish that the assistant can read them. Use native
Tabular support for exact spreadsheet analysis when available and authorized.

### Wiki: the starting point for people

The **organization Wiki** contains these four pages:

1. [Welcome to Acme](organization/wiki/01-welcome.md)
2. [Our Teams and Who to Contact](organization/wiki/02-teams-and-contacts.md)
3. [Your First Week](organization/wiki/03-first-week.md)
4. [Getting Help](organization/wiki/04-getting-help.md)

Pack the page directory with Fred's offline command. If needed, install it from
the Weaver Fred checkout with `cargo install --path libs/fred-wiki --locked`.
Then, from the **fred-corpus repository root**:

```bash
fred-wiki pack acme/organization/wiki /tmp/acme-organization-wiki.zip
```

The output must not already exist. As Alice, open **Acme > Wiki > Import pages**,
select the ZIP, check **Welcome to Acme** and its three children in the preview,
then confirm. Import preserves the hierarchy and rewrites links between bundled
pages. Check the saved navigation. Editor rights and an enabled Wiki are required.
Existing pages are never replaced; an existing root title causes a conflict.

The Wiki provides routes, contacts and onboarding; Documents provide detailed
references and data. Do not copy reference documents into the Wiki or upload the
Wiki pages as duplicate documents. Document titles in these pages are reading
references, not automatically created links to uploaded files.

**Check before moving on:** Léa, Elena and Marta can read the six files and four
published pages, without editing organization content. Record an unavailable Wiki
or document access path as a product gap. Do not compensate by granting extra roles.

### Acme Guide: the common assistant

As Alice, create the agent in **Acme**, review its Engagement and enable it:

| Field | Value |
| --- | --- |
| Name | Acme Guide |
| Description | Helps Acme colleagues understand the company, find the right contacts, and navigate shared policies, onboarding guidance and cybersecurity information. Answers from organization documents and Wiki pages, cites sources, and makes missing information explicit. |
| Template | ReAct |
| Capabilities | Organization document reading, Wiki reading, native Tabular spreadsheet reading |
| Instructions | Copy the complete [Acme Guide prompt](organization/agents/acme-guide.md) into the instructions field |

Use the model configuration recorded at step 1. Do not select project-process
access for this organization guide.

Use the same common assistant for these different needs:

| Colleague's need | Example question |
| --- | --- |
| Newcomer | What should a new colleague do during the first week, and who can help with a security question? Cite your sources. |
| Bid | What can we say about AtlasDocs security, and which claims still need evidence? |
| Cybersecurity | At the workbook review date, which applicable Critical findings are overdue, and who needs to act? Cite the worksheet names and record IDs. |
| Engineering | Why is V-002 not closed despite its deployed correction, and what evidence is still needed? |

Review source grounding with [manual review rubric](validation/manual-journey.md), kept outside the agent's
knowledge. Verify Wiki-only, document-only, spreadsheet and combined questions.
Then verify availability from Bid and Cybersecurity with their own users. This is
the intended inherited experience, not proof that hierarchy alone grants availability
or data access. Restricted team material must remain restricted.

**C1 acceptance:** repeat the newcomer and workbook questions as Alice in Acme and
as Léa in Bid, using the same Acme Guide. Verify its **Organization** badge in the
Bid agent list. The workbook must expose queryable business tables, including
Findings and Actions, and produce a final answer without repeated failing calls.
An upload marked successful is insufficient. If an earlier extraction was faulty,
reingest after the corrected release is deployed; extra user rights do not repair
missing tables. Check Marta's inherited access separately from Cybersecurity.

## 3. Add Bid working material

As Léa, open the existing **Bid** team. Create **Bid Handbook** in its Documents
and upload exactly:

- [Bid Team Handbook](teams/bid/documents/bid-team-handbook.md)
- [Bid Review Checklist](teams/bid/documents/bid-review-checklist.md)

These are reusable team documents, with no NOVA-DOC dates or prices. Wait for processing,
then have Elena and Marta open them.

Create the agent in **Bid**, review its Engagement and enable it:

| Field | Value |
| --- | --- |
| Name | Bid Assistant |
| Description | Helps the Bid team prepare evidence-based proposals, coordinate contributions and reviews, and track project deliverables. Highlights missing information and approvals while keeping commitments and decisions with people. |
| Template | ReAct |
| Capabilities | Document reading and writing; Wiki reading; project-process access for later project use |
| Instructions | Copy the complete [Bid Assistant prompt](teams/bid/agents/bid-assistant.md) into the instructions field |

Use the model configuration recorded at step 1. Project-process access follows an
applied process inside a project; **Processes** has a separate authoring assistant
for creating the team definition. The capability must not trigger project-process
calls from an ordinary team conversation.

**Check as Léa:** ask **"How do we divide the work on a small bid, and which reviews
must we remember? Cite the team documents you use."** Expect the handbook and review
checklist, with no failed project-process call. Open supporting citations in the
existing Sources panel for both document reads and RAG search after the citation
fix is deployed. The Docker answer worked but exposed these two pending product
corrections; report a C1 failure instead of silently removing the capability.

## 4. Describe and publish Lightweight Bid

As Léa, open **Bid > Processes > New process**. Copy the **Initial request** from
[Lightweight Bid](teams/bid/processes/lightweight-bid.md) into the process assistant.
Answer its questions using that file's **Agreed decisions**, one turn at a time.
It captures the security and final-approval choices made during the Docker recipe.
The embedded assistant uses the normal Fred chat engine with specialized authoring
tools. Its model selector is hidden, and the inspected configuration reads attached
documents rather than the whole team library: attach the two Bid documents if needed.

Name the process **Lightweight Bid**. Read its proposed roles, work, deliverables and
decision points in the visual editor. Correct it through the conversation. Keep it
reusable: no NOVA-DOC deadline, named customer or assigned user accounts in the definition.
If the editor suggests an existing helper, select **Bid Assistant** instead of creating
an assistant per activity. Before publishing, verify:

- Setup produces a shared requirements list and allocates work; technical, security
  and commercial preparation can run in parallel.
- Security Risk Review sits **between Preparation and Finalization**. Finalization
  explicitly depends on its Go or conditional Go. Security Lead owns that decision.
- Conditions carry an action, owner and required evidence. Conditional Go permits
  preparation, not submission; No-Go does not permit Finalization to proceed.
- Final Consistency Review gathers Commercial Approval Evidence and Staffing
  Approval Evidence; Assemble Submission Pack produces the final package.
- One Submission Approval checkpoint, owned by **Commercial Approver**, reviews
  the package, both approval records and security conditions required for submission.
  Missing approvals prohibit submission as a business rule; do not assume the UI
  enforces that rule automatically. No activity duplicates the final authorization.

Review and publish the first version yourself. Application permissions, process
role ownership and evidence of approval are three distinct things.

**Check:** Elena and Marta can read the published process. Preserve the conversation
and resulting process for the blog. This repository supplies the agreed dialogue,
not an export of the final Docker YAML. For an identical definition rather than
equivalent business behaviour, retain the actual published YAML/version in the
existing reception evidence and transfer it through the supported editor. A fresh
LLM generation can change labels and structure; compare it before publication.

## 5. NOVA-DOC arrives: create the project

As Léa, create **NOVA-DOC 2027** under Bid and assign the project permission grants
from step 1 to Léa, Elena and Marta. Alice remains outside the project.
Use this project description:

> Prepare Acme's response to NMA's fictional document collaboration and search
> tender. Work runs from 25 January to 12 February 2027; submission is due at 12:00 UTC
> on 12 February. Any submission in this demonstration is simulated.

The start date is chosen for the demo; the deadline is from the tender. Create **Tender
Documents** in the project's Documents and upload the eight files from
[project documents](teams/bid/projects/nova-doc-2027/documents/):

| File | Purpose |
| --- | --- |
| `01-consultation-overview.md` | Buyer, scope, deadlines and required response |
| `02-technical-requirements.md` | Requirements |
| `03-evaluation-and-elimination.md` | Evaluation and elimination rules |
| `04-buyer-clarifications.md` | Changes to the original requirements |
| `05-candidate-capabilities.md` | Acme's capabilities included in this bid dossier |
| `06-references-and-evidence.md` | Available references and certificates |
| `07-staffing-plan.csv` | Proposed delivery staff |
| `08-commercial-estimate.md` | Current estimate and assumptions |

The project contains its own capability baseline from the repository original;
organization introductions do not replace the tender dossier. Keep the staffing CSV readable
in Documents; enable the native Tabular capability if the assistant must analyse it.
Never upload `validation/`, this guide or the review rubric as knowledge.

Wait for the required processing. Add the existing **Bid Assistant** from the team to the
project if it has not already been added by process association. A team assistant used
here can reach the project and its own team, subject to the person's rights.

## 6. Apply Lightweight Bid

In the project, choose **Associate a process**, select the published **Lightweight Bid**
version and assign its business roles as follows:

| Process role | Person | Responsibility |
| --- | --- | --- |
| Bid Coordinator | Léa Morel | Coordination, evidence collection, consistency and assembly |
| Technical Lead | Elena Rossi | Technical proposal and delivery plan |
| Security Lead | Marta Silva | Security response and security checkpoint decision |
| Commercial Approver | Léa Morel | Final submission decision after checking the required approval evidence |

Léa deliberately holds two business roles in this demo, as agreed for C1. This
does not grant authority to approve staffing or commitments on another person's
behalf. Alice's organization administration is not a commercial approval role.
Missing external approval remains missing; do not invent another account or a
signed record to make the process pass. Use the role labels actually agreed with
the process assistant. Keep the UI in English before confirming: it determines the
language of generated folders and Wiki follow-up.

Inspect the created activities, folders and Wiki pages. Let Fred create the process
structure; do not construct a second set of activity folders yourself. Link the tender
documents to expected inputs where the agreed process asks for them.

**Check:** each colleague sees the same process, knows their work and can find its inputs.
The team definition remains reusable and the project has its own applied copy.

## 7. Work together and review the result

Elena drafts the technical response and plan; Marta prepares the security risks and
review; Léa collects commercial and staffing evidence and assembles the response.
Use Bid Assistant from the project or activity, save real deliverables and approve any
proposed filing/linking. Shared work lives in documents and the process; colleagues do
not automatically gain access to each other's private conversations.

Marta records the security review; Léa records the final bid decision as Commercial
Approver. Missing checkpoint inputs are warnings, not an automatic veto; a person
remains responsible for a Go. Keep any
external approvals visible. These sources leave unresolved eligibility issues, so a
supported No-Go is a valid business outcome. Do not invent evidence to reach the final card.
A positive submission path needs separately provided fictional evidence and stays simulated.

Sign out and return as another colleague: find the same documents, progress and decision.
Use [manual review rubric](validation/manual-journey.md) privately to review the experience. Retain useful
screenshots and actual results for the blog. This guide is a procedure, not a passing run.

## 8. Export and reproduce the workspace

Run this step after the manual journey. The exact UI sequence still needs deployed
validation; complete this section with the observed procedure before describing the
demo as reproducible by export. A configuration export does not by itself include
document data, Wiki content or the project's process execution. References to data
(anchors) do not prove that the referenced content has been restored.

Export the completed setup using Weaver's supported export flow. Record what the
archive actually contains and what must be transferred separately. Keep the original
workspace intact and import into a separate, freshly initialized Weaver with working
models and document processing. Do not assume that `acme.zip` must be imported first:
verify whether the export includes identities and roles, and document the required order.

Using the four accounts, compare the restored organization, teams, project, permissions,
assistants, prompts, skills and published process with the source workspace. Check the
documents, Wiki, process assignments, deliverables and recorded decisions separately.
Re-run the Acme Guide and Bid Assistant questions and open their cited sources. Record
missing content or manual restoration steps explicitly. Replay the import to check that
it does not duplicate identities or spaces or unexpectedly replace existing work.

**Check:** a colleague can repeat the documented restore and obtain the same verified
setup. Until data restoration is established, describe the result as configuration-only,
not a complete demo import. Decide which reusable export artifacts to version here only
after inspecting their contents; keep credentials and environment-specific data out.

## English demo material

The organization documents, workbook, four organization Wiki pages, team documents
and all eight project files are in English. The organization Wiki is part of step 2.
The earlier seven-page Wiki selection (01, 03, 04, 05, 06, 16 and 19 under
[project Wiki material](teams/bid/projects/nova-doc-2027/wiki/)) remains available in English for
a later detailed exercise. It is not required for this first manual journey; the process
creates the initial project Wiki. The W0 evaluation pilot remains a separate setup.

[Evaluation and provenance](validation/README.md) · [Repository home](../README.md)
