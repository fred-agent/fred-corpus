# Business

Public procurement notices for testing opportunity summaries over real-world tender documents:
need, deadlines, selection criteria and what the notice leaves unspecified.

**Source**: public notices downloaded from TED (EU Official Journal) and BOAMP, 2026; the PPTX is a
generic capture-plan template
**Sensitive data**: no — but the notices carry the buyer contact details published with them
**Validation datasets**: [`validation/dataset-business.json`](validation/dataset-business.json)
(8 cases, French and English). References use these archived PDFs, not current procurement status.

## Source files

- `source/2026-Ireland-Rails-fr.pdf` — TED 43921-2026, contract notice: high-speed data services
  for two rail traffic control centres
- `source/Danish-ministry-of-defence-2026-fr.pdf` — TED 160551-2026, prior information notice:
  Surface to Air Missile Operation Centre
- `source/Hebergement-severuves-St-Maur-Des-Fosses-2026-fr.pdf` — BOAMP 26-74784, award notice:
  municipal server hosting and maintenance
- `templates/Generic-Capture-Plan-Template.pptx` — a capture-plan structure to hand to an agent
  separately; do not ingest it as notice evidence

## Reference locations and traps

| Cases | Source sections |
|---|---|
| `business-rail-scope` | Irish Rail 2.1 / 5.1, PDF pages 1–2 |
| `business-rail-deadlines` | Irish Rail 5.1.11–5.1.12, page 3 |
| `business-rail-commercial` | Irish Rail 5.1.3–5.1.5, page 2 |
| `business-rail-missing-criteria` | Irish Rail 5.1.9, page 3: referral to absent market documents |
| `business-samoc-status` | Danish notice type on page 1; 2.1.4 / 3.1.5, pages 2–3 |
| `business-hosting-result` | Saint-Maur 6.1 / 6.1.4, pages 3–4 |
| `business-hosting-weights` | Saint-Maur 5.1.10, pages 2–3 |
| `business-notice-types` | The three notice headings and Saint-Maur section 6.1 |

An award-notice heading does not imply a winner: Saint-Maur explicitly has none. The Danish
RFI does not promise a later tender. Irish Rail's midnight UTC deadlines are not noon. Do not
transfer selection criteria from one notice to another or fabricate documents referenced by a PDF.

[Usage guide](../../docs/architecture/README.md)
