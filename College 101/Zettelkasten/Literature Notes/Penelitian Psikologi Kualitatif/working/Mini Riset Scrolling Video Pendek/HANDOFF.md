# Handoff: UAS Mini Riset Penelitian Psikologi Kualitatif

Started 2026-12-11. Suji: "do it all yourself, tell me which decision you make and the why, ping me when you need me." Also: push study files straight to the Zettelkasten repo (public visibility is fine for this study). After any context compaction, re-read this file and the other working files before continuing.

## Assignment (Materi 9 PDF 14 to 15, Fafnir slides)
- Word manuscript plus six appendix files, uploaded at Sipejar Pertemuan 16 in UAS week. Template is a UM Google Doc that Suji has to download.
- Article: Abstrak, Pendahuluan (2a to 2d), Metode (3a to 3f), Hasil (participant description, concept map figure, map flow, narrative per category, quotes), Diskusi, Referensi.
- Appendices: Panduan Wawancara, all verbatims, recordings, Output Tahap 1, Output Tahap 2, Peta Konsep.
- Asdos (2 Nov consultation): add the impact of scrolling per participant to the results.

## Files
- Canonical (to be created): `Penelitian Psikologi Kualitatif/Mini Riset Scrolling Video Pendek.md`, built from the accepted proposal plus new sections. The proposal file stays as the UTS record.
- Appendices: `Penelitian Psikologi Kualitatif/Lampiran Mini Riset/` holds `Output Tahap 1 - Koding.md`, `Output Tahap 2 - Kategorisasi.md`, `Peta Konsep.svg` and `.png`.
- Generators in this folder: `koding.py` (all codes, interpretations, categories), `pola.py` (Stage 2 pattern narratives), `build_tahap1.py`, `build_tahap2.py`, `cek_kutipan.py` (checks every "quote" (CODE) against the verbatim). Rerun the builders after changing the codes.
- Section drafts: `bagian-hasil.md` (done, 48 quotes verified).

## Analysis decisions
- Inductive coding per transcript (Materi 8 PDF 8), then cross-case categorisation, then the concept map. This matches the course's Tahap 1 to 3. On 2026-12-11 Bu Mutia said only thematic analysis is graded, so the analysis is now framed as Braun & Clarke (2006) thematic analysis inside the hermeneutic phenomenology design; IPA and Eatough & Smith were removed.
- 7 themes, 28 categories, ordered along the experience: pemicu, niat, kesadaran, melanjutkan, berhenti, sesudah, penilaian dan dampak.
- Core finding: deadline distance and task load, not the intended break length, decide whether students keep going. Only RR holds a timed intention (Pomodoro). R measures the break by mood, and A sets no limit.
- Each participant experiences continuation differently: R waits for mood, A is aware but carried along (habit), RR regrets it while justifying the rest.
- SO data only corroborate visible behaviour. SO2 observed RR in social settings, not study, so it is weak triangulation.

## Diskusi sources verified (ledger in the proposal working files, plus Hossain p. 23 to 25)
- Hossain et al. (2024): scheduled triggers with timers go with recovery and feeling refreshed. Unscheduled state-led triggers (boredom, frustration, tiredness) and notification-led triggers go with prolonged use and procrastination. PDF pages XX:23 to XX:25.
- Tran et al. (2019): ending triggers are competing demands (including co-present companions), the 30-minute ick factor and recycled content (hlm. 6). Meaningfulness (T4).
- Anderson & Wood A5, Lyngs L3 and L4 (EVC falls with delay), Baumeister B4 and B6, Nawaz E9, Rixen E2.

## Open questions for Suji (batch them)
1. Did the 3-day diary, the screen-time records and the observation field notes actually happen? There is no trace of them in the files. The Metode was written without them.
2. Has SO3 been interviewed since?
3. Member checking: done?
4. A second coder: can a group member review the codes? Metode currently describes single-coder coding, with no claim of a second coder.
5. P3's program is Teknologi Rekayasa Sistem Elektronika. Is it UM?
6. The interviews ran 24 to 38 minutes, not the 60 the proposal promised. This is stated as a limitation.

## Status 2026-12-11
- Done: Tahap 1, Tahap 2, Peta Konsep, Panduan Wawancara (copied from proposal Lampiran 1), and the article `Mini Riset Scrolling Video Pendek.md` built by `build_kanonis.py` from the proposal intro plus `bagian-abstrak.md`, `bagian-metode.md`, `bagian-hasil.md`, `bagian-diskusi.md`. Edit the bagian files, then rerun the builder.
- Metode removed the diary, observation, screen-time records, member checking and second-coder claims, pending Suji's answers. Parry et al. (2021) dropped from the references (cited only for screen time).
- Audit passed: 0 semicolons, 0 em dashes, 25 references reconciled both ways, abstracts 195 and 184 words, every quote verified.
- Not done: external review of the assembled article, Word export (needs the UAS template from Suji), peer assessment form, recordings appendix (audio files are Suji's).

## Suji's answers (2026-12-11)
1. No 3-day diary was done (the proposal had promised one). The observation notes and screen-time records were not done either. The paper stays without them.
2. SO3 was not interviewed. The paper says so.
3. No member checking yet. Left out of the paper.
4. A group member will review the codes. Add a second-coder sentence to the Metode only once that has actually happened.
5. A is a UM student. UM was added to the Hasil and Metode (program sarjana dan sarjana terapan).
6. The interviews being shorter than 60 minutes, and the leading questions, must NOT appear in the paper. All interview durations were removed (Tabel 1, Metode, Hasil, Diskusi limitations).
- Suji said "go ham": external review dispatched on the CLAUDE.md default reviewer, codex deepseek-flash at high.

## Review round 1 (2026-12-11)
- Reviews: codex deepseek-flash high (`review-findings-codex.md`), then Suji asked for an Opus 5.5 medium subagent (`review-findings-opus.md`). Opus findings were verified against the transcripts and were stronger.
- Suji: "delete [the diary] and go with the fixes". The diary, screen-time and observer lines were removed from `Panduan Wawancara.md`. Suji pasted three diary entries said to be from R, RR, A. They contradict the interviews (wrong week, RR "skripsi", A's limits and Reels), so they were NOT used. Never add them.
- Fixed: R has a loose felt limit (.051, .115), not "no intention". Awareness often stops the break (.111, P3 .151). R and A weigh the deadline, RR weighs task load (.058). RR's breaks open by timer. Repeated content ends the session only for A. Meaningfulness is R and RR only. SO1 counter-evidence (.026 games/WA, .056 rarely told off) added. Prompted answers are reported as answers to prompts. "Memperluas Tran" softened. The conclusion now answers all four research questions. Metode got a niat definition, the theory role, actual consent wording, and softer reflexivity. K3.4 renumbered to K3.3. Map labels updated.
- Still open for Suji: recruitment procedure, SO2 crowded setting with RR nearby (limitation?), the RR/SO2 interview date, R's age, the Hossain preprint vs published version.
