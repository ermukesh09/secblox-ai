---
title: AI Risk Assessment Template (2026) + Checklist
description: Free 2026 AI risk assessment template: a copy-ready register, a worked LLM example, a 1-5 scoring guide and checklist, aligned to NIST AI RMF and ISO 42001.
date: 2026-11-17
updated: 2026-12-09
tags: AI governance, NIST AI RMF, risk assessment
keyword: ai risk assessment template
takeaways: An AI risk assessment template is a risk register for AI systems: one row per risk, with the system, owner, data, likelihood, impact, controls, residual risk and a review date.|Score likelihood and impact from 1 to 5 and multiply them; base the scores on evidence such as test results, incidents and vendor terms rather than gut feel.|Tag each risk to a NIST AI RMF function and an ISO/IEC 42001 clause so the same register serves SOC 2, ISO 42001 and customer questionnaires.|Start with an AI inventory, because you cannot assess systems you have not listed, and include shadow AI tools staff use without approval.|Review each assessment at least yearly and whenever the model, provider, data or use changes.
draft: false
---

**An AI risk assessment template is a risk register for your AI systems: one row per risk, recording the AI system, its owner and purpose, the data it touches, what could go wrong, a likelihood and impact score, the controls you apply, the residual risk and the next review date.** Below is a copy-ready version aligned to the NIST AI Risk Management Framework and ISO/IEC 42001, with a fully worked example for a typical SaaS LLM feature, a scoring guide and a short checklist.

It is built for SaaS teams that need one register they can reuse for SOC 2, ISO 42001 and enterprise AI questionnaires, not a separate document for each.

## What is an AI risk assessment template?

It is the working document behind AI risk management. The NIST AI RMF, released on 26 January 2023 and intended for voluntary use, organises AI risk work into four functions: Govern, Map, Measure and Manage ([NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)). A template turns those functions into fields you actually fill in: Map tells you what the system is and what could go wrong, Measure gives you the score, and Manage records what you do about it. Govern sits around all of it as the owners, policy and risk tolerance. For the full framework, see [NIST AI RMF explained](/blog/nist-ai-rmf-explained/).

ISO/IEC 42001, the certifiable AI management system standard, asks for the same work in its own words: AI risk assessment (clause 6.1.2), AI risk treatment (6.1.3) and an AI system impact assessment (6.1.4), then doing them in operation (clauses 8.2 to 8.4). NIST's own crosswalk maps these clauses to AI RMF subcategories, so one register can serve both ([NIST AI RMF to ISO/IEC 42001 crosswalk](https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf)).

## What should an AI risk assessment template include?

These are the columns a usable AI risk register needs. Copy them into a spreadsheet or your existing risk register; one row per risk, so a single AI system usually has several rows.

| Column | What to record | Worked example (illustrative) |
|---|---|---|
| AI system | Name and short description | Support reply assistant: drafts replies to customer tickets using an LLM API and retrieval over the help centre and past tickets |
| Owner | One accountable person | Head of Support (business), with a named engineering lead |
| Use / purpose | The decision or task it supports, and its autonomy | Drafts replies; a support agent reviews and sends. It cannot send on its own |
| Data involved | Inputs, retrieved data, outputs, retention | Ticket text that may contain customer personal data; retrieval index of tickets from all customers; provider retention per contract |
| Risk description | Cause, event and consequence in one sentence | Retrieval returns another customer's ticket, and the draft exposes that customer's data to the wrong person |
| NIST AI RMF / ISO 42001 | Function, plus the ISO clause it evidences | Map (context), Measure (testing); ISO/IEC 42001 6.1.2 AI risk assessment |
| Likelihood (1-5) | From evidence: tests, incidents, monitoring | 3: no tenant filter in retrieval yet, and cross-tenant tests have not been run |
| Impact (1-5) | Worst realistic effect on customers, people and the business | 5: personal data disclosure to another customer, contractual and privacy breach |
| Rating | Likelihood x impact | 15, High |
| Controls | What you will do, who and by when | Tenant-filtered retrieval enforced in code before the prompt is built; cross-tenant tests in CI; human review stays mandatory; provider terms checked for retention. Owner: engineering lead, due before the next release |
| Residual risk | Re-score after controls | Likelihood 1, impact 5, rating 5, Low. Accepted by the Head of Support |
| Review date | Next scheduled review, plus triggers | In 12 months, or sooner on a model, provider, data or feature change |

If you prefer the register layout, the same row looks like this:

| AI system | Owner | Use / purpose | Data involved | Risk | NIST / ISO link | L | I | Rating | Controls | Residual | Review |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Support reply assistant | Head of Support | Drafts replies, human sends | Customer tickets, personal data | Cross-tenant data in drafts | Map, Measure / 6.1.2 | 3 | 5 | 15 High | Tenant-filtered retrieval, CI tests, human review | 5 Low | Dec 2027 or on change |

This row is an illustrative example of a common SaaS feature, not a client system. The same assistant would usually have further rows: prompt injection through ticket text, inaccurate answers reaching customers, and the LLM provider retaining or training on ticket data.

## How do you score AI risks?

Use a 1 to 5 scale for likelihood and impact and multiply them, which is the same approach the UK government's AI risk management toolkit uses, with likelihood bands expressed as probabilities ([GOV.UK AI risk management toolkit](https://www.gov.uk/government/publications/ai-risk-management-toolkit/ai-risk-management-toolkit-guidance)).

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Rare (under 5%) | Negligible: internal inconvenience, no customer effect |
| 2 | Unlikely (5-20%) | Minor: a small number of users affected, quickly corrected |
| 3 | Possible (20-50%) | Moderate: visible to customers, contained, no sensitive data |
| 4 | Likely (50-80%) | Major: sensitive data exposed or a wrong decision about a person |
| 5 | Almost certain (over 80%) | Severe: cross-customer data breach, regulatory or contractual breach |

| Rating (L x I) | Level | What to do |
|---|---|---|
| 15-25 | High | Treat before launch or immediately; leadership signs off any acceptance |
| 8-14 | Medium | Treatment plan with an owner and a due date |
| 1-7 | Low | Accept and monitor; recheck at the next review |

Score from evidence where you can: penetration test and red-team findings, eval results, incident and complaint history, and your provider's contract terms. A risk scored without evidence should say so in the row.

## Which AI risk assessment framework should you use?

For most SaaS companies the answer is the NIST AI RMF for structure, plus the Generative AI Profile (NIST AI 600-1, released 26 July 2024) if you build on LLMs, mapped to ISO/IEC 42001 if customers or your roadmap point to certification. The NIST framework is free and has no certification; ISO/IEC 42001 certificates are issued by accredited certification bodies. SOC 2 has no AI-specific criteria, but its risk assessment is where AI risks belong if SOC 2 is your main audit. See [ISO 42001 vs NIST AI RMF](/blog/iso-42001-vs-nist-ai-rmf/) for the comparison.

The template above already carries both: the NIST function tells you which part of the framework a risk belongs to, and the ISO clause tells a certification auditor where the evidence sits.

## How do you run an AI risk assessment step by step?

![AI risk assessment workflow in five steps: inventory, identify risks, score, treat and monitor, looping back when systems change](/assets/blog/ai-risk-assessment-template-workflow.webp){width=1200 height=900}

1. **Inventory.** List every AI system: features you build, AI inside tools you buy, and tools staff use without approval. Shadow AI is where many risks hide; see [shadow AI governance](/blog/shadow-ai-governance/).
2. **Identify risks.** Walk each system through security (prompt injection, data leakage, over-privileged agents), privacy, accuracy, fairness, transparency, third-party and legal risks.
3. **Score.** Likelihood and impact from evidence, using the guide above.
4. **Treat.** Pick controls, name an owner and a date, and re-score the residual risk. Record whether you mitigate, transfer, avoid or accept, and who accepted.
5. **Monitor.** Set metrics and review triggers, then loop back when the model, provider, data or use changes.

For the third-party rows, use our [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/) so the vendor scores rest on answers, not assumptions.

## What goes on an AI risk assessment checklist?

- [ ] Every AI system is in the inventory, with an owner and purpose
- [ ] Data inputs, retrieved data and outputs are recorded, with sensitivity
- [ ] Autonomy is clear: suggests only, acts with approval, or acts alone
- [ ] Security risks covered: prompt injection, data leakage, tool permissions
- [ ] Provider terms checked: retention, training on your data, sub-processors, SOC 2 scope
- [ ] Each risk has a likelihood and impact score with the evidence noted
- [ ] High and medium risks have controls, an owner and a due date
- [ ] Residual risk is re-scored and any acceptance is signed by a named person
- [ ] Each row is tagged to a NIST AI RMF function and, if relevant, an ISO 42001 clause
- [ ] A review date and change triggers are set

## In practice

I have spent more than 15 years in security, mostly hands-on, and I'm studying AI risk, governance and compliance in depth, including the NIST AI RMF, MITRE ATLAS and the EU AI Act. When we fill in registers like this with clients, two rows are usually missing. The first is the AI vendor: teams rarely check whether the provider trains on their data, how long it keeps it, who its sub-processors are, or what its SOC 2 actually covers, and data retention is the most common gap. The second is shadow AI: on one engagement, CASB discovery showed staff putting company data into personal AI accounts. We fixed it with a company-accounts-only rule enforced in the CASB, while approved AI tools stayed available. For the likelihood column we prefer real evidence, so we pen test LLM features in-house, map the findings to SOC 2 evidence and retest the fixes.

## FAQ

### Is there an AI risk assessment generator or tool?

Some GRC and privacy tools include AI assessment modules, but a spreadsheet with the columns above does the same job for a small team. The value is in the evidence behind each score, not the tool.

### How often should an AI risk assessment be updated?

At least once a year, and whenever the model, provider, data, users or autonomy of the system change, or after an incident.

### Who should complete the AI risk assessment?

The system owner, with engineering and security. Bring in legal or HR when the system makes or supports decisions about people.

### Does SOC 2 require an AI risk assessment?

SOC 2 has no AI-specific criteria, but it does require a risk assessment, and auditors and buyers increasingly expect AI features and LLM providers to appear in it. Adding these rows to your existing register is usually enough.

Related: [NIST AI RMF explained](/blog/nist-ai-rmf-explained/), [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/) and [shadow AI governance](/blog/shadow-ai-governance/). See our [AI governance service](/ai-governance/) and [ISO 42001 readiness](/iso-42001/), or [book a free scoping call](/contact/).
