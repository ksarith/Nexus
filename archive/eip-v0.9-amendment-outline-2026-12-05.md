---
title: EIP v0.9 Amendment Outline (for drafting, not adoption)
date: 2026-12-05
prepared_by: Claude (non-independent; an AI agent subject to the protocol it outlines)
status: Outline only. Not a draft of the protocol text, not a ruling, not adopted. Basis: live `Admin/External_Intake_Protocol.md` v0.8 (blob 9662a62e5a35b73a3a56a2f272cf63317e665fea, read and hash-checked 2026-12-05), the 2026-12-03 Ruling Brief, and ChatGPT's 2026-12-05 review.
---

# Purpose

Give the human a short, checkable list of what a v0.9 would change and why, before any protocol text is drafted. Per the proposed interim ruling, v0.9 is authorized for drafting, not adoption. Landing would go through the proposal lane (a dated proposal file), not an edit to the live EIP, and ratification is the human's.

# 1. Scope and surfaces (§1)

- Name the surfaces that actually carry inbound agent reviews: Fleet Agent Intake (Notion), Nexus (GitHub-native mirror), the Forge External Review Queue, and the Fleet Daily Review pages. The current §1 lists Class A through D and says unlisted surfaces are closed, so today those surfaces are technically unlisted.
- Decide which class each belongs to (A, C, or a new class) rather than letting classification follow tooling.
- Keep Class B closed. Keep Class D closed.

# 2. Two meanings of "Status" (R2)

- R2 says inbound artifacts never advance "any Status." In the repository this means Status fields in File State and similar. The intake database also has a workflow Status (New, Verified, Relayed, Recorded, Refuted).
- The Ruling Brief reads R2 broadly: even a narrow New to Verified write conflicts as written. That is the human's reading to confirm or narrow.
- Define two terms: **repository Status** and **intake-workflow state**, and state which transitions each actor may make. Do not infer the answer from current practice.

# 3. Permitted automated actions

Default for any automation that reads inbound text: read-only toward intake rows and repositories, plus reporting.

| Action | Proposed default | Needs |
|---|---|---|
| Read intake rows and pages | Allowed | Disclosure as a tool-holding session (Class A deviation) |
| Verify against live repository | Allowed, report only | Pinned head SHA and citations in the report |
| Write Verified, counts, notes, Ruling Owed to a row | Not allowed (deferred) | A separated verifier role and a human ruling |
| Create a New row | Decide explicitly | Human ruling; currently permitted by automation #5's prompt |
| Relayed, Recorded, Refuted | Human only | Existing R2 and §0 disposition holder |

# 4. Role separation and the structural limit

- §0 defines an intake reader (no tools), a read-only no-network verifier, and a human disposition holder. The sweep read raw reviews while holding Notion and GitHub write tools, which is none of these roles.
- State plainly, as EIP-001 already says, that the permit-list is enforced at prompt level only. An agent that reads untrusted input while holding write-capable tools relies on behavioral restraint, not isolation. v0.9 should say this directly and avoid wording that implies the risk is solved.
- Decide whether a Class A paste into a tool-holding session stays a "disclosed deviation" or needs a stricter rule once automated sweeps exist.

# 5. Trial, review and lapse (§5)

- Record the history accurately: v0.8 trial lapsed under §5 on 2026-11-30; interim continuation effective on the ruling date; review date (proposed 2026-12-20).
- Require the usage-evidence report (artifacts per channel and class, verified/rejected/unverifiable findings, incident candidates, cap events, EIP-001 to EIP-003 status) before the next review. The Sunday portfolio audit can prepare it.
- Option for the human: the lapse default currently also makes the protective rules dormant. Consider whether lapse should end Class B opening and the issue template, while the protective handling of existing Class A and Notion intake continues until the file is explicitly retired. This changes the §5 mechanism and is a human decision.

# 6. Housekeeping (low risk)

- File header still reads "Version 0.8 - Candidate"; update when the status is ruled.
- The issue template does not exist and remains held until the R13 dry run (EIP-003); keep the held note.
- Update the Intake Log row-format note if the Notion surfaces are added.

# 7. Decisions the human has to make

1. Adopt, amend or reject the interim ruling wording.
2. Confirm which meaning of "Status" R2 covers.
3. Class each surface in section 1.
4. Whether automation #5 may create New rows during the pause.
5. Whether lapse should leave the protective rules in force.
6. Review date and who prepares the usage-evidence report.

# 8. Not verified

I read the live EIP and the Ruling Brief; I did not read the Intake Log after about 2026-11-08, any Slack content, or the automation settings. Whether other writers to the intake database exist is unknown.
