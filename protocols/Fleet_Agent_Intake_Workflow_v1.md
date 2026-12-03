# Fleet Agent Intake — Workflow v1

Working protocol for the **Fleet Agent Intake** surface.

## The rule underneath everything

Notion / Nexus here is **working tooling, not doctrine** — the repositories remain the canonical records.  

An agent review (Grok, ChatGPT, Claude, anything) is **unverified input** until each repository claim has been confirmed against the live repository text.  

This does not prevent agents from researching, drafting, reconciling, cross-linking, correcting their own working notes, or making other bounded and reversible improvements within their assigned role.  

Use **Guided Operations — Working Practice v0.1**: proceed on ordinary low-risk work, leave a proportionate record, and escalate only at a genuine human decision boundary.  

Human rulings remain required for reserved decisions and consequential actions.

## The four statuses

1. **New** — an intake row + page exist. The page should carry: source agent, date, repo head SHA the review ran against, and the review text verbatim or linked.
2. **Verified** — automated sweep has checked every finding against the live repo head, with per-finding citations; invented files/quotes count the finding Refuted. Counts filled in (Verified / Refuted Findings columns).
3. **Relayed** — a verified summary has reached Ksarith (chat and/or in-repo findings-only deposit per repo rules).
4. **Recorded** or **Refuted** — terminal. Recorded only after Ksarith’s ruling, in the owning repo’s own records. Findings-only pseudo-audits never advance Last Audit / Auditor / version (Rule 8, Rule 10 / AP-035, EIP-020).

### Repo-specific overrides

- **Parlay**: anything beyond findings goes through Parlay’s own lifecycle (nothing self-advances).
- **CogitoEngine / Astroid-miner**: review-and-observe only per the 2026-11-05 rulings.
- **LazarusForge**: findings-only deposits in the owning file’s sidecar Resolution Log.

## How Ksarith uses it day to day

- Drop in an intake: create a row, fill Source Agent, Repository, Intake Date, and paste the review text. Pin the head SHA if the reviewer stated one.
- Read the sweep report as a useful aid, not as a substitute for judgment or source evidence.
- Focus human attention on direction, trade-offs, disputed evidence, and reserved rulings.
- Agents complete ordinary research, comparison, drafting, reconciliation, and reversible preparation.
- Ask for human input when it changes the decision or crosses a reserved boundary.

## Automation

A daily scheduled sweep walks all rows not in a terminal status, verifies against the live repos, updates statuses and counts, and reports.

## Change control

This protocol is v1. Changes to it are Ksarith’s calls, same as everything else in the fleet.
