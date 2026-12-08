---
title: AI Acceptable Use Policy: What to Include (2026)
description: What to include in an AI acceptable use policy: approved tools, data rules, prohibited uses, human review, disclosure, incidents, training and enforcement.
date: 2026-11-17
updated: 2026-12-09
tags: AI governance, AI policy, SOC 2
keyword: ai acceptable use policy
takeaways: An AI acceptable use policy tells staff which AI tools they may use, with which accounts, what data may go in, what is prohibited and what needs human review before use.|The eight sections that do the work are approved tools, data rules, prohibited uses, human review, disclosure, incidents, training and enforcement, plus scope and ownership.|Require company accounts for AI tools and tie data rules to your data classification; personal accounts are where company data leaks.|Keep the policy to a few pages and put the approved-tools list in an appendix you can update without re-approving the whole policy.|SOC 2 has no AI-specific criteria, but an AI acceptable use policy plugs into its policy, training and vendor controls and gives auditors clear evidence.
draft: false
---

**An AI acceptable use policy tells your team which AI tools they may use and with which accounts, what data they may put into them, which uses are prohibited, and what a human must review before AI output is used.** A practical one has eight working sections: approved tools, data rules, prohibited uses, human review, disclosure, incidents, training and enforcement. Keep it to a few pages, make the rules specific enough to enforce, and fit it into your existing SOC 2 policy set.

Below is a section-by-section template you can adapt, with example wording and a checklist.

## What is an AI acceptable use policy?

It is the rulebook for how **people in your company use AI**: chat assistants, coding assistants, AI features inside SaaS apps, browser extensions, meeting recorders and AI agents. It is different from an AI development policy, which covers how your company **builds and runs** AI features. Most companies need both, but the acceptable use policy usually comes first, because staff are already using AI tools, approved or not.

It is also part of a wider program. In the NIST AI RMF it sits under Govern; in ISO/IEC 42001 it supports the AI policy (clause 5.2) and awareness (7.3). See [AI governance for SaaS startups](/blog/ai-governance-for-saas-startups/) for how it fits with the inventory, risk assessment and vendor reviews.

## Why do you need an AI acceptable use policy now?

- **Data leakage.** Staff paste customer data, source code or contracts into AI tools, sometimes on personal accounts. Sensitive information disclosure is LLM02 in the [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/).
- **Shadow AI.** Extensions, meeting bots and AI features inside existing SaaS apps appear without review. See [shadow AI governance](/blog/shadow-ai-governance/).
- **Customer questionnaires.** Buyers ask whether you have an AI usage policy and how you enforce it.
- **Regulation.** If you are in scope of the EU AI Act, providers and deployers must take measures to support their staff's AI literacy, and the Commission's FAQ says this covers employees using a general-purpose chatbot for tasks like copywriting or translation ([AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers)).

## What should be in an AI acceptable use policy?

![AI acceptable use policy structure: purpose and scope, then eight sections covering approved tools, data rules, prohibited uses, human review, disclosure, incidents, training and enforcement](/assets/blog/ai-acceptable-use-policy-structure.webp){width=1200 height=900}

Start with **purpose and scope**: who the policy applies to (employees, contractors, anyone using company data) and what counts as AI, including agents and AI features inside other tools. Then the eight working sections.

### 1. Approved tools and accounts

List the approved AI tools and require **company accounts** with business data terms, never personal accounts, for company work. New tools go through a short request and review covering security, privacy and the vendor's data terms. Example wording: *"Use only AI tools on the approved list, signed in with your company account. Request new tools through the IT ticket queue."*

For the vendor side of that review, use our [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/).

### 2. Data rules

The heart of the policy. Tie it to your data classification:

| Data class | Approved company AI tools | Personal or unapproved AI tools |
|---|---|---|
| Public | Allowed | Allowed |
| Internal | Allowed | Not allowed |
| Confidential (customer data, contracts, financials, source code) | Only tools approved for that data | Never |
| Restricted (credentials, keys, regulated personal data) | Never, unless explicitly approved for that use | Never |

Say it plainly: *"Never paste passwords, API keys, secrets or customer personal data into an AI tool unless it is approved for that data."*

### 3. Prohibited uses

Specific beats general. Typical examples:

- Automated decisions about people (hiring, performance, access) without human review
- Impersonating real people or creating misleading content
- Using AI to bypass security controls or monitoring
- Uploading data you have no right to share, or processing customer data in ways customers haven't agreed to
- Giving AI agents broad access to systems without approval

### 4. Human review

AI output must be reviewed by a competent person before it is sent to a customer, merged into production code, used in a decision about a person or published. The person who uses the output owns it. For AI agents that can act (send email, change systems, run code), require least-privilege access, approval for high-impact actions, logging and a named owner per agent; excessive agency is LLM03 in the same OWASP list.

### 5. Disclosure

Tell people when they are dealing with AI on your behalf, for example a support chatbot or AI-drafted replies. For companies in scope of the EU AI Act, Article 50 has required this kind of disclosure since 2 August 2026; see our [EU AI Act Article 50 guide](/blog/eu-ai-act-article-50-transparency/).

### 6. Incidents

Make reporting easy and blame-free: *"If you paste sensitive data into the wrong tool, or AI output causes a problem, report it to security right away."* Route these into your normal incident response process.

### 7. Training

Cover AI in onboarding and in annual security awareness training: approved tools, data rules, hallucination and checking output, and how to report a mistake. Short real examples work better than long rules.

### 8. Enforcement and ownership

State that AI tool use may be monitored, how violations are handled, who owns the policy and how often it is reviewed (at least yearly, and when you adopt significant new AI tools). Keep the approved-tools list in an appendix so it can change without re-approving the policy.

## What does an AI acceptable use policy checklist look like?

Use this to check your draft:

- [ ] Scope covers employees, contractors, AI agents and AI features inside SaaS tools
- [ ] Approved-tools list exists, with company accounts required
- [ ] A request-and-review path for new AI tools
- [ ] Data rules mapped to your data classification, with secrets and customer personal data called out
- [ ] Specific prohibited uses, including decisions about people without review
- [ ] Human review required before output reaches customers, code or decisions
- [ ] Rules for AI agents: least privilege, approvals, logging, an owner
- [ ] Disclosure rule for customer-facing AI
- [ ] A blame-free way to report AI incidents
- [ ] AI covered in onboarding and annual training
- [ ] Monitoring, consequences, a named owner and a review date

## How do you enforce an AI acceptable use policy?

A policy without enforcement is a suggestion. Practical enforcement uses controls you probably already have: single sign-on for approved AI tools so company accounts are the default, a CASB or secure web gateway to see and restrict AI use, data loss prevention rules for secrets and customer data, and access reviews that include AI tools. Pair each block with an approved alternative; blocking without one drives people to personal accounts.

## Does SOC 2 require an AI acceptable use policy?

Not by name: SOC 2 has no AI-specific criteria. But an AI acceptable use policy plugs straight into controls auditors already test: acceptable use and data classification policies, security awareness training, vendor management for approved tools, and monitoring. Auditors and buyers increasingly ask how AI use is governed, and this policy gives you a clear, dated answer. It is also a building block for [ISO 42001](/iso-42001/) and the [NIST AI RMF](/blog/nist-ai-rmf-explained/).

## In practice

The section we put first is approved tools and accounts, because of a specific finding. On one engagement, CASB discovery showed staff putting company data into personal AI accounts. We fixed it with a company-accounts-only rule enforced in the CASB, while the approved AI tools stayed available. That is the pattern this template follows: a clear rule in the policy, backed by a technical control, with an approved alternative so nobody has to work around it. When we review the AI vendors on an approved list, the most common gap is data retention: companies rarely check whether the provider trains on their data, who its sub-processors are, or what its SOC 2 report actually covers.

## Common mistakes

- **Banning AI outright.** Staff use it anyway, unmanaged.
- **No data rules.** "Use AI responsibly" can't be enforced; data-class rules can.
- **No tool list.** People can't comply with a policy that doesn't say what's approved.
- **Set and forget.** AI tools change constantly; review the approved list regularly.

## FAQ

### How long should an AI acceptable use policy be?

A few pages is enough for most companies. Put the approved-tools list in an appendix that can be updated without re-approving the policy.

### Should we block public AI tools?

Restrict them for confidential data and provide an approved alternative on company accounts. Blocking without an alternative drives shadow AI.

### Is an AI acceptable use policy the same as an AI governance policy?

No. Acceptable use covers how staff use AI. A broader AI governance or AI development policy covers how your company builds and runs AI systems. Most companies need both.

### Who should own the AI acceptable use policy?

Usually the head of security or IT, with input from legal and engineering. One named owner reviews it at least yearly.

Related: [shadow AI governance](/blog/shadow-ai-governance/), [AI governance for SaaS startups](/blog/ai-governance-for-saas-startups/) and [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/). See our [AI governance service](/ai-governance/) for a ready-to-adopt AI policy set, or [book a free scoping call](/contact/).
