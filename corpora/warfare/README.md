# Warfare

Synthetic coastal electromagnetic-surveillance corpus (HF direction-finding network, one day of
ship tracks) for testing SQL over CSV, timestamp analysis, joins with reference tables and hybrid
data-versus-procedure questions.

**Source**: synthetic — fabricated tracks, radar sites, procedure and activity bulletin; every PDF
is marked "document fictif"
**Sensitive data**: no
**Validation datasets**: `validation/dataset-warfare-tracks.json` (14 cases, SQL only) and
`validation/dataset-warfare-hybrid.json` (6 cases, SQL + procedures)
**Demo**: `demo/DEMO-SCRIPT.md`

## Source files

- `source/ship_tracks_enriched.csv` — 5,793 detections of 40 ships (31 civilian, 9 military),
  2026-07-22 06:00Z to 18:00Z, 5-minute cadence, with radar azimuth, frequency, signal and an
  `anomaly_hint` column
- `source/Ports.csv` — 9 ports; `source/Radar_Sites.csv` — 6 HF-DF stations with range and coverage
- `source/SOP-VEM-2025-04.pdf` — classification and handling rules for emission anomalies,
  including the exercise exemption
- `source/BULLETIN-ACTIVITE-2026-203.pdf` — planned activities for the week, the source of that
  exemption

## Traps

- Times are UTC and the data covers a single historical day: avoid "today" or "real time" in
  questions unless a live MCP server is connected (demo act 4 needs one from fred-samples).
- The Costa Brava tracking gap (13:05–13:35Z) has no row at all: it is found only by comparing
  consecutive timestamps.
- `validation/GROUND-TRUTH-EW.md` lists every planted fact.

[Usage guide](../../docs/architecture/README.md)
