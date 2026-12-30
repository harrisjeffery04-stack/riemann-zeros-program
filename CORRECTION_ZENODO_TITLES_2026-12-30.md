# CORRECTION — Zenodo titles: NO discrepancy (Dec 30, 2026)

The "title discrepancy" flagged earlier on Dec 30, 2026 was an artifact of a
browser-extraction step whose reconstructed Zenodo summaries cross-wired
metadata. Gemini's Round 3 review caught the chronology impossibility.
The four reconstructed zenodo_record_*.json files were WITHDRAWN and replaced
with raw `curl https://zenodo.org/api/records/<ID>` captures made at this seat.

Raw Zenodo records agree with DataCite and with the publication record on
all four DOIs:
- 25648987 — created 2026-12-26T20:44:07Z — "The 10²² Blip: A Staked Observation, a Frozen Test, and a Data-Insufficiency Verdict" — The_1022_Blip_Harris_2026_CORRECTED.pdf (44,589 B, md5 8ba4391d289c95f876de72e3b2dd874d)
- 25671377 — created 2026-12-27T00:00:13Z — "The Zeros Cast: A Per-Address Read of the First Two Million Riemann Zeros — Method and Full Record" — The_Zeros_Cast_Harris_2026_CORRECTED.pdf (53,508 B, md5 12223fe11c8b47c10232f4a58b364443) + riemann_zeros_cast_packet_2026-12-19.zip (185,871 B)
- 25703132 — created 2026-12-28T02:24:50Z — "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables" — PAPER1_PACKAGE_2026-12-27_REV2.zip (28,193,669 B, md5 2929923eefeb588f7063da5f25db6934) + PAPER1_PROVEN_ZEROS_PUBLISH_2026-12-27.pdf (28,703 B)
- 25726045 — created 2026-12-28T19:08:27Z — "The 10²² blip, read on proven zeros: a preregistered correct negative" — PAPER2_BLIP_PUBLISH_2026-12-28.pdf (163,064 B) + PAPER2_PACKAGE_2026-12-28.zip (257,617 B)

The README's DataCite titles stand. Raw payloads: zenodo_raw_<ID>.json in the
review packet folder and in gemini_delivery/.
