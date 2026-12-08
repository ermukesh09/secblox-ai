---
title: NIST AI RMF Explained: Functions and GenAI Profile
description: NIST AI RMF explained in plain English: Govern, Map, Measure and Manage, the Generative AI Profile (AI 600-1) and how a SaaS team implements it.
date: 2026-11-12
updated: 2026-12-09
tags: NIST AI RMF, AI governance, AI risk
keyword: nist ai rmf
takeaways: NIST AI RMF 1.0, released in January 2023, is a free, voluntary US framework for managing AI risk. There is no certification.|Its core has four functions: Govern (cross-cutting policies and accountability), Map (context), Measure (testing and monitoring) and Manage (acting on risks), with 19 categories and 72 subcategories.|The Generative AI Profile, NIST AI 600-1 (July 2024), names 12 generative AI risks and maps suggested actions to the same four functions, including human oversight and monitoring.|For a SaaS company, start with an AI inventory and owners, assess each system against the four functions, then map the resulting controls into SOC 2 or ISO 42001.
draft: false
---

**The NIST AI Risk Management Framework (AI RMF 1.0) is a free, voluntary framework from the US National Institute of Standards and Technology for managing risk across the AI lifecycle, organised into four functions: Govern, Map, Measure and Manage.** NIST released it on 26 January 2023 and added a Generative AI Profile (NIST AI 600-1) on 26 July 2024. There is no NIST AI RMF certification: you use it to build, run and evidence an AI risk practice that customers can inspect.

## What is the NIST AI RMF?

The AI RMF is guidance, not a regulation. NIST developed it with the private and public sectors, as directed by the National Artificial Intelligence Initiative Act of 2020, and describes it as voluntary, rights-preserving, non-sector-specific and use-case agnostic ([NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)). It is written for organisations of all sizes, which is why it works for a ten-person SaaS company as well as a bank.

The framework aims for AI that is trustworthy, and it defines seven characteristics of trustworthy AI: valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; and fair, with harmful bias managed ([NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)). The four functions are how you get there.

NIST also publishes companion resources: the AI RMF Playbook, a Roadmap and a Crosswalk. NIST's own page notes that AI RMF 1.0 is being revised as part of the White House AI Action Plan, so expect an update; the four-function structure is what to build on today.

## What are the four functions: Govern, Map, Measure and Manage?

The official AI RMF Core has four functions, broken into 19 categories and 72 subcategories ([AI RMF Core, NIST AI Resource Center](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)). Govern is cross-cutting: NIST describes it as "infused throughout" AI risk management. After Govern, most teams start with Map and then move to Measure and Manage, but NIST is explicit that the Core is not a checklist or a fixed sequence. You iterate.

| Function | What NIST says it covers | Categories / subcategories | What it means for a SaaS startup |
|---|---|---|---|
| **Govern** | Culture, policies, processes and accountability for AI risk; third-party AI risk | 6 / 19 | An AI policy, a named owner for each AI feature, risk tolerance agreed by leadership, an approved-tools list and AI vendor reviews |
| **Map** | Context: purpose, users, data, capabilities, benefits versus costs, impacts on people | 5 / 18 | An AI inventory: every model, API and AI feature, the data it touches and who could be harmed if it fails |
| **Measure** | Quantitative, qualitative or mixed methods to analyse, test and monitor AI risk | 4 / 22 | Evals before release, red teaming and penetration testing of LLM features, metrics you watch in production |
| **Manage** | Allocating resources to mapped and measured risks; response, recovery and communication | 4 / 13 | A prioritised risk register, decisions to treat, accept or avoid each risk, and an incident process that covers AI failures |

![NIST AI RMF cycle: Govern runs across everything, while Map, Measure and Manage repeat for each AI system as it changes](/assets/blog/nist-ai-rmf-explained-cycle.webp){width=1200 height=900}

For a small team, the practical reading is: Govern is a handful of documents and decisions you make once and review yearly; Map, Measure and Manage are a loop you run for each AI feature, and again whenever the model, data or use changes.

## What is the NIST AI RMF Generative AI Profile?

The Generative AI Profile, published as NIST AI 600-1 on 26 July 2024, is a cross-sector companion to AI RMF 1.0 for generative AI ([NIST AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)). It identifies 12 risks that are unique to, or made worse by, generative AI ([full text](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)):

- CBRN information or capabilities
- Confabulation
- Dangerous, violent or hateful content
- Data privacy
- Environmental impacts
- Harmful bias or homogenization
- Human-AI configuration
- Information integrity
- Information security
- Intellectual property
- Obscene, degrading and/or abusive content
- Value chain and component integration

Its suggested actions are grouped under the AI RMF subcategories, so each one carries an ID tied to a function, such as GV-1.1-001 under Govern 1.1 or MP-1.1-001 under Map 1.1. That makes the profile easy to use: pick the risks that apply to your product, then pull the actions listed under the subcategories you are working on.

For most SaaS companies building on a third-party LLM, the risks that matter first are confabulation, data privacy, information security, intellectual property and value chain and component integration, because your model, embeddings and hosting usually come from other companies.

## How does the Generative AI Profile handle human oversight and monitoring?

Human oversight shows up as its own risk, human-AI configuration, and in Govern 3.2, which calls for defining and differentiating roles and responsibilities for human-AI configurations and oversight of AI systems. In practice that means writing down where a person reviews or approves AI output, who that person is, and what happens when they disagree with the model.

Monitoring runs through the profile too. Suggested actions include continuous monitoring of third-party generative AI systems in deployment (GV-6.2-004) and continuous monitoring of generative AI system impacts (MS-1.1-006). For a startup, that translates into logging prompts and outputs where privacy allows, tracking error and complaint rates for AI features, and re-checking your LLM provider's terms and security reports when they change.

## How do you implement the NIST AI RMF in a SaaS company?

NIST suggests building a Current Profile (how you manage AI risk today) and a Target Profile (the outcomes you need), then closing the gap. A lean implementation looks like this:

- [ ] Write a short AI policy and name an owner for AI risk (Govern)
- [ ] Build an AI inventory: features, models, providers, data and owners (Map)
- [ ] Classify each AI feature by impact on customers and their data (Map)
- [ ] Run a risk assessment per feature using our [AI risk assessment template](/blog/ai-risk-assessment-template/) (Map, Measure)
- [ ] Test before release: evals, abuse cases, prompt injection and data leakage (Measure)
- [ ] Review AI vendors for data retention, training on your data, sub-processors and security reports (Govern, Manage)
- [ ] Decide and record treatment for each risk, with an owner and a date (Manage)
- [ ] Add AI failures to your incident response plan (Manage)
- [ ] Map the resulting controls into SOC 2 or ISO 42001 so the evidence is collected once

Keep it proportionate. A company with one AI feature built on a single LLM API does not need a committee; it needs an owner, an inventory, a tested feature and a vendor review it can show a customer.

## How does the NIST AI RMF relate to ISO 42001 and SOC 2?

The NIST AI RMF tells you what good AI risk management looks like but cannot be certified. ISO/IEC 42001 is a certifiable AI management system standard, with certificates issued by accredited certification bodies; the two overlap heavily, so work done under one carries over. See [ISO 42001 vs NIST AI RMF](/blog/iso-42001-vs-nist-ai-rmf/) for the comparison.

SOC 2 has no AI-specific criteria, but its risk assessment, vendor management and change management fit the AI RMF's outputs naturally. Adding AI risks and controls there is often the quickest way to answer enterprise AI questionnaires.

## In practice

I've spent more than 15 years in security, doing hands-on implementation rather than only advising, and I'm currently studying AI security strategy and governance, including the NIST AI RMF, MITRE ATLAS and the EU AI Act. When we review AI vendors for clients, the most common gap is data retention: companies rarely check whether the provider trains on their data, who its sub-processors are, or what the provider's SOC 2 report actually covers. That is Govern and Manage work, and it is usually the first thing we fix. We also pen test LLM features in-house and map the findings to SOC 2 evidence, with retesting included, which gives the Measure function real test results instead of a policy statement. And shadow AI belongs in Map: on one engagement, CASB discovery showed staff putting company data into personal AI accounts. We fixed it with a company-accounts-only rule enforced in the CASB, while approved AI tools stayed available.

## FAQ

### Is the NIST AI RMF mandatory?

No. NIST states it is intended for voluntary use. It is still useful as a shared language when customers ask how you manage AI risk.

### Can you get NIST AI RMF certified?

No. There is no official certification. You can be assessed against it and share the results with customers, or formalise the same work into ISO/IEC 42001, which is certifiable.

### Where is the official NIST AI RMF Core with Govern, Map, Measure and Manage?

The official text is NIST AI 100-1, and the Core with all categories and subcategories is published on the NIST AI Resource Center. NIST's AI RMF Playbook adds further guidance alongside it.

### Is the NIST AI RMF being updated?

NIST says AI RMF 1.0 is being revised as part of the White House AI Action Plan, without a published date. The Generative AI Profile and other profiles build on the current version.

Related: compare it with the certifiable standard in [ISO 42001 vs NIST AI RMF](/blog/iso-42001-vs-nist-ai-rmf/) or start with our [AI risk assessment template](/blog/ai-risk-assessment-template/). See our [AI governance service](/ai-governance/) for NIST AI RMF assessments, or [book a free scoping call](/contact/).
