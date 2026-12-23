# fred-corpus

Documents, tables and reference answers for trying Fred agents and checking their
behaviour. Start manually; automate repeatable runs when ready.

## Build the Acme workspace

**Create the four Keycloak accounts:** [exact usernames and profile fields](acme/README.md#keycloak-accounts-to-create).

**[Replay Acme on Weaver C1 (S3NS)](acme/README.md).** Dimi and Sébastien's single
roadmap: exact accounts and roles, organization and team imports, agent descriptions
and prompts, agreed Lightweight Bid decisions, then NOVA-DOC. Docker has reached
process publication; replay that setup on C1, then continue with project creation.
Export and reimport are a later, separate check.

All Acme material lives in [`acme/`](acme/README.md), arranged by its destination:

```text
acme/
  README.md                 Step-by-step journey
  organization/             Shared documents, Wiki and Acme Guide
  teams/bid/                Playbook, Bid Assistant and Lightweight Bid
    projects/nova-doc-2027/  Tender documents and optional Wiki material
  validation/               Reviewer-only answers, rubrics and evaluation variants
```

Import only the document or Wiki directory named by the journey. Never give the
agent the validation material or recursively upload the whole scenario.

## Try another corpus

[`corpora/`](corpora/) contains independent examples for documents, tables, images
and research. They do not form part of Acme.

| I want to... | Start with |
| --- | --- |
| Understand repository boundaries | [Context](docs/architecture/01-context.md) |
| Choose a corpus and get a first answer | [Usage and catalogue](docs/architecture/02-usage.md) |
| Score runs or compare prompts and skills | [Evaluation](docs/architecture/03-evaluation.md) |
| Add or update material | [Quality and contributions](docs/architecture/04-quality.md) |

For automated evaluation, use the separate
[fred-agent-evaluator](https://github.com/fred-agent/fred-agent-evaluator) project;
its documentation owns installation and deployment.
