# Registers

In-repo findable indexes. Solve the *not findable later* problem by convention, without replacing systems of record.

## What is registered here

| Register | Fed by | Purpose |
|----------|--------|---------|
| [<class-1>/](<class-1>/) | `<skill-name>` | <one-line purpose> |
| [<class-2>/](<class-2>/) | `<skill-name>` | <one-line purpose> |

## How to use a register

Each register folder contains:

- An `index.md` listing entries, newest first or grouped by status.
- Individual entry files named `YYYY-MM-DD-<slug>.md`.
- A `CONVENTION.md` explaining the entry format for that register.

When a skill produces an artefact that feeds a register, the skill's workflow includes promoting the entry to the register. Do not skip this step. The register is what makes the artefact findable next month.

## What registers are not

- Not systems of record. The authoritative record stays in Jira / ServiceNow / Confluence / etc. The register links to it.
- Not dashboards. Registers are listings. If you want counts or charts, derive them from the register.
- Not static. Registers are living; updated as artefacts are produced.
- Not exhaustive. Register only what the relevant skill produces. Do not retroactively log historical artefacts.
