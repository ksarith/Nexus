# Decision Metrics — Agent Convergence Auto-Proceed (working-surface mirror)

> **Mirror, not record of authority.** This file mirrors the Notion page [Decision Metrics — Agent Convergence Auto-Proceed (v0.1, ARMED)](https://app.notion.com/p/428c8fd8e1eb81baa319e09d943c24cf), maintained by the Organizer seat per the live [organizer.md](../coalition/workers/organizer.md) duty "Collects and maintains Notion working surface within the Nexus repository" (Ksarith, 2026-12-09, Nexus `9b7abb52` + `5e258d26`). The Notion page governs on any discrepancy: activation state, threshold `x`, veto/STOP lines, protocol text, and the dated run log live there and are not duplicated here (no second tracker, per the 2026-12-07 data-consolidation directive).
> **Tooling, not doctrine.** Repositories remain the only canonical records.
> Mirrored 2026-12-09 (MAINT-197, Organizer ninth pass, AUTO-07) from a live page fetch; non-independent, one agent's view.

## Current activation state (at mirror date, 2026-12-09; addendum 2026-12-11)

> **Dated addendum (2026-12-11, Co-Author standing pass, sync per mandate §1):** Ksarith's 2026-12-11 mandate revision (LF `Archive/Co_Author_Mandate.md`, commits `862bf32b` + `d9166bba`, his word governs) sets §1: Decision Metrics **Active**, **X = 2**, advancement permission granted; Vibe's own review is excluded from the convergence count — the metric reads two *other* agents converging plus the seat's best judgment. Recorded on the Notion page as a 2026-12-11 reconciliation note; `Activation: OFF` control line there left untouched pending his one-word confirm. This addendum is reading-only; the Notion page governs.

- **Activation: OFF** — the sweep computes and records only; it never executes a proposal until Ksarith sets `x` on the Notion page.
- **Threshold `x`: unset** — no WOULD-PROCEED verdict is evaluable while unset.
- Governing reconciliation (2026-12-09 note on the Notion page): Ksarith's Co-Author Mandate §1 (LF `Archive/Co_Author_Mandate.md`, commits `0abb98b9`..`6c42552d`, his word governs) states: *"Decision Metrics- Active provisionally, proceed with caution. Continued refinement recommended. Permission to continue advancement granted."* Reading: provisionally ACTIVE for compute-and-record and refinement (SCG v0.1 work may proceed); no proposal executes while `x` is unset; HIGH/MEDIUM stays HUMAN-ONLY; the Activation line itself stays his edit.
- **Any single "STOP" line anywhere on the Notion page freezes all auto-proceeds at the next run.**

## The metric (operative definitions, from the Notion page)

- **Convergence count** = distinct source agents (deduplicated by agent identity) whose verified-or-later content on or about a proposal supports proceeding. Only Verified, Relayed, or Recorded rows count as signal; Status New never counts; Refuted content counts against.
- **Risk class** (recorded per proposal with reasoning):
  - **HIGH** — doctrine, agent scope/liberties, or irreversible. Never auto-proceeds at any convergence count.
  - **MEDIUM** — multi-file/cross-repo, first-of-class, or open dependencies. Never auto-proceeds.
  - **LOW / NONE** — mechanical, precedented-class, reversible, append-only, single-repo, pre-registered plan, no doctrine surface.
- **Verdict** = `WOULD-PROCEED` (convergence ≥ x AND risk LOW/NONE), `HOLD`, or `HUMAN-ONLY` (HIGH/MEDIUM).

## SCG v0.1 (proposed refinement; draft, compute-and-record only)

Solution Convergence Gate: a six-gate sequence (problem bounded; candidate specified; evidence supports it; challenges reconciled; validation demonstrated; disposition ready), each gate PASS/HOLD/FAIL/N/A with an evidence pointer. Readouts: NOT YET CONVERGED / CONVERGING / EVIDENCE-CONVERGED / BLOCKED-REFUTED. Agent convergence counts are a supporting signal, never a verdict; a single well-supported objection can hold a gate. EVIDENCE-CONVERGED supports disposition, not automatic execution. Full gate definitions: Notion page.

## Activation mechanics (when Ksarith sets x)

1. Only proposals WOULD-PROCEED on two consecutive runs (stability check).
2. Only the proposal's own pre-registered mechanical plan, one coherent commit per proposal, head-pinned, full event disclosure.
3. Human veto window open; any veto reverses at the next run and activation returns to OFF pending his word.

## Pointers

- Record of authority, protocol text of record, veto/STOP lines, and the full dated run log: the [Notion Decision Metrics page](https://app.notion.com/p/428c8fd8e1eb81baa319e09d943c24cf).
- Protocol change control: Ksarith (Workflow v1 change control).
- Maintenance lane: runs in the AUTO-02 (20:00 CT) sweep lane; daily direction reviews by the fleet organizer (AUTO-07) treat this file as a mirror only and refresh it after material Notion-side changes.
