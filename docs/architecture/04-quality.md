# 4. Quality and contributions

These are development regression sets. They help find defects; they are not held-out benchmarks
or evidence that a Fred release has already passed.

```mermaid
flowchart TB
    S["Cases grounded in source evidence"] --> C["Check JSON and frozen snapshots"]
    C --> E["Verify access and run the cases"]
    E --> V["Review evidence and retain the report"]
```

## Dataset contract

A file is an object with a `cases` list, not a bare array. The complete dataset convention in this
repository requires `name`, `version`, `author` and 1-200 cases with the following fields:

| Field | Meaning |
| --- | --- |
| `external_id` | Stable, unique case identifier within this dataset |
| `input` | Self-contained question sent to the tested agent |
| `expected_output` | Reference answer for the reviewer/judge; equivalent wording is acceptable |
| `tags` (optional) | Descriptive categories; these do not enable tools or enforce assertions |

Use an [existing dataset](../../corpora/business/validation/dataset-business.json) as the shape
example. Case IDs may recur in a documented subset: the W0 smoke repeats one Wiki pilot case.

## Update a corpus

| Change | Maintenance rule |
| --- | --- |
| New corpus | Use `corpora/<kebab-case-name>/`; add sources, validation and a short local README |
| New dataset | Name it `dataset-<corpus>[-<variant>].json`; record provenance and source locations |
| Changed question, answer or tags | Preserve IDs and increment `version`; do not rewrite a completed run's reference |
| Changed source | Recheck affected answers; respect the Wiki pilot's frozen [evidence manifest](../../acme/validation/wiki-pilot-evidence.json) |
| Acme content or workflow | Keep sources under their organization/team/project destination; update `acme/README.md` and keep reviewer-only variants in `acme/validation/` |
| Standalone corpus workflow | Keep its procedure beside the corpus and its answers in `validation/`; do not duplicate sources |
| Native Wiki content | Keep authored Markdown in its own subtree; use Fred's shared offline validator and packager described in [usage](02-usage.md#author-an-offline-wiki-bundle), not a second corpus-specific parser |

Use explicit snapshot dates, distinguish missing evidence from proof of absence, and include
unanswerable cases where useful. Each case runs independently. Keep reference answers and scoring
instructions outside all resources available to the tested agent.

## Local check

From the repository root, with Python 3 and no external dependencies:

```bash
python3 scripts/validate.py
```

This covers datasets in `corpora/*/validation/` and `acme/validation/`. It checks fields,
non-empty references, unique IDs/questions, dataset identities and the Wiki
pilot's frozen hashes/smoke subset. It exits nonzero on failure. It does not recalculate every
reference answer or prove ingestion, tool behaviour or release readiness.

## Provenance and rights

Use public sources or explicitly fictional data. Preserve attribution and record known rights in
the corpus README; public access alone is not a redistribution licence. Public papers and notices
may retain original authors, organizations and published professional contacts. Never add private
company material, private personal data, credentials or environment-specific run reports.

[Previous: evaluation](03-evaluation.md) · [Guide](README.md) · [Repository home](../../README.md)
