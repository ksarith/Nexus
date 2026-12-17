# Decision Metrics — First-Light Checklist

> **Proposal, not doctrine.** Suggested path: `ops/decision-metrics-first-light-checklist.md`. Mirror-first; the Notion control page governs. Non-independent (Claude, one agent's view). Changes no activation, threshold, veto, or protocol text. Ksarith may strike it.

**Goal:** two consecutive clean Step-5 run lines, then the first real WOULD-PROCEED on a LOW proposal. No formula changes until both runs are in.

## Before the next scheduled run (human, ~2 min)

1. Control page reads Execution ON, x = 2, and carries no STOP line.
2. Workflow v1 shows no pause directive.
3. Pick **one candidate** LOW proposal. It must carry a pre-registered mechanical plan inside the proposal itself. Without one it cannot execute even at WOULD-PROCEED.
4. If the new decision-metric input fields exist on Fleet Agent Intake, fill Proposal ID on the candidate's rows. Leave Last Evaluated for the sweep.

## Run 1 — pass criteria

- Run line appended to the control page with the UTC/CT header (v2.2).
- Per proposal: convergence count with cited rows, risk class with reasoning, verdict, trend vs prior run.
- Vibe excluded from the count. Only Verified/Relayed/Recorded rows count.
- If Step 5 cannot run, the MAINT entry says so explicitly (v2.4). A silent skip is a fail.

## Run 2 — pass criteria

- Same as Run 1, and the candidate shows WOULD-PROCEED with a streak of 2.
- A pass here restores the stability chain. Reliability counts as restored only after this run.

## Execution gate (unchanged, restated)

WOULD-PROCEED on this run **and** the previous run, risk LOW/NONE, pre-registered plan, head-pinned single commit, human veto window open. HIGH/MEDIUM stays HUMAN-ONLY at any count.

## Do not

- Retro-compute missed run lines (protects the evidence base).
- Refine formulas or add layers between Run 1 and Run 2.
- Count a run that dropped Step 5 or logged "activation unreadable".

## Optional ruling line

`RATIFY P8` (DeepThinker 2026-12-15): ratifier-load line in Decision Metrics, reporting-only. It adds measurement and changes no thresholds.
