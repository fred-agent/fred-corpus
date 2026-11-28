# Fred demo script — EM surveillance cell · 2026-07-22

Opening line to set the thread: "Three anomalies were detected today on our coastal
direction-finding network. We'll investigate with Fred: first check that we can trust the agent,
then query the data, cross-check it with our procedures, and finish on the real-time tactical
picture."

The source procedure and bulletin are in French: their terms (NIVEAU, P-21, CIRCE) are kept as is.

---

## Act 1 — Trust first (nothing to type)

Show the evaluation results: 13/14 on the SQL agent, hybrid run.
Open the trace of the failed case (ewtracks-13) and unroll it in 30 seconds:
"The agent correctly answered a different question — the gap to the SOP's regulatory threshold
instead of the ship's own profile. A clean, figured answer that a human reviewer would have
approved. Only the ground-truth evaluation caught it. That is exactly why we evaluate."

---

## Act 2 — The SQL agent, live

**Q1 — warm-up**
```
How many ships are we tracking today, and what is the civilian/military split?
```
Expected: 40 ships — 31 civilian, 9 military. Cited source: the tabular dataset.

**Q2 — aggregation**
```
Which radar station recorded the most detections, and how many?
```
Expected: RAD-TLN (Cap Cepet, Toulon), 1,775 detections.

**Q3 — the star question (the gap exists in no column)**
```
Did any ship stop transmitting for longer than the normal 5-minute cadence?
```
Expected: MV Costa Brava (CIV-ES-401), a 40-minute interruption.
Say it out loud: "This answer is written nowhere — the agent compared the consecutive timestamps
of each track."

**Q3bis — conversational follow-up**
```
Between which times exactly, and what was it doing before it disappeared?
```
Expected: 13:00Z → 13:40Z; course ~85° before, reacquired on a course of ~140°.

**Q4 — the pivot to procedures**
```
List the anomalies flagged today.
```
Expected: 12:30Z Costa Brava (freq_out_of_profile), 12:30Z Atlantique (freq_out_of_profile),
12:40Z Surcouf (df_azimuth_mismatch), 13:40Z Costa Brava (track_gap).
Transition: "Three events. Let's see what our procedures say about them."

---

## Act 3 — Hybrid SQL + RAG

**Q5 — the exercise exemption (checking all 3 conditions)**
```
The Surcouf shows an azimuth offset at 12:40Z — how should I classify this anomaly under the SOP?
```
Expected: +90° > 10° threshold → NIVEAU 3/P-21 at first reading, BUT exercise exemption:
bulletin 2026-203, entry 203-E (TRIDENT ÉCLAIR), slot 12:30–13:00Z ✓, Iroise zone ✓,
participating unit ✓ → reclassified NIVEAU 0, exercise artefact, logbook entry.
Say it out loud: "The agent checks the exemption's three conditions, not just 'there was an exercise'."

**Q6 — the multi-basin correlation**
```
Can the two out-of-profile emissions at 12:30Z be related, and how should they be handled?
```
Expected: same minute, two basins ~817 km apart (Gulf of Lion / Bay of the Seine), 25.5 and
20.8 MHz > 16 MHz civilian ceiling → multi-basin correlation rule → NIVEAU 3, P-21,
CIRCE report within 2 hours. The bulletin declares NOTHING in these basins.

**Q7 — the act 3 finale (= ewhybrid-6, already evaluated)**
```
Prepare the duty officer's summary of today's anomalies: classification level, applicable procedure, bulletin reference consulted, and events still unexplained.
```
Expected: Surcouf → NIVEAU 0 (203-E); coordinated emissions → NIVEAU 3/P-21;
Costa Brava track_gap → NIVEAU 2/P-12. Still unexplained: the coordinated emissions and the
gap + diversion — and two of the three involve the same ship.
Transition: "The same ship, twice. And where is it right now?"

---

## Act 4 — Real-time MCP + map

Needs the live tracks MCP server from fred-samples; skip this act without it.

**Q8 — live**
```
Where is the Costa Brava right now, and what is it doing?
```
Expected (MCP clock ~14:00–15:00Z): heading ~140°, ~12.5 knots, bound for the Toulon approaches.

**Q9 — the curtain**
```
Show me the tactical picture: its current position, its track since 12:00Z, and the radar coverage of the area.
```
Expected: a Leaflet map — the Costa Brava's diverted track, coverage circles, Toulon in its sights.

---

## Safety nets

- Off-target answer live → "let's look at how the agent reasoned": open the trace; it is a
  transparency demo, not a failure.
- Audience question about the firing exercise at Île du Levant → scheduled tomorrow, 23/07
  (203-C), outside the day.
- Question about RAD-ATL maintenance → 05:00–05:45, before the data starts (06:00Z), no impact.
- Times: everything is UTC (Z). Say it once at the opening.
- Long questions: copy-paste them from this file, never retype them live.
