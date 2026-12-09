---
title: SOC 2 Audit Checklist for AI Startups (2026)
description: A 2026 SOC 2 audit checklist for AI startups: scope LLM providers, carve-outs, prompt change control, training data, LLM pen testing and Type 1 to Type 2.
date: 2026-11-14
updated: 2026-12-09
tags: SOC 2, AI startups, checklist
keyword: soc 2 audit checklist
takeaways: An AI startup's SOC 2 is the standard Trust Services Criteria applied to every part of the product, including models, prompts, RAG data and LLM providers.|Put AI components in the system description and treat your LLM provider as a subservice organization, usually carved out, with its own SOC 2 report reviewed every year.|Treat prompts, model versions and retrieval settings like code: versioned, peer-reviewed and tested before release.|Include LLM features such as prompt injection in your penetration test, and keep controls running through the Type 2 window so renewal is routine.|With Secblox, a typical early-stage startup lands around $5,000 all-in for readiness, the CPA audit fee, a pen test and a cloud security assessment.
draft: false
---

**An AI startup's SOC 2 audit checklist is the normal SOC 2 checklist with the AI parts written into it: your models, prompts, RAG data and LLM providers sit inside the system boundary, your model provider is handled as a subservice organization (usually carved out), prompt and model changes go through change control, and your pen test covers the LLM features.** SOC 2 has no separate AI rulebook. The auditor applies the same Trust Services Criteria to every component that touches customer data, and for an AI product that includes the model layer.

This is the checklist we use with seed and Series A teams, grouped by area and in roughly the order the work happens.

## How do AI startups get SOC 2 and enterprise-ready?

Enterprise buyers ask three things of an AI vendor: is our data secure, where does it go when you call a model, and can you prove it? SOC 2 answers the first and third with an independent report. The second is answered by how well your system description and vendor management cover the AI layer.

The path looks the same for most startups:

![SOC 2 path for an AI startup in six steps: scope with AI in the boundary, readiness gaps, controls and evidence, Type 1, Type 2 observation window, then yearly renewal](/assets/blog/soc-2-checklist-for-ai-startups-path.webp){width=1200 height=900}

Security is always examined; Availability, Processing Integrity, Confidentiality and Privacy are additional categories you select from your commitments and customer requirements ([SOC 2 for AI companies, soc2auditors.org](https://soc2auditors.org/insights/soc-2-for-ai-companies/)). Add them only when customers actually ask. Some seed-stage teams take a Type 1 first to unblock early deals, then run the observation window for Type 2. See [SOC 2 Type 1 vs Type 2](/blog/soc-2-type-1-vs-type-2/) if you're deciding.

Governance matters as much as the report itself. Buyers will also ask for an AI acceptable use policy and a basic risk view of how you use models, so build those alongside SOC 2 rather than after it.

## What does the SOC 2 audit checklist look like for an AI startup?

Work through each group. Anything you can't tick is a gap to close before the audit window starts.

### Scope and system description (including AI components)

- [ ] Draw the system boundary: app, APIs, cloud accounts, data stores, vector databases and model endpoints
- [ ] List every AI component: hosted models, fine-tuned models, embeddings, RAG pipelines, agents and tools they can call
- [ ] Choose Trust Services Criteria: Security, plus only what customers require
- [ ] Draft the system description early; it takes longer than teams expect

### LLM and model provider vendor management (carve-outs)

- [ ] Inventory every model and AI API provider with a risk rating
- [ ] Decide carve-out vs inclusive treatment for each subservice organization (carve-out is the usual choice for LLM API providers)
- [ ] Obtain and review each provider's SOC 2 report: scope, period, exceptions and complementary user entity controls
- [ ] Record the provider's data retention, training-use terms and sub-processors

### Data handling and training data

- [ ] Classify customer data that reaches prompts, logs, embeddings or fine-tuning sets
- [ ] Confirm in writing whether providers train on your data, and set retention limits
- [ ] Isolate tenants in vector stores and retrieval, and test that one customer can't retrieve another's content
- [ ] Encrypt data at rest and in transit, including prompt and response logs

### Access control

- [ ] SSO and MFA everywhere, including model-provider consoles and API key management
- [ ] Least-privilege access to production, prompts, model configuration and training data
- [ ] Quarterly access reviews with evidence kept

### Change management for models and prompts

- [ ] Code, infrastructure, prompts and model versions in version control with peer review
- [ ] Evaluation tests run before a prompt or model change ships
- [ ] A rollback path for model and prompt releases

### Logging and monitoring

- [ ] Centralised logs for app, cloud and model API calls, with retention that fits your policy
- [ ] Alerts for unusual usage, failed auth and spikes in model calls or cost
- [ ] Redaction rules so logs don't become a new store of customer data

### Penetration testing (including LLM features)

- [ ] Annual pen test of web app, API and cloud
- [ ] LLM attack paths in scope: prompt injection, data leakage through retrieval, insecure tool use. See [prompt injection controls for SOC 2](/blog/prompt-injection-controls-soc-2/)
- [ ] Findings fixed, retested and mapped to evidence

### Incident response

- [ ] Runbook that covers AI incidents: harmful output, data leaking through a model, a compromised API key
- [ ] Contacts and escalation paths for each model provider
- [ ] A tabletop exercise with notes kept as evidence

### Business continuity and disaster recovery

- [ ] Backups of data stores and vector indexes, with restores tested
- [ ] A fallback plan if your primary model provider is down
- [ ] An annual BCP/DR test measured against your RTO and RPO

Want to score yourself first? Take the free [15-question SOC 2 readiness check](/soc-2-readiness-checklist/).

## How should you treat LLM providers in your SOC 2 scope?

Your model provider processes customer data on your behalf, so the auditor treats it as a subservice organization, handled with either the inclusive or the carve-out method. Most startups use carve-out: the provider's controls are excluded from your report, and you show that you monitor the provider, usually by reviewing its SOC 2 report each year and checking the complementary controls it expects you to run. Our guide on [whether SOC 2 covers AI and LLM vendors](/blog/does-soc-2-cover-ai-llm-vendors/) goes deeper.

The trap is assuming the provider's report covers the product you use. Check which services are in its scope before you rely on it.

## What does SOC 2 readiness look like for a seed-stage startup?

Seed teams don't need a large program. They need a tight scope, working basics and evidence that the controls ran. Gaps to look for first: missing policies, no access reviews, prompts edited straight in production and no record of vendor reviews.

| Area | Seed stage (first report) | Series A and beyond |
|---|---|---|
| Report type | Type 1 can unblock early deals | Type 2 covering an observation period |
| Criteria | Security only | Security plus what contracts demand |
| AI vendors | Inventory and annual report review | Formal risk ratings and contract terms |
| Pen test | App, API, cloud and LLM features | Same, plus retest after major releases |
| Tooling | Cloud-native services and a tracker | Add a platform only if it saves real time |

## How much does SOC 2 cost for an AI startup?

With Secblox, a typical early-stage startup comes to around $5,000 all-in: readiness from $2,500, the CPA audit fee (about $1,500 to $10,000 through the audit firms we work with, paid directly to the firm), a penetration test and a cloud security assessment. Pen testing is included in Secblox engagements; standalone tests start from $1,000. Secblox prepares you and coordinates with the audit firm, but only a licensed CPA firm performs the audit and issues the report. The full breakdown is in [SOC 2 cost for startups](/blog/soc-2-cost-for-startups/).

## In practice

Most of our SOC 2 work runs from readiness to report and then through year-over-year renewals, mostly for SaaS companies on AWS. When we review AI vendors for these teams, the gap we see most often is data retention: few teams have checked whether the provider trains on their data, who its sub-processors are, or what its SOC 2 actually covers. We've also seen an auditor name an AI provider explicitly as a carved-out subservice organization in the report, so the vendor review isn't a formality.

We run the pen tests ourselves, LLM features included, map findings to SOC 2 evidence and retest the fixes. The other thing teams underestimate is the system description and the evidence gaps that open up across the observation window. Continuous compliance is what makes the second year easy.

## FAQ

### What is the best SOC report for AI projects?

For an AI product sold to businesses, the usual answer is SOC 2, which covers security and, if you choose, availability, confidentiality, processing integrity and privacy; SOC 1 is for controls that affect customers' financial reporting. Many enterprise buyers ultimately expect a SOC 2 Type 2 report, and some AI companies add ISO 42001 later for AI-specific governance (see [SOC 2 Type 1 vs Type 2](/blog/soc-2-type-1-vs-type-2/)).

### Does SOC 2 have AI-specific requirements?

No. The Trust Services Criteria are technology-neutral, but they apply to every component that handles customer data, including LLM providers, vector stores and AI features.

### What is an AI software vendor SOC 2 bridge letter?

A bridge letter (also called a gap letter) is a letter from your management covering the time between the end of your last SOC 2 report period and a customer's year-end. It states the period your report covered and any material control changes since, and it doesn't replace the report. Your company signs it, not the auditor, and customers usually accept it only for a short gap until the next report is issued.

### What should a mid-market SaaS company shortlist to secure its AI features before a SOC 2 audit?

Shortlist by role, not brand: a readiness partner who can implement controls, a pen tester who covers LLM features such as prompt injection, and a licensed CPA firm for the audit. A compliance automation platform is optional; size it to your headcount.

### Do prompts need change management for SOC 2?

Yes, in practice. Treat production prompts and model configuration like code, with version control, peer review and testing before release, because a prompt change can alter system behaviour as much as a code change.

Related: [the SOC 2 audit process](/blog/soc-2-audit-process/), [how to choose a SOC 2 auditor](/blog/how-to-choose-a-soc-2-auditor/) and [SOC 2 readiness assessment](/blog/soc-2-readiness-assessment/). See our [SOC 2 for AI companies](/soc-2-for-ai-companies/) service or [book a free scoping call](/contact/).
