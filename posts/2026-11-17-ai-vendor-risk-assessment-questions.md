---
title: AI Vendor Risk Assessment: 25 Questions to Ask
description: 25 AI vendor risk assessment questions on data retention, training, sub-processors, SOC 2 scope, model changes and exit, plus how to tier vendors.
date: 2026-11-17
tags: AI governance, vendor risk, SOC 2
updated: 2026-12-09
keyword: ai vendor risk assessment questions
takeaways: Standard security questionnaires miss most AI-specific risks, such as training on your data, prompt retention and hidden model sub-processors.|The most common gap is data retention: companies rarely confirm how long the provider keeps prompts and outputs, or whether it trains on them.|Ask who the sub-processors and underlying model providers are, and whether the vendor's SOC 2 report actually covers the AI feature.|Tier vendors by data sensitivity and criticality so high-risk AI vendors get the full 25 questions and low-risk tools get a short subset.|Red flags include training on customer data by default, vague retention answers and an AI feature carved out of the vendor's SOC 2 report.
---

**An AI vendor risk assessment asks how a vendor uses your data, how long it keeps it, who else receives it, how its models behave and what its assurance actually covers.** Standard security questionnaires ask about encryption and SOC 2 but rarely ask whether your prompts become training data or which model provider sits behind the product. These 25 questions fill that gap. Use them for model providers, AI features inside SaaS tools and AI startups you buy from.

## Why aren't standard security questionnaires enough for AI vendors?

A vendor can pass a classic security questionnaire and still create AI risk. Three things change with AI:

- **Your data can become their training data.** Prompts, files and outputs may be used to improve models unless the contract says otherwise.
- **Retention is longer and less visible.** Even when training is off, providers often keep prompts and outputs for abuse monitoring or debugging.
- **There is usually a model provider behind the vendor.** A SaaS tool's AI feature often sends your data to a separate model provider, sometimes in another region, and your review of the vendor doesn't cover that provider unless you ask.

## What are the 25 AI vendor risk assessment questions?

### Data use, retention and training

1. Is our data (prompts, files, outputs) used to train or improve your models? Can that be turned off contractually?
2. How long are prompts, outputs and logs retained, and can retention be reduced or set to zero?
3. Who at your company can access our data, and under what circumstances (e.g. abuse monitoring, support)?
4. Where is our data processed and stored? Can we choose the region?
5. Which sub-processors, including underlying model providers, receive our data? How will we be told about changes?

### Security and assurance

6. What independent assurance do you have (SOC 2 Type II, ISO 27001, ISO 42001)? Can we see the report?
7. Does that report cover the AI feature we're buying, or is the model provider carved out?
8. How is our data isolated from other customers' data, including in caches, embeddings and retrieval indexes?
9. Do you support SSO, MFA and role-based access for your console?
10. How are API keys issued, scoped, rotated and revoked?
11. Do you test for AI-specific threats such as prompt injection, data exfiltration and jailbreaks?

### Model behaviour and change

12. Which underlying models do you use, and how will we be told when they change?
13. How do you evaluate accuracy, safety and bias before releasing model changes?
14. What controls limit harmful, misleading or off-policy outputs, and can we configure them?
15. If your product takes actions (an AI agent), what permissions does it need, and can high-impact actions require human approval?

### Transparency and compliance

16. Do you document intended use, limitations and known risks for your AI features?
17. How do you support our obligations under the EU AI Act, such as transparency and marking AI-generated content?
18. Do you have an AI governance program or policy, and who owns it?
19. How do you handle data subject requests that involve AI-processed data?

### Incidents and continuity

20. How fast will you notify us of security or AI-related incidents, such as data exposed through model output?
21. What logs can we access to investigate misuse or incidents?
22. What are your uptime commitments, and what happens if your model provider is unavailable?

### Contract and exit

23. Which contract terms back your answers (DPA, no-training clause, retention limits, sub-processor notice)?
24. What is your liability position for AI-related data incidents?
25. If we leave, how is our data, including fine-tuned models, embeddings and logs, returned or deleted, and can you confirm it?

## How do you tier AI vendors?

Don't send all 25 questions to everyone. Rate each vendor by **data sensitivity × criticality** and match the depth of review to the tier.

![AI vendor risk tiering: data sensitivity against business criticality decides whether a vendor gets a light, standard or full AI review](/assets/blog/ai-vendor-risk-tiering.webp){width=1200 height=900}

| Tier | Typical example | Review |
|---|---|---|
| Low | AI writing tool used with public or internal content only | Questions 1, 2, 5, 6, 20 plus approved-use rules |
| Medium | AI feature inside a SaaS tool that touches internal or confidential data | Data, security and incident sections plus contract terms |
| High | Model API or AI vendor processing customer data inside your product | All 25 questions, the vendor's assurance report, contract terms and annual re-review |

Record results in the same vendor risk register you use for SOC 2, so auditors see one process. High-tier AI vendors that support your product usually also appear in your SOC 2 report. See [does SOC 2 cover AI and LLM vendors](/blog/does-soc-2-cover-ai-llm-vendors/).

## What are the red flags in AI vendor answers?

- Training on customer data by default with no contractual opt-out
- Vague or missing answers on retention ("we keep data as long as necessary")
- Can't name the underlying model provider or sub-processors
- An assurance report that carves out the AI feature, with nothing offered in its place
- No notice of model changes
- Agents that need broad, standing access with no approval step

## In practice

The gap I see most often in client vendor reviews is **data retention**. Most companies never check it with the provider. They don't realise the provider may be training on company data, they don't know who the sub-processors are, and they don't know what the vendor's SOC 2 report actually has in scope. Those four answers (retention, training, sub-processors, SOC 2 scope) are where I start every AI vendor review, before any of the longer questionnaire.

## FAQ

### How do I assess if a vendor's AI decisioning systems have adequate security controls in production?

Ask for evidence rather than promises: the vendor's current SOC 2 or ISO 42001 report and its scope, how automated decisions are logged and monitored, who can review or override them, how model and prompt changes are tested before release, and how the system is protected against prompt injection and data leakage. Then score the answers against the 25 questions above and tier the vendor by the impact of a wrong decision, reassessing at least annually and whenever the vendor changes models.

### Our vendor risk assessment process is overwhelmed with AI services no one told us about. What should we do?

Start with discovery and triage: build an inventory of the AI services already in use from SSO, expense and browser or CASB data, then tier them so only the ones touching customer or sensitive data get the full review. Give people an approved list of company-account AI tools and a short intake form for new requests, as covered in our [shadow AI governance guide](/blog/shadow-ai-governance/).

### Should we send all 25 questions to every vendor?

No. Tier your vendors. Use the full list for high-risk vendors and a short subset (data use, retention, sub-processors, assurance, incidents) for low-risk tools.

### How often should AI vendors be reassessed?

At least annually, and whenever the vendor changes models, terms or sub-processors, or you expand what data you send.

### What if an AI vendor has no SOC 2 report?

For low-risk internal use, a questionnaire and contract review can be enough. For a vendor processing customer data, missing assurance is a real risk. Ask for ISO 27001 or a recent penetration test, add contract protections, or choose another vendor.

### Do AI vendors need to be in our SOC 2 scope?

If they process customer data or support your product, yes. They are usually listed as subservice organizations. See [SOC 2 for AI companies](/soc-2-for-ai-companies/).

Related: [shadow AI governance](/blog/shadow-ai-governance/), the [AI risk assessment template](/blog/ai-risk-assessment-template/) and what an [AI security assessment](/blog/ai-security-assessment/) covers. Want an AI vendor risk process that fits your SOC 2 program? [Book a free scoping call](/contact/) or see our [AI governance service](/ai-governance/).
