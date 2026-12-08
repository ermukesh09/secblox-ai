---
title: EU AI Act for US SaaS Companies: What Applies Now
description: Does the EU AI Act apply to US companies? Scope, provider vs deployer roles, risk tiers, dates, fines and a practical checklist for US SaaS teams.
date: 2026-11-17
updated: 2026-12-09
tags: EU AI Act, AI governance, SaaS
keyword: eu ai act for us companies
takeaways: The EU AI Act can apply to a US SaaS company with no EU office: Article 2 covers providers and deployers outside the EU when their AI system's output is used in the EU.|Prohibited practices and AI literacy have applied since 2 February 2025, general-purpose AI model obligations since 2 August 2025, and Article 50 transparency since 2 August 2026.|Under the 2026 Digital Omnibus, high-risk rules for Annex III systems apply from 2 December 2027 and for AI in regulated products (Annex I) from 2 August 2028.|Fines reach €35 million or 7% for prohibited practices and €15 million or 3% for most other breaches; for SMEs and start-ups, the lower of the two figures applies.|Start with an AI inventory, a provider or deployer role and a risk tier for each system, then fix Article 50 disclosures first.
draft: false
---

**Yes, the EU AI Act can apply to a US company with no EU office: it covers providers and deployers outside the EU whenever the output of their AI system is used in the EU, and providers placing AI systems on the EU market wherever they are based.** For most US SaaS companies, the obligations live today are the bans on prohibited practices, AI literacy for staff and the Article 50 transparency rules. The heavier high-risk rules start on 2 December 2027 for Annex III systems, after the 2026 Digital Omnibus moved the dates.

This guide covers scope, roles, risk tiers, what applies now versus later, fines and a checklist you can work through. It is a practical overview, not legal advice.

## Does the EU AI Act apply to US companies?

The Act follows the AI system and its output, not your headquarters. Article 2 lists who is in scope, including ([Article 2, AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2)):

- **Providers** placing AI systems on the EU market or putting them into service, whether they are established in the EU or in a third country
- **Providers and deployers in a third country** where the output produced by the AI system is used in the EU
- Importers, distributors and authorised representatives of non-EU providers

So a US company with EU customers using its AI features is very likely in scope. So is a US company whose AI output (a score, a summary, a generated image) is used by someone in the EU. There are narrow exclusions, such as AI developed solely for scientific research and testing before a system is placed on the market, but ordinary SaaS features don't fall under them.

![EU AI Act timeline for US companies: prohibitions and AI literacy from February 2025, GPAI obligations from August 2025, Article 50 from August 2026, high-risk Annex III from December 2027 and Annex I from August 2028](/assets/blog/eu-ai-act-for-us-saas-companies-timeline.webp){width=1200 height=900}

### Quick test: does it apply to us?

- Do EU customers or EU users use any AI feature in your product?
- Does your AI output (decisions, scores, text, images) reach people or businesses in the EU, even through a US customer's EU subsidiary?
- Do you use AI tools internally on EU staff or EU applicants?

If any answer is yes, treat yourself as in scope for that system and work out your role.

## Are you a provider or a deployer?

The two main roles carry different duties ([Article 3, AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3)):

- A **provider** develops an AI system or general-purpose AI model, or has one developed, and places it on the market or puts it into service under its own name or trademark.
- A **deployer** uses an AI system under its authority in a professional context.

A typical AI-enabled SaaS company is both. If you build an assistant on top of a third-party LLM API and ship it under your brand, you are likely the provider of that AI system, even though someone else trained the model. The model company carries the separate general-purpose AI (GPAI) model obligations. When your HR team uses an AI screening tool, or your marketing team uses an image generator, you are the deployer. Decide the role per system, not once for the company.

## Which risk tier is your AI feature in?

The Act sorts AI uses into tiers, and the tier decides the work:

| Tier | Examples | What it means for you |
|---|---|---|
| **Prohibited** (Article 5) | Manipulative or deceptive techniques causing significant harm, social scoring, emotion inference at work or school, untargeted facial image scraping | Banned. Check no feature or internal use comes close |
| **High-risk** (Annex III areas) | Recruitment and worker management, credit scoring, life and health insurance pricing, education, biometrics, critical infrastructure | Risk management, data governance, technical documentation, record-keeping, human oversight, accuracy and cybersecurity, a quality management system and a conformity assessment, from 2 December 2027 |
| **Transparency** (Article 50) | Chatbots and assistants, AI-generated content, deepfakes, emotion recognition | Tell people they are dealing with AI and mark synthetic content |
| **Minimal** | Spam filters, internal code assistants, most analytics | No specific duties beyond AI literacy |

Sources: [Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5), [Article 16](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-16) and [Annex III](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3) on the AI Act Service Desk.

Most B2B SaaS features land in transparency or minimal. If your product screens job applicants, scores creditworthiness or prices life or health insurance for individuals, assume high-risk until a proper assessment says otherwise. A non-EU provider of a high-risk system must also appoint an authorised representative in the EU before making it available there ([Article 22](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-22)).

## What applies now, and what applies later?

The Act entered into force on 1 August 2024 and phases in. The Digital Omnibus on AI, Regulation (EU) 2026/1744, adopted on 8 July 2026 and in force since 27 July 2026, amended several dates ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng)). The current timeline from the Commission's AI Act Service Desk ([implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)):

| Date | What applies | Status |
|---|---|---|
| 2 Feb 2025 | Prohibited practices; definitions and AI literacy | Applies |
| 2 Aug 2025 | Obligations for general-purpose AI model providers | Applies |
| 2 Aug 2026 | Article 50 transparency; national and EU enforcement starts for prohibitions, GPAI, transparency and AI literacy | Applies |
| 2 Dec 2026 | New bans on AI generating non-consensual sexual deepfakes and child sexual abuse material; end of the Article 50(2) marking grace for generative AI already on the market before 2 Aug 2026 | Applies |
| 2 Dec 2027 | High-risk rules for Annex III systems | Later |
| 2 Aug 2028 | High-risk rules for AI in regulated products (Annex I) | Later |

**AI literacy** catches more US companies than they expect. Article 4 requires providers and deployers to take measures to support the AI literacy of their staff. The Omnibus amended it so that no specific level of literacy has to be guaranteed, but it remains an obligation, and the Commission's FAQ confirms it covers a company whose employees use a general-purpose chatbot for copy or translation ([AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers)).

**Article 50** is the one most SaaS products have to deal with now. Our [EU AI Act Article 50 guide](/blog/eu-ai-act-article-50-transparency/) covers chatbot disclosure and content marking in detail.

## What are the fines under the EU AI Act?

Article 99 sets the maximums ([Article 99](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-99)):

- **Prohibited practices:** up to €35 million or 7% of total worldwide annual turnover, whichever is higher
- **Most other obligations, including Article 50:** up to €15 million or 3%, whichever is higher
- **Incorrect or misleading information to authorities:** up to €7.5 million or 1%, whichever is higher

For SMEs, including start-ups, each fine is capped at whichever figure is lower. General-purpose AI model providers have their own penalty article. National market surveillance authorities do most of the enforcement.

## What should a US SaaS company do first?

Use this checklist:

- [ ] Build an AI inventory: every AI feature you ship and every AI tool staff use, with owner, purpose, data and model provider
- [ ] Mark which systems have EU users or produce output used in the EU
- [ ] Assign a role (provider, deployer or both) to each system
- [ ] Classify each system: prohibited, high-risk, transparency or minimal
- [ ] Fix Article 50 now: AI-interaction notices at first interaction, machine-readable marking of generated content
- [ ] Run AI literacy training for staff who build or use AI
- [ ] Review model providers on data retention, training on your data, sub-processors and security reports, using our [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/)
- [ ] For any likely high-risk system, start a gap analysis against the 2 December 2027 requirements
- [ ] Record decisions in a risk register, such as our [AI risk assessment template](/blog/ai-risk-assessment-template/)
- [ ] Get EU legal counsel to confirm classification for anything borderline

## How does this fit with SOC 2, GDPR and ISO 42001?

SOC 2 proves your security controls operate; it has no AI-specific criteria and doesn't address AI Act duties, but its access control, change management, logging and vendor management give you much of the groundwork. GDPR keeps applying alongside the AI Act, which states it does not affect the GDPR. **ISO/IEC 42001** is a certifiable AI management system, with certificates issued by accredited certification bodies, and gives you a structure to run AI governance and evidence it. Many teams use it as the operating model and map AI Act duties onto it. See our [ISO 42001 readiness](/iso-42001/) and, for a lighter starting point, [AI governance for SaaS startups](/blog/ai-governance-for-saas-startups/).

## In practice

I've spent more than 15 years in security, mostly in hands-on implementation, and I'm studying AI security, risk, governance and compliance, including the EU AI Act, the NIST AI RMF and MITRE ATLAS. The provider side of the AI Act leans heavily on your model provider. When we review AI vendors for clients, the most common gap is data retention: companies rarely check whether the provider trains on their data, who its sub-processors are, or what its SOC 2 report actually covers. Shadow AI belongs in the deployer side of the inventory too. On one engagement, CASB discovery showed staff putting company data into personal AI accounts; we fixed it with a company-accounts-only rule enforced in the CASB, while approved AI tools stayed available. Both points belong in your AI Act inventory before you classify anything.

## FAQ

### Does hosting in the US instead of the EU change our EU AI Act obligations?

No. AI Act scope turns on whether your AI system is placed on the EU market or its output is used in the EU, not where your servers are. Hosting location matters more for GDPR and data transfer questions, which run alongside the AI Act.

### Is there one platform that covers data privacy and EU AI Act requirements?

Tools can track inventories, assessments and evidence, but no tool decides your role or risk tier for you. The shared foundation is the same: a data and AI inventory, vendor reviews and documented decisions, which serve both GDPR and AI Act work.

### Does using a model provider's API make us a provider?

If you build the model into a product or feature you offer under your own name, you are generally the provider of that AI system. The model company carries the separate general-purpose AI model obligations.

### We only sell to US customers. Are we in scope?

If no AI output from your systems is used in the EU, your exposure is low. Check for EU subsidiaries of US customers and EU-based users before concluding.

### Is this legal advice?

No. It's a practical overview. Confirm your obligations with EU legal counsel; we help build the inventory, controls and evidence they will ask for.

Related: [EU AI Act Article 50 transparency](/blog/eu-ai-act-article-50-transparency/) and [AI governance for SaaS startups](/blog/ai-governance-for-saas-startups/). See our [AI governance service](/ai-governance/) and [ISO 42001 readiness](/iso-42001/), or [book a free scoping call](/contact/).
