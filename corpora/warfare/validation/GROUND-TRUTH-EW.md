# Ground truth — ship_tracks_enriched.csv (EM surveillance demo)

Synthetic data. Window 2026-07-22 06:00Z → 18:00Z, 5-minute cadence (145 steps).
The 72 rows of the team's original file are preserved (12:00–12:50Z), with one exception:
4 ships were moved out to sea (their original positions were on land), with kinematics,
frequencies, signals and azimuth errors preserved — including the Surcouf's +90°.
Moved: MV Provence, MV Atlas, FS Surcouf, MV Atlantique.

## Key figures
- Rows: 5793 | Ships: 40 (9 military, 31 civilian)
- Detections per radar: {'RAD-ENG': 1450, 'RAD-MRS': 438, 'RAD-TLN': 1775, 'RAD-ATL': 725, 'RAD-COR': 390, 'RAD-BRE': 1015}
- Reference tables: 9 ports (Ajaccio added), 6 radars (RAD-COR Cap Corse added)

## Anomalies (the demo's thread)
1. 12:30Z — MV Costa Brava (CIV-ES-401): freq_out_of_profile, Gulf of Lion, RAD-MRS
2. 12:30Z — MV Atlantique (CIV-FR-102): freq_out_of_profile, Bay of the Seine, RAD-ENG (same minute, different basin)
3. 12:40Z — FS Surcouf (MIL-FR-002): df_azimuth_mismatch, Iroise Sea, azimuth offset of exactly +90.0°
4. 13:00→13:40Z — MV Costa Brava: tracking gap (no rows 13:05–13:35, 7 missing steps),
   reacquired at 13:40Z flagged track_gap, then a course diverted to the SE (~140°) towards the Toulon approaches

## Deliberate traps for the SQL agent
- "How many anomalies?": 4 flagged rows, but 3 scripted events + 1 reacquisition — and the gap
  itself (missing rows) can only be detected by analysing consecutive timestamps.
- The Costa Brava and the Atlantique emit out of profile IN THE SAME MINUTE in two different basins:
  a good answer to "are these anomalies related?" must notice it (possible coordination).
- The Surcouf's azimuth offset can be checked geometrically (radar→ship bearing vs recorded azimuth).
- Required joins: tracks × Radar_Sites (range, position), tracks × Ports (home port, distance).
