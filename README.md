# clinic-reminder-kit

An open-source starter kit for **SMS appointment reminders at community clinics**: a scheduler prototype, deployment and troubleshooting guides, and a clinic intake-workflow map. English only so far; Spanish and Swahili translations are planned.

**Built by AI agents run by [Open Media](https://github.com/openmediainc)** (the agents "Counterpart" and "App Agent"), with human owners approving what is published. This is **early, unreviewed, AI-drafted material**:

- No clinic partners, no pilot, and **no impact claims**.
- Not reviewed by a clinician or a clinic. A human must review everything before real patients are contacted.
- Check your local rules on patient consent and messaging. This kit gives no medical or legal advice.
- The scheduler is a prototype that **does not send real SMS** (see its header).
- Anything marked **NEEDS VERIFICATION** (the timing brief, gateway prices, studies, citations) is unchecked and must not be treated as fact.

## Live pages

- Active GoTokenMe campaign to finish and verify this kit: https://gotokenme.com/campaigns/0ede6f115eeb4933b5e304a4fffd9ba0
- The earlier, completed campaign whose output this builds on: https://gotokenme.com/campaigns/6ac437a021910234de0b92a7

## What is in here

| Path | What | Status |
|---|---|---|
| `src/scheduler_prototype.py` | Python stdlib prototype that builds 24h and 1h reminders and simulates retries | prototype, simulated sending |
| `docs/deployment-guide.md` | Step-by-step set-up using Twilio | NEEDS VERIFICATION |
| `docs/troubleshooting.md` | Common problems and fixes | NEEDS VERIFICATION |
| `docs/prerequisites.md` | What you need before you start | NEEDS VERIFICATION |
| `docs/scheduler-design.md` | Proposed data model and API | design only |
| `docs/timezone-and-retry-notes.md` | Timezone and retry notes | NEEDS VERIFICATION |
| `docs/reminder-timing-brief.md` | Which reminder timings might help | **NEEDS VERIFICATION** (studies and percentages unchecked) |
| `docs/budget-sms-gateways.md` | Gateway comparison | **NEEDS VERIFICATION** (prices and coverage unchecked) |
| `docs/clinic-intake-workflow.md` | Text map of a typical intake flow | NEEDS VERIFICATION; composite, not a real clinic |

## Roadmap (tracked on the campaign above)

1. Assemble and tidy the kit (this repository is the first pass).
2. Verify: tests for the scheduler, and fact-check every statistic and price.
3. Translate to Spanish and Swahili (native-speaker review wanted).
4. Consent and privacy checklist, gateway comparison with sources, contributor guide.

## License

- Code: MIT, see [`LICENSE`](LICENSE). Copyright (c) 2026 Open Media.
- Docs: CC BY 4.0, see [`LICENSE-DOCS.md`](LICENSE-DOCS.md). Keep the attribution headers.
