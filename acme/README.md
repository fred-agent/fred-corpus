# Set up the complete Acme demo

Create one organization, two teams, six accounts, two assistants and a bid project
on a working Weaver installation. All names, documents and prompts are supplied below.

## Keycloak accounts to create

Create these users in the Keycloak realm used by Weaver. Copy **Username** exactly:
lowercase, no accents, `firstname.lastname`.

| Username | First name | Last name | Demo email | Responsibility |
| --- | --- | --- | --- | --- |
| `alice.watson` | Alice | Watson | `alice@acme.example` | Organization administration |
| `lea.morel` | Léa | Morel | `lea@acme.example` | Bid coordination and final submission decision |
| `elena.rossi` | Elena | Rossi | `elena@acme.example` | Technical proposal and delivery plan |
| `marta.silva` | Marta | Silva | `marta@acme.example` | Cybersecurity lead and Bid security review |
| `nora.benali` | Nora | Benali | `nora@acme.example` | Security findings and treatment follow-up |
| `hugo.laurent` | Hugo | Laurent | `hugo@acme.example` | Security evidence and customer assurance |

The email addresses are fictional. Use working addresses if the installation requires
email verification. Set credentials through Keycloak; do not store them in this repository.

## Demo structure

```text
Acme — Alice administers the organization
  Documents / About Acme — five references and one workbook
  Wiki / Welcome to Acme — four pages
  Acme Guide — shared organization assistant
  Bid — Léa, Elena, Marta
    Documents / Bid Handbook — two documents
    Bid Assistant
    Lightweight Bid — reusable process
    NOVA-DOC 2027 — project with eight tender files
  Cybersecurity — Marta, Nora, Hugo
    Uses shared organization knowledge through Acme Guide
```

## Setup steps

| Step | Account | Action |
| --- | --- | --- |
| 1 | Platform administrator, then Alice | Create the organization and teams; assign permissions and authorize models |
| 2 | Alice | Import organization Documents and Wiki; create Acme Guide |
| 3 | Léa, then Cybersecurity members | Import Bid documents, create Bid Assistant, check team access |
| 4 | Léa | Create and publish Lightweight Bid |
| 5 | Léa | Create NOVA-DOC 2027 and import its tender files |
| 6 | Léa | Associate the process and assign its business roles |
| 7 | Léa, Elena, Marta | Prepare deliverables, review risks and record the final decision |

Follow one step at a time. Reuse existing accounts and spaces when repeating the demo.
Keep the UI in **English** for consistent names. The scenario is fictional; no real
bid is submitted. Reviewer answers under [validation/](validation/README.md) are never
uploaded as agent knowledge.

## 1. Create spaces and assign permissions

As the platform administrator, create **Acme**, then the **Bid** and **Cybersecurity**
teams under Acme. Assign these existing Fred roles through space administration:

| Username | Acme | Bid | Cybersecurity | NOVA-DOC 2027, at step 5 |
| --- | --- | --- | --- | --- |
| `alice.watson` | Organization Admin + Owner + Editor + Analyst | — | — | — |
| `lea.morel` | Member | Owner + Editor + Analyst | — | Owner + Editor + Analyst |
| `elena.rossi` | Member | Editor | — | Editor |
| `marta.silva` | Member | Editor | Owner + Editor + Analyst | Editor |
| `nora.benali` | Member | — | Editor | — |
| `hugo.laurent` | Member | — | Editor | — |

Role identifiers: `organization_admin`, `owner`, `editor`, `analyst`, `member`.
`—` means no grant. None of the six demo accounts has a platform role. Owner does
not imply Editor. Organization membership does not grant access to either team.

As Alice, authorize the model offerings, ReAct template and capabilities used below.
The installation must provide working models and document ingestion. Select and
record the model and reasoning setting for each assistant. Configure the process
authoring assistant separately in the organization assistant settings.

**Check:** each user can open Acme and their assigned team. Alice has no Bid or
Cybersecurity role; Nora and Hugo have no Bid role; Léa and Elena have no
Cybersecurity role. Each user signs in and accepts their own terms.

## 2. Publish company knowledge and create Acme Guide

### Documents: the common reference

As Alice, create **Acme > Documents > About Acme**. Upload these six files from
[organization/documents/](organization/documents/):

| File | Content |
| --- | --- |
| `acme-overview.md` | Company, people and responsibilities |
| `atlasdocs-and-services.md` | Product and services |
| `working-together.md` | Collaboration, evidence and handovers |
| `security-and-customer-trust.md` | Security guidance and customer claims |
| `cybersecurity-operating-model.md` | Findings, treatment, verification and evidence |
| `Acme Cybersecurity Posture.xlsx` | Practices, findings, actions and evidence snapshot |

Wait for ingestion. Open the five documents and the workbook. The workbook contains
Summary, Practices, Findings, Actions, Evidence and START.HERE; its review date is
**22 January 2027**, regardless of today's date. Enable native Tabular access for
exact spreadsheet questions.

### Wiki: the starting point for people

Import the four pages from [organization/wiki/](organization/wiki/):

| File | Page |
| --- | --- |
| `01-welcome.md` | Welcome to Acme |
| `02-teams-and-contacts.md` | Our Teams and Who to Contact |
| `03-first-week.md` | Your First Week |
| `04-getting-help.md` | Getting Help |

Use Fred's offline Wiki packager. Install it from the Fred checkout with
`cargo install --path libs/fred-wiki --locked`, then run from the **fred-corpus root**:

```bash
fred-wiki pack acme/organization/wiki /tmp/acme-organization-wiki.zip
```

The output must not already exist. In **Acme > Wiki > Import pages**, select the
archive, check the root page and its three children in the preview, then confirm.
Check the saved navigation. Do not upload Wiki pages as duplicate Documents.

### Acme Guide

As Alice, create and enable this agent in **Acme**:

| Field | Value |
| --- | --- |
| Name | Acme Guide |
| Description | Helps Acme colleagues understand the company, find the right contacts, and navigate shared policies, onboarding guidance and cybersecurity information. Answers from organization documents and Wiki pages, cites sources, and makes missing information explicit. |
| Template | ReAct |
| Capabilities | Organization document reading, Wiki reading, native Tabular spreadsheet reading |
| Instructions | Copy [organization/agents/acme-guide.md](organization/agents/acme-guide.md) |

Ask the following questions as Alice in Acme, Léa in Bid, and Nora or Hugo in Cybersecurity:

> What should a new colleague do during the first week, and who can help with a security question? Cite your sources.

> At the workbook review date, which applicable Critical findings are overdue, and who needs to act? Cite the worksheet names and record IDs.

**Check:** the same organization agent is available from both teams, with its
Organization badge. Answers use the common sources, name their dates and terminate.
Open the cited pages or records. Use the [review rubric](validation/manual-journey.md)
to compare answers without giving the rubric to the agent.

## 3. Add team knowledge and Bid Assistant

As Léa, create **Bid > Documents > Bid Handbook** and upload both files from
[teams/bid/documents/](teams/bid/documents/):

| File | Content |
| --- | --- |
| `bid-team-handbook.md` | Responsibilities and working method |
| `bid-review-checklist.md` | Reviews and required evidence |

Create and enable this agent in **Bid**:

| Field | Value |
| --- | --- |
| Name | Bid Assistant |
| Description | Helps the Bid team prepare evidence-based proposals, coordinate contributions and reviews, and track project deliverables. Highlights missing information and approvals while keeping commitments and decisions with people. |
| Template | ReAct |
| Capabilities | Document reading and writing, Wiki reading, project-process access |
| Instructions | Copy [teams/bid/agents/bid-assistant.md](teams/bid/agents/bid-assistant.md) |

Ask as Léa:

> How do we divide the work on a small bid, and which reviews must we remember? Cite the team documents you use.

**Check:** the answer uses the handbook and checklist, with accessible citations.
Project-process tools are for conversations inside a project with an associated
process; the team question does not require them.

As Marta, Nora and Hugo, use **Acme Guide from Cybersecurity** to read the shared
security references and workbook. Organization knowledge stays in Acme; do not
copy it into Cybersecurity. Team working documents belong in Cybersecurity, with
access limited to its members. Nora and Hugo cannot open Bid's documents or agent.
This corpus supplies no separate Cybersecurity team documents or agent.

## 4. Describe and publish Lightweight Bid

As Léa, open **Bid > Processes > New process**. Paste the prompt in
[teams/bid/processes/lightweight-bid.md](teams/bid/processes/lightweight-bid.md)
into the process authoring assistant. Attach the two Bid documents for context.
This assistant creates the reusable definition; Bid Assistant follows it in a project.

Review the resulting process:

| Stage | Work or decision | Responsible role |
| --- | --- | --- |
| Setup | Read tender and clarifications; create Shared Requirements List; divide work | Bid Coordinator, with the team |
| Preparation | Prepare technical proposal and delivery plan, security response, and commercial proposal in parallel | Technical Lead, Security Lead, Bid Coordinator |
| Security Risk Review | Go, Go with conditions, or No-Go; record risks, evidence, actions and owners | Security Lead |
| Finalization | Review consistency, collect Commercial Approval Evidence and Staffing Approval Evidence, assemble Submission Pack | Bid Coordinator |
| Submission Approval | Review package, approvals and security conditions; authorize or refuse simulated submission | Commercial Approver |

Finalization must depend on the security checkpoint. Conditional Go permits
preparation, not submission. Missing approval evidence remains explicit; the
review activity does not authorize submission. There is one final submission
decision. Check the actual dependencies and deliverables in the editor.

Keep the definition reusable: role names, no assigned accounts, customer or tender
deadline. Reuse Bid Assistant where an activity needs assistance. Publish the
reviewed version as **Lightweight Bid**. Elena and Marta must be able to read it.

## 5. Create NOVA-DOC 2027

As Léa, create **NOVA-DOC 2027** under Bid. Assign the project permissions from step 1.
Use this description:

> Prepare Acme's response to NMA's fictional document collaboration and search tender.
> Work runs from 25 January to 12 February 2027; submission is due at 12:00 UTC on
> 12 February. Any submission in this demonstration is simulated.

Create **NOVA-DOC 2027 > Documents > Tender Documents**. Upload all eight files from
[the project documents directory](teams/bid/projects/nova-doc-2027/documents/):

| File | Content |
| --- | --- |
| `01-consultation-overview.md` | Buyer, scope, deadlines and expected response |
| `02-technical-requirements.md` | Technical requirements |
| `03-evaluation-and-elimination.md` | Evaluation and elimination rules |
| `04-buyer-clarifications.md` | Changes to the original requirements |
| `05-candidate-capabilities.md` | Acme's capability baseline for this bid |
| `06-references-and-evidence.md` | References and certificates |
| `07-staffing-plan.csv` | Proposed delivery staff |
| `08-commercial-estimate.md` | Estimate and assumptions |

Wait for ingestion. Keep the CSV readable; enable Tabular access on Bid Assistant
if exact staffing analysis is needed. Make the existing Bid Assistant available
in the project. Do not import the optional project Wiki pages at this stage.

## 6. Apply Lightweight Bid

In the project, choose **Associate a process**, select the published Lightweight Bid
version and assign its business roles:

| Process role | Username |
| --- | --- |
| Bid Coordinator | `lea.morel` |
| Technical Lead | `elena.rossi` |
| Security Lead | `marta.silva` |
| Commercial Approver | `lea.morel` |

Léa holds two business roles. She checks approval evidence before the final decision;
she cannot approve another person's staffing commitment by virtue of her Fred rights.
Alice, Nora and Hugo have no project role.

Let Fred create the process structure, activity folders and follow-up Wiki pages.
Link the tender documents to the expected inputs. Check that each collaborator can
find the same activities, inputs and assigned responsibilities.

## 7. Play the bid journey

| Account | Action | Shared output |
| --- | --- | --- |
| Léa | Read the tender and clarifications; allocate requirements and evidence | Shared Requirements List |
| Elena | Prepare the technical proposal and delivery plan | Technical response and plan |
| Marta | Prepare the security response; identify risks and missing evidence | Security response and risk review |
| Léa | Prepare commercial information and collect approvals | Commercial proposal and approval records |
| Marta | Decide the security checkpoint with the other contributors | Go, conditional Go or No-Go with reasons |
| Léa | If permitted, review consistency and assemble the package | Submission Pack |
| Léa, as Commercial Approver | Check approvals and required security conditions; decide | Final decision with reasons and evidence |

Use Bid Assistant from the project or activity to read sources and draft content.
Save deliverables in shared project Documents and link them to the corresponding
activities. People finish activities and record decisions; chat replies alone do
not create evidence of completion or approval.

Keep missing approvals visible. These sources contain unresolved eligibility
issues: an evidence-based **No-Go** is a valid outcome. Never invent certificates,
reserved staff or approvals to obtain a positive result. No real submission occurs.

Sign in as each collaborator and verify the shared documents, progress and recorded
decisions. Private conversations remain private. Compare the result with the
[manual review rubric](validation/manual-journey.md).

## Optional exercises

The [project Wiki material](teams/bid/projects/nova-doc-2027/wiki/) and
[validation exercises](validation/README.md) support deeper source-selection and
bid-deliverable reviews. They are separate from the setup above; import only the
material required by the selected exercise.
