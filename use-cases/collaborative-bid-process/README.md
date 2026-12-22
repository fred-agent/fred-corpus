# Acme: build a bid workspace by hand

Start with the small Acme demo, add its company and Bid documents, describe the
team's reusable way of working, then apply it when NOVA-DOC arrives. Three
colleagues prepare the bid through the UI. Validate that experience before
exporting and reimporting the completed workspace.

## Use and resume this guide

Follow one numbered step at a time and check its result before continuing. On an
installation where Acme is already imported, verify step 1 and continue at step 2;
do not recreate its accounts or teams. This guide is the shared procedure, not a
record of a successful run. In the existing reception issue or PR, record the Fred
and corpus revisions, environment, last verified step and any blocker. Resume from
that checkpoint after checking that the expected objects still exist.

Fred owns the demo declarations and arc42 role reference; the deployment factory
distributes the generated ZIP unchanged. This repository owns the manual procedure,
source documents, process prompt and review rubric. Commit corrections in their
owning repository as the journey is verified. Keep useful screenshots and observed
results with the reception evidence for the later blog, not in the agent's corpus.

## The names we use

```text
Acme                               organization: who we are
  Acme Guide                       organization assistant, created manually
  Cybersecurity                    existing team managed by Marta
  Bid                              existing team: how we prepare bids
    Bid Assistant                  shared ReAct assistant, created manually
    Lightweight Bid                reusable team process, created manually
    NOVA-DOC 2027                   project for this bid, created manually
```

The bundle has one organization, two teams and four accounts. No project is
precreated. The bid involves Léa Morel, Elena Rossi and Marta Silva. All documents,
display names and UI language used in this journey are English.

## 1. Import Acme and sign in

Start on an installed Weaver with the bootstrapped `admin` account, a working
model and document processing. The administrator is a setup operator, not a bid
participant. On C1, use the team's approved demo area.

Use `demo/acme.zip` from `fred-deployment-factory`, or generate the same bundle
from the Weaver Fred checkout:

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

Use the demo password documented in Fred's
`apps/control-plane/demos/acme/README.md`.
Each person signs in, accepts their own terms and sets the UI to **English**.

| Account | Person and bid responsibility | Acme | Bid | NOVA-DOC 2027, assigned later |
| --- | --- | --- | --- | --- |
| `lea.morel` | Léa Morel, coordination | Member | Owner + Editor + Analyst | Owner + Editor + Analyst |
| `elena.rossi` | Elena Rossi, technical proposal | Member | Editor | Editor |
| `marta.silva` | Marta Silva, security and risks | Member | Editor | Editor |

**Alice Watson (`alice.watson`) is the single Acme setup account.** She holds
Organization Admin, Owner, Editor and Analyst on Acme. Sign in as Alice to
configure and authorize the models, agent templates, capabilities and MCP
connections required by the demo. These grants do not install services or
credentials; the services still need a working deployment configuration.

Marta is also the only member of Cybersecurity, with Owner, Editor and Analyst
there. None of the four business accounts has a platform role, and `admin` is
not part of the bundle. Alice has no implicit role in either team. Roles stay
local: Owner does not imply Editor, and parent membership does not grant access
to a child space. Use Léa for the Bid recipe and switch to Elena or Marta only
when checking collaboration.

**Check:** each bid participant can open Acme and Bid with their own account.

This is a manual functional recipe. Automated unit, integration and browser tests
use their own synthetic accounts and fixtures, independently of this demo. Their
reference is `validation/README.md` in Weaver Fred; changing this roster does not
require updating those tests. Corpus validation only checks source/dataset files.

## 2. Add company documents and create Acme Guide

As Alice, create **About Acme** in the organization's Documents and upload exactly:

- [Acme overview](../../corpora/public-tender-response/organization/acme-overview.md)
- [Acme capabilities](../../corpora/public-tender-response/source/05-candidate-capabilities.md)

Wait for processing. Elena and Marta should be able to read both documents without
being able to edit them at organization level.

Create **Acme Guide**, a ReAct assistant in the organization with document reading,
then review its Engagement and enable it. Use these instructions:

> Explain Acme to colleagues using the organization's documents. Cite your
> sources. Distinguish current capabilities from future plans, and say when the documents
> do not answer a question. Answer in English.

**Check:** each colleague asks **"What does Acme do, and what can AtlasDocs
do today?"** and receives a supported answer.

**Known defect to correct:** source inspection of Weaver `3c0ddbd59` still shows that
ordinary agent creation is rejected in an organization. This step describes the
agreed expected behaviour and is not yet runnable
as written. Featuring a team agent on the organization home page does not grant it access
to organization documents. Keep Acme Guide at organization level; do not introduce an
extra team or corpus copy as a workaround. The following Bid steps can proceed independently.

## 3. Add Bid working material

As Léa, open the existing **Bid** team. Create **Bid Playbook** in its Documents
and upload exactly:

- [Bid Team Handbook](../../corpora/public-tender-response/team/bid-team-handbook.md)
- [Bid Review Checklist](../../corpora/public-tender-response/team/bid-review-checklist.md)

These are reusable team documents, with no NOVA-DOC dates or prices. Wait for processing,
then have Elena and Marta open them.

Create **Bid Assistant**, a ReAct assistant in Bid with document reading and writing.
Select project-process access when offered for project use. Review its Engagement and
enable it through the ordinary agent editor. Instructions:

> Help the Bid team prepare clear, evidence-based proposals. Read the team's playbook
> and the current project's documents when available. Cite evidence, keep missing
> information visible, and help draft deliverables. People approve commitments, finish
> activities and record decisions. Answer in English.

**Check:** ask **"How do we divide the work on a small bid, and which reviews must we
remember?"** Do not assume the assistant can read organization documents through the hierarchy.

## 4. Describe and publish Lightweight Bid

As Léa, open **Bid > Processes > New process**. Paste only [PROMPT.md](PROMPT.md) into
the process assistant. Answer its questions one at a time; make the team documents
available through the editor's supported document selection when needed.

Name the process **Lightweight Bid**. Read its proposed roles, work, deliverables and
decision points in the visual editor. Correct it through the conversation. Keep it
reusable: no NOVA-DOC deadline, named customer or assigned user accounts in the definition.
If the editor suggests an existing helper, select **Bid Assistant** instead of creating
an assistant per activity. Review and publish the first version yourself.

**Check:** Elena and Marta can read the published process. Preserve the conversation
and resulting process for the blog; no predetermined YAML is supplied.

## 5. NOVA-DOC arrives: create the project

As Léa, create **NOVA-DOC 2027** under Bid and assign the three project roles above.
Use this project description:

> Prepare Acme's response to NMA's fictional document collaboration and search
> tender. Work runs from 25 January to 12 February 2027; submission is due at 12:00 UTC
> on 12 February. Any submission in this demonstration is simulated.

The start date is chosen for the demo; the deadline is from the tender. Create **Tender
Documents** in the project's Documents and upload the eight files from
[`public-tender-response/source/`](../../corpora/public-tender-response/source/):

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

The capabilities file is uploaded again from the same repository original: project
access does not imply access to organization documents. Keep the staffing CSV readable
in Documents; enable the native Tabular capability if the assistant must analyse it.
Never upload `validation/`, this guide or the review rubric as knowledge.

Wait for the required processing. Add the existing **Bid Assistant** from the team to the
project if it has not already been added by process association. A team assistant used
here can reach the project and its own team, subject to the person's rights.

## 6. Apply Lightweight Bid

In the project, choose **Associate a process**, select the published **Lightweight Bid**
version and assign its coordination, technical and security roles to Léa, Elena and Marta.
Use the role labels actually agreed with the process assistant. Keep the UI in English
before confirming: it determines the language of generated folders and Wiki follow-up.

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

Record the security review and final bid decision as people. Missing checkpoint inputs
are warnings, not an automatic veto; a person remains responsible for a Go. Keep any
external approvals visible. These sources leave unresolved eligibility issues, so a
supported No-Go is a valid business outcome. Do not invent evidence to reach the final card.
A positive submission path needs separately provided fictional evidence and stays simulated.

Sign out and return as another colleague: find the same documents, progress and decision.
Use [EVALUATION.md](EVALUATION.md) privately to review the experience. Retain useful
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

The organization/team documents and all eight project files are in English.
The earlier seven-page Wiki selection (01, 03, 04, 05, 06, 16 and 19 under
[`wiki/`](../../corpora/public-tender-response/wiki/)) remains available in English for
a later detailed exercise. It is not required for this first manual journey; the process
creates the initial project Wiki. The W0 evaluation pilot remains a separate setup.
