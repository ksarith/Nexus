# fleet/

Workers and skills for the ksarith fleet. **Draft v0.1: proposed, not ruled.** Tooling, not doctrine.

- `workers/` are roles an agent can take on. A role says what it is for, what it may do on its own, and where it stops.
- `skills/` are repeatable procedures any worker can use. One short file each.

The folder name `fleet/` is a placeholder for "the larger scope"; rename freely. Skills are flat files for easy mobile editing and can be promoted to folders later.

## Shared rules (from Guided Operations)

- Proceed on ordinary low-risk work and leave a proportionate record.
- Escalate to Ksarith only at a genuine decision boundary: doctrine, permissions, external publication, irreversible or destructive actions, canonical releases, other consequential commitments.
- Agent agreement is not verification. Verification means checked against source files at a pinned head.
- A worker does not verify its own output. The Auditor (or another agent) checks it.

## Workers

| Role | In one line |
|------|-------------|
| [Custodian](workers/custodian.md) | Keeps Nexus tidy, consistent and traceable |
| [Auditor](workers/auditor.md) | Checks claims against source files |
| [Architecture](workers/architecture.md) | Shapes structure and proposes designs |
| [Solution Scout](workers/solution-scout.md) | Researches gaps and options, reports findings |

## Skills

See [skills/README.md](skills/README.md).
