---
title: Continuous SOC 2 Compliance: A Year-Round Plan
description: Continuous SOC 2 compliance explained: the year-round control calendar, how renewals work, bridge letters and how to keep your second audit routine.
date: 2026-11-20
updated: 2026-12-09
tags: SOC 2, renewal, startups
keyword: continuous soc 2 compliance
takeaways: Continuous SOC 2 compliance means your controls keep operating and producing evidence every month, not just before the audit.|After the first report, most companies renew annually, running back-to-back Type II periods so there is never a gap in coverage.|A simple control calendar — monthly, quarterly and annual tasks with named owners, spread across the year — is what makes renewals routine.|Companies that stop after their first report usually pay for a second round of remediation at renewal.
draft: false
---

**Continuous SOC 2 compliance means keeping your security controls running and producing evidence all year, so every audit simply confirms what already happens.** SOC 2 Type II tests whether controls operated over a period — so the work doesn't end when the first report arrives. Companies that treat SOC 2 as a calendar, not a project, find renewals routine; companies that stop after the first report often end up starting over.

## Why does SOC 2 need to be continuous?

A SOC 2 Type II report covers a specific period. Once it ends, customers start asking for the next one, and the next audit samples evidence from the whole new period. If access reviews, scans or backup tests stopped for a quarter, the auditor will find the gap — and it appears as an exception in the report your customers read.

Continuity also protects revenue. Enterprise buyers re-check vendors every year, and a lapsed or late report can stall a renewal or a new deal.

## How does SOC 2 renewal work?

After your first Type II report, most companies move to an annual cycle:

- **Back-to-back periods.** Each new observation period starts the day after the previous one ends — often running 12 months once the first report is out — so coverage never has a gap.
- **Annual fieldwork.** The auditor tests the new period, typically shortly after it closes.
- **Bridge letters.** Between the end of a period and the new report, management issues a bridge letter confirming no material changes. It supplements the report rather than extending the auditor's opinion, and buyers generally expect it to cover no more than about three months ([soc2auditors.org](https://soc2auditors.org/insights/soc-2-bridge-letter/)).
- **Scope updates.** New products, cloud accounts, vendors or AI features need to be added before the period starts, not discovered during fieldwork.

Type II windows are commonly 3, 6 or 12 months and the AICPA sets no fixed minimum, so many startups use a shorter first window to get a report to buyers sooner, then move to 12-month periods from the second audit onwards.

## What does a year-round SOC 2 control calendar look like?

Your own policies set the exact frequencies, but a typical calendar for a SaaS company looks like this:

![Year-round SOC 2 calendar for a 12-month Type 2 period: continuous logging and change control, monthly reviews, quarterly access reviews, annual risk assessment, policy review, pen test, BCP/DR test and incident response tabletop, then back-to-back renewal](/assets/blog/continuous-soc-2-compliance-calendar.webp){width=1200 height=900}

| Frequency | Controls and evidence |
|---|---|
| Continuous | Logging and alerting, vulnerability scanning, change approvals, onboarding and offboarding |
| Monthly | Review security alerts and open vulnerabilities; check backups completed |
| Quarterly | User access reviews; review vendor and subprocessor changes; backup restore test |
| Annually | Risk assessment; policy review and acknowledgement; security awareness training; penetration test; vendor risk reviews; incident response tabletop; business continuity and disaster recovery test |
| Every change | Update the system description when infrastructure, products or key vendors change |

Put every row on a shared calendar with a named owner. If a task has no owner, it will be missed.

## What does a SOC 2 year look like, quarter by quarter?

| Quarter | Focus |
|---|---|
| Q1 — right after the report | Review the report and any exceptions; fix root causes; update the system description; confirm the next period's dates with your auditor |
| Q2 | Run controls on schedule; complete the first quarterly access review; refresh policies and training |
| Q3 | Mid-year check: run the risk assessment, penetration test and vendor reviews; test backups and disaster recovery |
| Q4 — before the period closes | Pre-audit review of all evidence; close gaps; prepare walkthroughs and the request list |

Spreading annual tasks across the year avoids the end-of-period scramble that causes most renewal exceptions.

## How does continuous compliance fit into a SOC 2 Type 2 timeline?

A first Type 2 report typically takes about 6–12+ months from kickoff: readiness of 1–2 months, remediation of 1–6 months, then an observation window commonly 3, 6 or 12 months long, followed by fieldwork and the report ([soc2auditors.org](https://soc2auditors.org/insights/soc-2-timeline/); see [how long SOC 2 takes](/blog/how-long-does-soc-2-take/)).

Continuous compliance changes two things in that timeline:

- **The window can start sooner.** The observation period begins only when controls are operating and producing evidence. If monitoring, tickets and evidence collection are running from the end of remediation, there's no extra lead time before the window opens.
- **The next window has no gap.** After the first report, the next period starts the day after the last one ended. Controls that run every month carry straight into it, so renewal becomes another fieldwork cycle rather than a new readiness project.

The benefit of continuous monitoring shows up at fieldwork: the auditor samples across the whole window, and evidence that was collected as it happened is complete and dated.

## What changes in the second SOC 2 audit?

- **Prior exceptions get follow-up.** The auditor checks whether last year's exceptions were fixed and stayed fixed.
- **The full period is sampled.** With a 12-month window, sample sizes cover a whole year of onboarding, offboarding and changes.
- **"What changed?" matters most.** New systems, vendors, people and AI features are where gaps appear. Review changes every quarter, not at fieldwork.
- **Keeping the same auditor helps.** A firm that knows your environment usually runs a faster renewal; switch only if service, price or buyer acceptance becomes a problem. See [how to choose a SOC 2 auditor](/blog/how-to-choose-a-soc-2-auditor/).

## How do you keep evidence flowing without extra work?

- **Automate collection** for anything a system can prove — configurations, logs, MFA status, ticket histories.
- **Use tickets for recurring tasks** so every access review or restore test leaves a dated record.
- **Store evidence in one place**, organised by control, as it's created — not reconstructed the week before fieldwork.
- **Check monthly, not yearly.** A short monthly review catches a missed task while it can still be fixed.

On AWS, native posture checks can produce much of this evidence automatically — see our [AWS security assessment guide](/blog/aws-security-assessment/). A right-sized compliance tool helps here, but the calendar and the owners matter more than the software. See [SOC 2 consultant vs compliance platform](/blog/soc-2-consultant-vs-compliance-platform/).

## What breaks continuous compliance?

1. **The first report feels like the finish line** and the project team disbands.
2. **The control owner leaves** and nobody inherits their recurring tasks.
3. **The environment changes** — a new cloud account, product or AI vendor — without updating scope.
4. **Evidence lives in personal inboxes** and disappears with the person.
5. **Annual tasks bunch up** in the last month before fieldwork.

## In practice

Most of my SOC 2 work over 15+ years in security has been readiness through the report and then year-over-year renewals for SaaS companies, mostly on AWS — so the calendar above is the one we run with clients. The annual BCP/DR test is a good example: we copy backups to another AWS region, restore them there, measure the result against the agreed RTO and RPO, and add the evidence to an appendix for the auditor. Continuous compliance is what makes renewals easy. Where teams struggle is the system description and the evidence gaps that open up across the observation window, not the tooling. Startups often pay $20–30k a year for a compliance platform, yet the same audit outcome is often achievable for 20–30% of that tooling spend once the calendar and owners are in place.

## FAQ

### How often do you need a SOC 2 audit?

There's no fixed legal requirement, but most companies renew annually because customers expect a report that covers the recent past. Back-to-back 12-month periods are the common pattern.

### How long is a SOC 2 report good for?

There's no official expiry date, and SOC 2 is an attestation report rather than a certification. The market convention is annual renewal: customers expect a report covering the recent past, so most companies renew every year with no gap between periods and use a bridge letter in between.

### What is a SOC 2 bridge letter?

A letter from management covering the gap between the end of your last SOC 2 period and today, confirming no material changes to controls, so customers have assurance until the next report.

### Is the second SOC 2 audit easier than the first?

It should be, because readiness and remediation are done. It's only easier if controls kept operating during the new period; otherwise the auditor finds exceptions across the year.

### Can we switch from Type I to Type II at renewal?

Yes. Many startups start with a Type I and move to a Type II period afterwards. See [SOC 2 Type I vs Type II](/blog/soc-2-type-1-vs-type-2/).

Related: [the SOC 2 audit process](/blog/soc-2-audit-process/) and [SOC 2 cost for startups](/blog/soc-2-cost-for-startups/). See our [SOC 2 compliance and audit readiness service](/soc-2-compliance/) — including ongoing support and renewals — or [book a free scoping call](/contact/).
