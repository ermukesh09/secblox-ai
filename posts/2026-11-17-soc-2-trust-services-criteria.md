---
title: SOC 2 Trust Services Criteria: Which Do You Need?
description: The five SOC 2 Trust Services Criteria explained: Security (the common criteria) is required, the other four are optional. Here's which a startup needs.
date: 2026-11-17
updated: 2026-12-09
tags: SOC 2, scoping
keyword: soc 2 trust services criteria
takeaways: Security, covered by the common criteria CC1 to CC9, is in every SOC 2 report; Availability, Processing Integrity, Confidentiality and Privacy are optional.|Most SaaS and AI startups should start with Security alone and add Availability or Confidentiality when customers or contracts ask for them.|Points of focus are guidance, not a checklist: the auditor tests whether your controls meet the criteria, not whether you ticked every point.|Adding criteria nobody asked for makes the audit bigger and costlier without helping sales.
draft: false
---

**The SOC 2 Trust Services Criteria are five categories set by the AICPA: Security, Availability, Processing Integrity, Confidentiality and Privacy. Security, covered by the "common criteria" CC1 to CC9, is included in every SOC 2 report; the other four are optional, and most startups should add them only when customers or contracts ask.** For a typical SaaS or AI startup, that means a first report on Security alone, or Security plus Availability and Confidentiality.

The criteria in use today are the AICPA's [2017 Trust Services Criteria with revised points of focus (2022)](https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022). The AICPA has also published exposure drafts of proposed revised criteria, so check with your audit firm which version your report will use.

## What are the five SOC 2 trust services criteria?

The AICPA defines each category by the objective it protects. In plain English:

| Criterion | What it covers | When a SaaS or AI startup should include it |
|---|---|---|
| **Security** (common criteria, CC1 to CC9) | Information and systems are protected against unauthorised access and disclosure | Always. It's in every SOC 2 report |
| **Availability** (A1) | Systems are available to operate and be used as committed: capacity, backups, recovery | You sell uptime SLAs, or customers run their business on your product |
| **Processing Integrity** (PI1) | Processing is complete, valid, accurate, timely and authorised | You calculate, transact or move money or data customers rely on (payments, payroll, billing, reporting) |
| **Confidentiality** (C1) | Information designated as confidential is protected and disposed of properly | You hold customer IP, contracts, source code, financial data or training data under NDA |
| **Privacy** (P1 to P8) | Personal information is collected, used, retained, disclosed and disposed of properly | Handling personal data is the core of your service and customers ask for Privacy by name |

Note the difference between the last two: Confidentiality is about business information a customer has marked confidential; Privacy is about personal information about individuals. Many B2B products need the first long before the second.

![Diagram of the SOC 2 Trust Services Criteria: Security as the required common criteria base, with Availability, Processing Integrity, Confidentiality and Privacy as optional categories on top](/assets/blog/soc-2-trust-services-criteria-layers.webp){width=1200 height=900}

## What are the common criteria for SOC 2?

The common criteria are the criteria shared by all five categories, and on their own they cover Security. That's why Security can't be left out: whichever optional category you add, the common criteria come with it. The [AICPA text](https://www.sec.gov/comments/s7-09-22/s70922-20128331-291060.pdf) groups them into nine series:

- **CC1** Control environment
- **CC2** Communication and information
- **CC3** Risk assessment
- **CC4** Monitoring of controls
- **CC5** Control activities
- **CC6** Logical and physical access controls
- **CC7** System operations
- **CC8** Change management
- **CC9** Risk mitigation

CC1 to CC5 are aligned to the 17 principles of the COSO 2013 Internal Control – Integrated Framework, which is why they read like general governance. CC6 to CC9 are the supplemental criteria that make SOC 2 about technology: access, operations, change and risk mitigation. In our experience this is where most of the implementation work sits, whatever else you add.

Each criterion comes with **points of focus**. These are guidance, not a checklist. The AICPA says using the criteria doesn't require assessing whether every point of focus is addressed, and some won't fit your company. The auditor tests whether your controls meet the criterion.

## Which of the five trust services criteria is required for every SOC 2?

Security. Every SOC 2 report includes the common criteria, and management chooses which of the other four categories to add. A "Security-only" SOC 2 is a complete, legitimate report, and it's what most enterprise questionnaires are looking for first.

## Which SOC 2 trust services criteria does a startup need?

Start with **Security**, then add a category only when you can point to a reason. Ask three questions:

1. **What have customers asked for?** Check security questionnaires, contract redlines and lost-deal notes. If a buyer names Availability or Confidentiality, add it.
2. **What have you promised?** An uptime SLA points to Availability. Confidentiality clauses or customer data under NDA point to Confidentiality.
3. **What does your product do?** If customers rely on your output being correct (financial calculations, payments, payroll), consider Processing Integrity.

If the answer to all three is "nothing specific", go with Security only. You can add categories in a later report. Scope also interacts with report type, so read [SOC 2 Type I vs Type II](/blog/soc-2-type-1-vs-type-2/) before you lock it in. A [SOC 2 readiness assessment](/blog/soc-2-readiness-assessment/) is the right place to settle scope, because the gap list changes with every category you add.

| Company type | Typical first scope |
|---|---|
| Early-stage B2B SaaS | Security |
| SaaS with uptime SLAs | Security + Availability |
| SaaS or AI product holding sensitive customer data | Security + Availability + Confidentiality |
| Fintech, payments, payroll | Add Processing Integrity |
| Consumer data is the product | Consider Privacy, if customers ask for it |

### What about AI startups?

The criteria don't change for AI, but the system boundary does. If your product sends customer data to an LLM API, that flow is in scope whichever categories you pick. Confidentiality is often the most relevant optional category for AI products, because customers want to know their prompts, files and training data stay protected. Third-party model providers are usually treated as subservice organisations; see [does SOC 2 cover AI vendors?](/blog/does-soc-2-cover-ai-llm-vendors/)

## What do the availability, confidentiality and privacy criteria add?

**Availability (A1)** asks you to manage processing capacity, maintain environmental protections, data backups and recovery infrastructure, and test your recovery plan. In practice auditors want to see a backup and recovery plan that's actually been tested, not just written.

**Confidentiality (C1)** asks you to identify confidential information, protect it, and dispose of it when it's no longer needed. Data retention and deletion are where teams usually have gaps.

**Privacy (P1 to P8)** runs from notice and communication of objectives (P1) through to monitoring and enforcement (P8), covering consent, collection, use, retention, disclosure, access and quality in between. It's the largest optional category, so add it only when there's a clear customer need. It overlaps with GDPR but doesn't replace it.

**Processing Integrity (PI1)** asks you to show that inputs, processing and outputs are complete, accurate and timely. It fits products whose output customers act on directly.

## In practice

I've taken SaaS companies, mostly on AWS, from readiness through to the report and on to year-over-year renewals, and scope is one of the first calls we make. When a client includes Availability, we run an annual disaster recovery test: backups copied to another AWS region, restored there, and measured against the agreed RTO and RPO, with the evidence written up for the auditor. That's the kind of proof A1 needs, and it's real work, which is why we don't add Availability unless a customer or SLA calls for it.

On AI products, I've seen an auditor name an AI provider as carved out in the SOC 2 report itself, so be clear about what sits inside your boundary before you pick criteria. And the scoping mistakes that cost the most aren't usually the categories: teams underestimate the system description and the evidence gaps that open up across the observation window. The cheapest audit quote isn't the cheapest audit if the scope is wrong.

## How do SOC 2 criteria compare to ISAE 3402?

ISAE 3402 is an international assurance standard issued by the IAASB for [controls at a service organisation that are relevant to customers' internal control over financial reporting](https://www.iaasb.org/publications/staff-overview-international-standard-assurance-engagements-isae-3402-assurance-reports-controls). That makes it closer to SOC 1 than to SOC 2. It doesn't use the Trust Services Criteria. If a customer asks for SOC 2 against the trust services criteria, an ISAE 3402 report won't answer the question, and vice versa.

## Common scoping mistakes

- **Adding Privacy by default.** It's the most demanding optional category.
- **Skipping Availability when you sell SLAs.** Buyers notice the gap.
- **Scoping every product.** Scope the product customers are buying; add others later.
- **Treating points of focus as a checklist.** Design controls that fit your company and meet the criterion.
- **Buying scope you can't operate.** A compliance platform can map controls to every category, but someone still has to implement them. See [SOC 2 consultant vs compliance platform](/blog/soc-2-consultant-vs-compliance-platform/).

## FAQ

### Are the trust services criteria the same as the "5 trust principles"?

Yes. Older material called them the Trust Services Principles; the AICPA now uses Trust Services Criteria (TSC). The five categories are the same.

### Can we add criteria later?

Yes. Many companies start with Security and add Availability or Confidentiality in their second or third report as customer demand grows.

### Does adding criteria change the timeline?

It adds controls to implement and evidence to collect, so expect more preparation and a larger audit. It doesn't change the length of a Type II observation window. See [how long SOC 2 takes](/blog/how-long-does-soc-2-take/).

### Where do I find the official AICPA SOC 2 trust services criteria?

On aicpa-cima.com: the 2017 Trust Services Criteria (with revised points of focus, 2022) is a free download after you create an account.

### Who decides which criteria are in our report?

Your management does, agreed with the CPA firm performing the audit. Secblox helps you prepare and scope; only a licensed CPA firm performs the examination and issues the report.

Related: every extra criterion adds audit work, see [SOC 2 cost for startups](/blog/soc-2-cost-for-startups/). See our [SOC 2 compliance service](/soc-2-compliance/) or [book a free scoping call](/contact/).
