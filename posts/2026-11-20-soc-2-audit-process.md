---
title: SOC 2 Audit Process: What Happens, Step by Step
description: The SOC 2 audit process step by step: scoping, readiness, remediation, choosing the auditor, the Type 2 window, fieldwork, the report and renewal.
date: 2026-11-20
updated: 2026-12-09
tags: SOC 2, audit, startups
keyword: soc 2 audit process
takeaways: The SOC 2 audit process runs from scoping and readiness through remediation, auditor selection, a Type 1 date or Type 2 window, fieldwork, the report and annual renewal.|Only a licensed CPA firm performs the examination and issues the report; most of the work before fieldwork sits with your team.|Plan about 3–6 months from kickoff to a Type 1 report and 6–12+ months to a first Type 2.|Fieldwork usually takes about 2–6 weeks, with a draft report within about 3 weeks and the final 1–2 weeks after you approve it.|Exceptions don't mean failure, but significant ones can lead to a qualified opinion, so recurring controls must run through the whole window.
draft: false
---

**The SOC 2 audit process has eight steps: agree scope, run a readiness assessment, fix the gaps, choose a licensed CPA firm, then either test design at one date (Type 1) or run an observation window (Type 2), go through fieldwork, receive the report and renew each year.** Only an external auditor from a licensed CPA firm can perform the examination ([Cloud Security Alliance](https://cloudsecurityalliance.org/articles/what-is-soc-2-complete-guide-to-soc-2-reports-and-compliance)), but most of the work, and most of the risk, sits with your team before the auditor arrives.

Plan on about 3–6 months from kickoff to a Type 1 report and 6–12 months or more to a first Type 2 ([SOC 2 timeline guide](https://soc2auditors.org/insights/soc-2-timeline/)). Knowing what happens at each step is the easiest way to avoid delays and exceptions.

## What are the steps of the SOC 2 audit process?

![SOC 2 audit process flow in eight steps: scope, readiness, remediation, auditor selection, Type 1 date or Type 2 observation window, fieldwork, report and annual renewal, with typical durations](/assets/blog/soc-2-audit-process-steps.webp){width=1200 height=900}

| Step | What happens | Typical duration | Owner |
|---|---|---|---|
| 1. Scope | Pick criteria, systems, report type and target dates | Part of readiness | Leadership |
| 2. Readiness | Gap assessment against the Trust Services Criteria | 1–2 months | Your team, often with a consultant |
| 3. Remediation | Implement missing controls, policies and evidence collection | 1–6 months, depending on maturity | Your team |
| 4. Auditor selection | Compare licensed CPA firms on identical scope; sign the engagement letter | Overlaps with readiness | Leadership |
| 5. Type 1 date or Type 2 window | Type 1 tests design as of one date; Type 2 controls operate and generate evidence | Type 2 window commonly 3, 6 or 12 months | Your team |
| 6. Fieldwork | Walkthroughs, evidence requests and sample testing | About 2–6 weeks | Auditor + control owners |
| 7. Report | Draft review, management representation letter, final report | Draft within about 3 weeks; final 1–2 weeks after approval | Auditor + management |
| 8. Renewal | Next period starts; recurring controls keep running | Usually annual | Your team |

Sources: readiness, remediation, window and end-to-end ranges from the [SOC 2 timeline guide](https://soc2auditors.org/insights/soc-2-timeline/); fieldwork and report timing from the [Cloud Security Alliance](https://cloudsecurityalliance.org/articles/how-long-does-it-take-to-complete-a-soc-2-audit). Our guide on [how long SOC 2 takes](/blog/how-long-does-soc-2-take/) breaks the calendar down further.

## How is a SOC 2 audit scoped?

You decide which Trust Services Criteria are in scope (most startups start with Security only), which product, cloud accounts, people and vendors are included, whether you need a Type 1 or Type 2, and the period being tested. Scope drives cost and effort more than anything else, so set it deliberately and write it down. See [which criteria you need](/blog/soc-2-trust-services-criteria/) and [Type 1 vs Type 2](/blog/soc-2-type-1-vs-type-2/).

If you build on LLMs, decide early how AI providers will appear in the system description. They are usually treated as subservice organizations and carved out; see [does SOC 2 cover AI vendors?](/blog/does-soc-2-cover-ai-llm-vendors/).

## What happens during readiness and remediation?

Readiness compares your current controls against the criteria and produces a gap list and a plan. A readiness assessment with a third party typically takes 1–2 months, and remediation 1–6 months depending on how much security you already run ([SOC 2 timeline guide](https://soc2auditors.org/insights/soc-2-timeline/)). Remediation is where the real work happens: SSO and MFA, joiner-mover-leaver, change management, logging, backups and restore tests, vulnerability management, vendor reviews, incident response and a policy set that matches how you work.

Readiness isn't formally part of the audit, but the Cloud Security Alliance recommends it for a first audit so control gaps are found before the auditor starts. A [SOC 2 readiness assessment](/blog/soc-2-readiness-assessment/) explains what it covers.

## When should you choose the SOC 2 auditor?

Choose the audit firm once your scope is stable, usually during readiness or remediation, so fieldwork dates and the Type 2 window start are on record. Send every firm the same written scope so quotes are comparable, and keep the auditor separate from whoever designs your controls: an auditor that built your controls would be examining its own work ([SOC 2 audit cost guide](https://soc2auditors.org/insights/how-much-does-a-soc-2-audit-cost)). Our [guide to choosing a SOC 2 auditor](/blog/how-to-choose-a-soc-2-auditor/) has a scorecard and the questions to ask.

## What is the difference between the Type 1 date and the Type 2 window?

A Type 1 report covers the system description and control design as of a single date, so there's nothing to wait for once controls are in place. A Type 2 adds operating effectiveness throughout a period ([AICPA SOC 2 guide excerpt](https://catalogimages.wiley.com/images/db/pdf/9781945498602.excerpt.pdf)). Three, six and twelve months are the common windows; the AICPA sets no fixed minimum ([SOC 2 observation period explained](https://soc2auditors.org/insights/soc-2-observation-period-explained/)).

During the window, every recurring control has to produce evidence: quarterly access reviews, vulnerability scans, backup restore tests, onboarding and offboarding records, training and vendor reviews. Quarterly and annual controls must fall inside the window or the auditor has nothing to sample.

## What happens during SOC 2 fieldwork?

The Cloud Security Alliance estimates information requests at about 2–3 business days and fieldwork at about 2–6 weeks, depending on scope, locations, applications and criteria ([CSA](https://cloudsecurityalliance.org/articles/how-long-does-it-take-to-complete-a-soc-2-audit)). The auditor designs procedures to obtain sufficient appropriate evidence, typically a mix of:

- **Inquiry:** interviewing control owners about how things work
- **Observation:** watching a process, such as a deployment or an access change
- **Inspection:** reviewing documents, configurations, tickets and logs
- **Sampling:** selecting items from the period, such as new hires or production changes, and checking each one

If a tested control shows exceptions, the auditor selects additional samples to judge whether the control works ([CSA](https://cloudsecurityalliance.org/articles/can-you-fail-a-soc-2-examination/)). Fast, organised answers to the request list shorten fieldwork more than anything else.

## How are exceptions handled, and can you fail?

There's no pass or fail. The report carries an opinion: unmodified (clean), or modified as qualified, adverse or a disclaimer. A qualified opinion follows deficiencies or deviations significant enough to matter; adverse is for problems that are pervasive; a disclaimer is issued when the auditor can't obtain sufficient appropriate information ([CSA](https://cloudsecurityalliance.org/articles/can-you-fail-a-soc-2-examination/)). Isolated exceptions are listed in the report, and management can usually add a response explaining the cause and fix.

## What is in the final SOC 2 report?

The draft arrives within about three weeks of fieldwork. You review the assertion, opinion, system description and test results, sign a management representation letter, and the final report follows one to two weeks after you approve the draft ([CSA](https://cloudsecurityalliance.org/articles/how-long-does-it-take-to-complete-a-soc-2-audit)). A Type 2 report contains:

1. **The service auditor's opinion**
2. **Management's assertion**
3. **The description of the system:** services, infrastructure, people, processes, data and subservice organizations
4. **The auditor's tests of controls and results**, including exceptions (Type 2 only)

Buyers read the opinion, the period and the exceptions first.

## What happens after the report?

A SOC 2 report has no official expiry, but buyers expect a recent period, so the market convention is to renew annually. The next window usually starts the day the last one ends, which keeps coverage continuous. See [continuous SOC 2 compliance](/blog/continuous-soc-2-compliance/).

## In practice

I've taken SaaS companies, mostly on AWS, through this whole process, from readiness to the first report and then year-over-year renewals. Two parts get underestimated. The first is the system description: it has to match the real services, infrastructure, data flows and subservice providers, and the auditor tests against it. The second is evidence gaps across the observation window, where one missed quarterly review surfaces months later in sampling. So we write the description early and put recurring work on a calendar inside the window, including the annual BCP/DR test with a cross-region restore on AWS, measured against RTO and RPO and written up as an evidence appendix, and an in-house penetration test with findings mapped to SOC 2 evidence and retesting included. With controls running continuously, renewals stop being a project.

## FAQ

### Who performs a SOC 2 audit?

An external auditor from a licensed CPA firm. Consultants and compliance automation platforms can help you prepare, but they can't examine your controls or issue the report.

### How long does the SOC 2 audit process take?

About 3–6 months from kickoff to a Type 1 report and about 6–12 months or more to a first Type 2, including readiness, remediation, the window, fieldwork and reporting.

### What is a bridge letter?

A letter from management covering the gap between the end of your last SOC 2 period and today, so customers have assurance until the next report is issued.

### Does the auditor need access to our systems?

Usually the auditor reviews exports, screenshots, tickets and walkthroughs rather than taking standing access. Some ask for read-only access or observe live during a call; agree the approach at the start.

Related: [how to choose a SOC 2 auditor](/blog/how-to-choose-a-soc-2-auditor/), [how long SOC 2 takes](/blog/how-long-does-soc-2-take/) and [what it costs](/blog/soc-2-cost-for-startups/). See our [SOC 2 compliance consultant and readiness services](/soc-2-compliance/) or [book a free scoping call](/contact/).
