---
title: SOC 2 Readiness Assessment: What It Covers
description: What a SOC 2 readiness assessment covers, how it works and what you get: scope, gap list, risk-ranked roadmap and evidence plan before the audit.
date: 2026-11-19
updated: 2026-12-09
tags: SOC 2, startups, readiness
keyword: soc 2 readiness assessment
takeaways: A SOC 2 readiness assessment compares your current controls against the Trust Services Criteria before a CPA firm does.|It should produce four things: a scope decision, a gap list, a risk-ranked remediation roadmap with owners and an evidence plan.|A readiness assessment typically takes 1–2 months and remediation 1–6 months, depending on how much security you already run.|It is optional and isn't a pass/fail verdict, but it is how you avoid paying for an audit you aren't ready for.|A free self-check is a useful first read; a full assessment adds scoping, evidence review and a plan someone owns.
draft: false
---

**A SOC 2 readiness assessment is a pre-audit review that compares your current security controls against the SOC 2 Trust Services Criteria and tells you exactly what to fix, in what order, before a CPA firm examines you.** It isn't a pass/fail verdict ([SOC 2 readiness assessment guide](https://soc2auditors.org/insights/soc-2-readiness-assessment/)). Done well, it turns "we need SOC 2" into a scoped, risk-ranked plan with a realistic audit date.

This guide covers what an assessment reviews, how it runs, what you should get at the end and how to tell when you're audit-ready. If you want a quick first read before any of that, take the free [SOC 2 readiness checklist](/soc-2-readiness-checklist/) as a self-check.

## Why do a SOC 2 readiness assessment before the audit?

A licensed CPA firm performs the SOC 2 examination and reports what it finds. It won't build your controls for you, and a CPA firm can't help you build controls and then attest to those same controls ([SOC 2 readiness assessment guide](https://soc2auditors.org/insights/soc-2-readiness-assessment/)). Gaps found during fieldwork end up as exceptions in the report your customers read. The Cloud Security Alliance recommends a readiness assessment for a first audit so control gaps are found and fixed before the audit begins ([CSA](https://cloudsecurityalliance.org/articles/what-is-soc-2-complete-guide-to-soc-2-reports-and-compliance)).

It also answers the questions founders actually ask:

- Which Trust Services Criteria do we need? Most startups start with **Security** only.
- Type 1 or Type 2 first? See [SOC 2 Type 1 vs Type 2](/blog/soc-2-type-1-vs-type-2/).
- What's in scope: which product, which cloud accounts, which people and vendors?
- How much work is left, and when can the audit realistically start?

## What does a SOC 2 readiness assessment cover?

| Area | What gets reviewed |
|---|---|
| Scope and system boundaries | Product, infrastructure, data flows, subservice organizations |
| Governance | Security policies, roles, risk assessment, management oversight |
| Access control | SSO and MFA, joiner-mover-leaver, privileged access, access reviews |
| Change management | Code review, CI/CD controls, separation of duties, deployment approvals |
| Infrastructure security | Cloud configuration, logging and monitoring, encryption, vulnerability management |
| Operations | Incident response, backups and restore testing, business continuity |
| People | Background checks, security training, onboarding and offboarding |
| Vendors | Vendor inventory, risk reviews, contracts with security terms |
| AI systems (if you build with AI) | LLM and model providers, data sent in prompts, AI-specific risks and controls |

On AWS, much of the infrastructure review overlaps with an [AWS security assessment](/blog/aws-security-assessment/). For AI products, see our [SOC 2 checklist for AI startups](/blog/soc-2-checklist-for-ai-startups/).

## How does a SOC 2 readiness assessment work?

In a Secblox engagement it runs in four steps:

1. **Scoping.** Agree the system boundary, criteria and report type, and list in-scope systems, people and vendors.
2. **Interviews and walkthroughs.** Short working sessions with engineering and leadership on how access, changes, incidents and vendors are actually handled.
3. **Evidence and configuration review.** Look at what an auditor would look at: cloud configuration, identity provider settings, tickets, logs and policies. A useful way to grade each control is documented with evidence, performed informally without evidence, or missing ([SOC 2 readiness assessment guide](https://soc2auditors.org/insights/soc-2-readiness-assessment/)); the auditor tests what it can see, not what you describe.
4. **Readout.** Walk through the gaps, agree priorities and owners, and set a target audit date.

## What should you get at the end of a readiness assessment?

![What a SOC 2 readiness assessment produces: a scope decision, a gap list mapped to the Trust Services Criteria, a risk-ranked remediation roadmap with owners, and an evidence plan, leading to a realistic audit date](/assets/blog/soc-2-readiness-assessment-outputs.webp){width=1200 height=900}

An assessment is only useful if it produces something you can act on. Expect four deliverables:

1. **A scope decision:** criteria, systems, subservice organizations, and Type 1 or Type 2
2. **A gap list:** every control mapped to the criteria and marked in place, partial or missing
3. **A risk-ranked remediation roadmap:** blockers first, then cleanup, each with an owner
4. **An evidence plan:** what the auditor will ask for, where it comes from and how it's collected continuously through the window

Together these give you a target audit date based on the real remaining work. If you only get a spreadsheet of findings with no plan or owners, you've paid for half the job.

## How long does a SOC 2 readiness assessment take?

A readiness assessment with a third party typically takes 1–2 months, and remediation afterwards 1–6 months depending on how mature your security already is ([SOC 2 timeline guide](https://soc2auditors.org/insights/soc-2-timeline/)). End to end, plan about 3–6 months from kickoff to a Type 1 report and 6–12 months or more to a first Type 2. See [how long SOC 2 takes](/blog/how-long-does-soc-2-take/) for the phase-by-phase calendar and the [SOC 2 audit process](/blog/soc-2-audit-process/) for what follows.

## How do you know you're ready for the SOC 2 audit?

Use this as an audit-readiness check after remediation:

- [ ] Scope, criteria and report type are written down and agreed with the audit firm
- [ ] Policies are approved and staff have acknowledged them
- [ ] SSO and MFA cover production and key SaaS tools
- [ ] Access reviews, vulnerability scans and backup restore tests run on a schedule, with evidence
- [ ] A risk assessment and vendor reviews from the last 12 months exist
- [ ] Incident response is written down and has been tested
- [ ] A draft system description matches the real system
- [ ] Evidence is collected continuously, not gathered the week before fieldwork

If several are missing, you aren't behind. That's what readiness is for.

## Is a SOC 2 readiness platform the same as a readiness assessment?

No. Compliance automation platforms help track controls and collect evidence, and many include a self-assessment. They don't decide your scope, write policies that match how you really work, or fix your cloud configuration. The assessment is the judgement and implementation work that makes a platform worth paying for, and a hands-on consultant can help you choose tooling that fits your budget. See [SOC 2 consultant vs compliance platform](/blog/soc-2-consultant-vs-compliance-platform/).

## In practice

I've taken SaaS companies, mostly on AWS, from readiness to their first report and through year-over-year renewals, so the assessment is written with the audit in mind, not as a document exercise. Two gaps teams underestimate are a system description that matches the real system and the evidence that has to exist across the whole observation window, so both go into the evidence plan from day one. For AI products, the vendor review is where gaps show up: the most common one is data retention, and companies rarely check whether the provider trains on their data, who the sub-processors are or what the provider's SOC 2 actually covers. I also work across AWS, Azure and Google Cloud, so the configuration review is hands-on rather than a questionnaire.

## FAQ

### Is a SOC 2 readiness assessment required?

No. It's optional, but it is how you find gaps while fixing them is cheap and nothing is on the record.

### Can the same firm do the readiness assessment and the audit?

A CPA firm can't help you build controls and then attest to them. Use a consultant for readiness and an independent CPA firm for the audit; see [how to choose a SOC 2 auditor](/blog/how-to-choose-a-soc-2-auditor/).

### How much does a SOC 2 readiness assessment cost?

One published guide estimates a formal readiness engagement at a few thousand dollars into the low five figures, depending on scope ([SOC 2 readiness assessment guide](https://soc2auditors.org/insights/soc-2-readiness-assessment/)). Secblox SOC 2 readiness starts from $2,500; the CPA audit fee is separate and paid directly to the audit firm. See [SOC 2 cost for startups](/blog/soc-2-cost-for-startups/).

### What are SOC 2 Type 2 assessment services?

Usually readiness and implementation support aimed at a Type 2: scoping, remediation and setting up evidence collection so controls run through the observation window. The Type 2 examination itself is performed by a licensed CPA firm.

### Do AI startups need anything extra for SOC 2 readiness?

SOC 2 has no AI-specific criteria, but auditors and customers ask about LLM providers, customer data in prompts and model changes. Cover them in your risk assessment, vendor reviews and system description; see [does SOC 2 cover AI vendors?](/blog/does-soc-2-cover-ai-llm-vendors/).

Related: [how long SOC 2 takes](/blog/how-long-does-soc-2-take/) and the free [SOC 2 readiness checklist](/soc-2-readiness-checklist/). See our [SOC 2 readiness consulting](/soc-2-compliance/), or [book a free scoping call](/contact/).
