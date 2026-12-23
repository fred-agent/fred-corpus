# 2. Try a corpus

## First answer

Use **vulnerability-scan** for a small setup with an exact result to check.
You need access to a Fred space, permission to ingest a file and an agent with **Use tabular files**.

```mermaid
flowchart LR
    S["One source CSV"] --> I["Ingest and wait"]
    I --> A["Grant library access<br/>Enable tabular tools"]
    A --> C["Ask and inspect"]
```

1. Obtain this repository (`git clone https://github.com/fred-agent/fred-corpus.git`, or download
   its ZIP). From its root, run `python3 scripts/validate.py` with Python 3.
2. Create a `vulnerability-scan` library and ingest only its
   [source CSV](../../corpora/vulnerability-scan/source/vulnerability-scan-report-2026-07-06.csv).
   Wait for ingestion to finish.
3. Give the agent access to this library and its tabular tools. Start a fresh conversation and
   select the library where the interface requires it. Ask:

> In vulnerability-scan-report-2026-07-06.csv, how many findings are there in the
> 2026-07-06 scan, broken down by severity?

Expected: **1,777 findings**: 235 CRITICAL, 788 HIGH, 686 MEDIUM and 68 LOW.
Inspect the tool result: counting all 5,436 rows mixes three scans. Keep this answer key out of
the agent's instructions. More questions are in the [dataset](../../corpora/vulnerability-scan/validation/dataset-vulnerability-scan.json).

## Choose your next corpus

Each link opens the corpus's setup and source notes. Import its `validation/dataset-*.json`
when moving from manual questions to [automated evaluation](03-evaluation.md).

| Corpus | What it exercises | Agent capabilities | Cases |
| --- | --- | --- | --- |
| [arxivai](../../corpora/arxivai/README.md) | Research across 13 papers | Team documents | 5 |
| [business](../../corpora/business/README.md) | Notice stages, dates, missing information | Team documents | 8 |
| [images](../../corpora/images/README.md) | Diagram reading and image text | Documents with image/OCR evidence | 4 |
| [technical-policy](../../corpora/technical-policy/README.md) | Long guide, citations, abstention | Team documents | 17 |
| [vulnerability-scan](../../corpora/vulnerability-scan/README.md) | CSV filters, counts and scan comparison | Use tabular files | 14 |
| [industry-ops](../../corpora/industry-ops/README.md) | Workbook joins and data versus procedure | Tabular files + documents | 15 |
| [warfare](../../corpora/warfare/README.md) | Historical tracks, timestamps and procedures | Tabular files; documents for hybrid cases | 14 + 6 |
| [Acme / NOVA-DOC](../../acme/README.md) | Organization knowledge, collaboration and tender decisions | Documents, tabular or Wiki tools per variant | 3 + 20; 1 smoke subset, plus manual reviews |

For standalone corpora, use one library per corpus, named after its folder. Ingest only `source/`;
templates are separate inputs. Acme uses the organization, team and project destinations in
its [journey](../../acme/README.md), with evaluation material in `acme/validation/`.
Use the scenario's dates, not today's date. The [document prompt](../../prompts/prompt-corpus.md)
is an optional research baseline, not a universal instruction for SQL or Wiki agents.

## Wiki content

| Purpose | Content and setup |
| --- | --- |
| Evaluate Wiki/document selection | Follow the [NOVA-DOC pilot](../../acme/validation/README.md): seven source Markdown documents and 24 native Wiki pages; the staffing CSV is outside this pilot |
| Populate Acme's organization Wiki | Follow the [Acme import step](../../acme/README.md#wiki-the-starting-point-for-people); its four pages are outside the frozen W0 pilot |
| Welcome colleagues to a demo space | Publish the four [handbook pages](../../wiki-demo/) below; these are orientation content, not pilot evidence |

For the handbook, create **Welcome to FredLab** from [page 1](../../wiki-demo/01-welcome-to-fredlab.md),
with three children: [Choose Your First Demo](../../wiki-demo/02-choose-your-first-demo.md),
[How We Work with Fred](../../wiki-demo/03-how-we-work-with-fred.md) and
[Our Demo Playbook](../../wiki-demo/04-our-demo-playbook.md). Use each file as the body and enter the
title separately. Check the rendered formatting and replace navigation labels with actual saved
Wiki links. Leave the special Rules page unchanged; grant Wiki read access to an agent if needed.
The handbook is proposed demo content, not an established team policy.

### Author an offline Wiki bundle

Install the offline `fred-wiki` command from your Fred checkout with
`cargo install --path libs/fred-wiki --locked`. For new material:

```bash
fred-wiki init ./my-wiki
# Edit the generated Markdown pages, then:
fred-wiki validate ./my-wiki
fred-wiki pack ./my-wiki /tmp/my-wiki.zip
```

Each directory needs one `type: hub` page; each page needs native frontmatter and
an initial H1 title. Packing validates native pages and links and refuses to
overwrite an existing output. It needs no running Fred instance. The command's
README in Fred defines the exact profile and limits. Keep documents, workbooks
and validation material outside the page-only bundle. For the existing Acme pages,
use the command and import procedure in the [Acme journey](../../acme/README.md#wiki-the-starting-point-for-people).

[Previous: context](01-context.md) · [Guide](README.md) · [Next: evaluation](03-evaluation.md)
