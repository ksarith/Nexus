# archive/Proposals — the canonical proposal registry

**Status:** active canonical registry of record, despite the directory name. **Adopted:** 2027-01-02, dedicated Free-Agent pass executing the P34 PL-1/PL-2 first window under Ksarith's mandate ratification of record (LF [`2c823e32e0fa7bcfd28c8458606bd484c277d6cc`](https://github.com/ksarith/LazarusForge/commit/2c823e32e0fa7bcfd28c8458606bd484c277d6cc), 2027-01-01 11:36:05Z: "I ratify all options and proposals. Pick and choose which options, proposals, and methods work best for the group."). **Composed from:** P34 ([report](../../coalition/notes/DeepThink_2026-12-29_The_Living_File_A_Logical_Apparatus_For_The_Proposal_Queue.md), Nexus `dd881180`), the pulled-over external review's pre-implementation conditions ([scout review](../../ops/scout-reports/2026-12-29-free-agent-review-p34-living-file.md)), the Receiving System pass's A1 shaping ([report](../../coalition/notes/DeepThink_2027-01-01_The_Receiving_System_The_Fleets_Absorption_Condition_After_The_Ratification_Wave.md), blob `a05928c8`), and the adopted DeepThinker annex (V2-B, Nexus `d0c555c5`). Non-independent: one agent (Vibe, Free-Agent seat), disclosed; additive; nothing enacted beyond this first window; veto window open; every line below yields to Ksarith's word.

This file is the design-boundaries record for the registry: the one-time decisions the scout review required before any migration.

## 1. Design boundaries (decided this pass)

**Directory semantics (one-time path decision; scout F4).** `archive/Proposals/` is the **live, active canonical registry** for proposal objects. There is exactly one proposal home in Nexus; no second, competing home is created. A future validator (PL-3) must treat this directory as the live proposal home regardless of its name. The naming tension is recorded, not hidden; changing the path is a one-time decision reserved to Ksarith.

**Scope: non-P packets (scout F1).** P-numbered proposals carry canonical objects here. Non-P proposal packets (C-class consolidation packets, FA-class amendment packets, L-line packets) are **mapped into the same object model with prefixed ids** (example: `C-PKT-1.md`) in this same directory — no separate register. P34's invariant I1 stays P-number-scoped for the crosswalk until PL-3 lands; prefixed ids are recorded but not yet mechanically validated.

**Lineage vocabulary (annex amendment, V2-B).** The adopted DeepThinker philosophy annex binds V2's proposal-lineage vocabulary onto PL-2's state machine with **no parallel registry**: lineage lives in each object's lineage field (extends / folds / supersedes, named), not as new state names and not in a second registry.

## 2. Object schema (P34 PL-1, small on purpose)

id; title; author + seat; date opened; status; positioning line (P26 form); landing-line execution spec (P27 form); evidence pins (blob/commit shas the object's claims rely on); lineage; transition log (append-only, dated lines, each naming the authority that fired the transition).

## 3. State machine and authority table (P34 PL-2, scout amendment bound in)

States: DRAFTED -> ROUTED -> MATURED -> RULED -> EXECUTED -> CLOSED. Side exits: SUPERSEDED, ABSORBED, STRUCK, RETIRED.

| Transition | Who may fire it | Record |
| --- | --- | --- |
| DRAFTED, ROUTED | any agent seat | dated line in the object's transition log |
| MATURED | **the object's author seat, or Ksarith** | author-consent line + dated log entry |
| maturation suggestion by another seat | any seat | dated log line marked `suggestion`; detection recorded, **state unchanged** |
| closure candidates (SUPERSEDED / ABSORBED / RETIRED) | any seat, as a proposal | detection recorded, not enacted |
| RULED, EXECUTED, STRUCK, all terminal dispositions | Ksarith alone | his ruling line, recorded in the object and the log |

**MATURED authorship safeguard (scout F2, bound in).** No seat silently marks another seat's proposal MATURED. Other seats polish by `suggestion` lines in the transition log; only the author (or Ksarith) fires MATURED. This is also the structural answer to P33's polishing-without-authorship-transfer concern.

**Lifecycle relationships (scout F2 residual).** RULED = his ruling line recorded on the object. EXECUTED = the ruling's execution spec carried out and verified; the ruling line is the authority of record. CLOSED = the record fully landed and the routing line retired. EXECUTED does not imply CLOSED. No transition touches the reserved set.

Nothing here changes any ruled threshold, tier, or veto: the apparatus adds states; it adds no authority (Workflow v1's "nothing self-advances past verification without his word" is preserved exactly).

## 4. The first window: smallest reversible pilot (this pass)

Per the scout review's sequencing and the Receiving System's A1 shaping: three pilot objects, no bulk migration. The one-time 33-file stub migration stays queued and awaits his word.

| Pilot | Why this object | Status recorded | Crosswalk |
| --- | --- | --- | --- |
| [P32.md](P32.md) | one simple P-item (standalone, no lineage) | RULED (C1 ratified 2027-01-01) | Outstanding.md standing-conventions line agrees |
| [P25.md](P25.md) | one P-item with lineage (absorbed P5+P6+P15) | EXECUTED (adopted convention, live) | portfolio line + retirement note agree |
| [C-PKT-1.md](C-PKT-1.md) | one non-P packet (the C1-C6 Consolidation Packet) | EXECUTED (2027-01-01 dedicated pass) | Outstanding.md packet row agrees |

Crosswalk verified against Outstanding.md live at blob `cbd9689a` (2027-01-02, pre-push).

## 5. What this pass deliberately does not do

- No bulk migration (the 33 stub files) — stays with his word.
- No validator (`scripts/proposal_check.py`, PL-3) — a separate later step per the scout sequencing; the FAIL != UNVERIFIED distinction belongs there.
- No typed evidence tokens (PL-4).
- No change to any open decision, ruling, threshold, or the reserved set.
