---
title: Does SOC 2 Cover AI and LLM Vendors?
description: How SOC 2 treats AI and LLM vendors: subservice organizations, the carve-out method, CSOCs and CUECs, and the evidence auditors ask for in 2026.
date: 2026-11-17
tags: SOC 2, AI vendors, LLM
updated: 2026-12-09
keyword: soc 2 ai llm vendors
takeaways: Yes: if your product sends customer data to an AI or LLM provider, that provider belongs in your SOC 2 story, usually as a subservice organization.|SOC 2 has no AI-specific criteria; the Trust Services Criteria apply to every component that processes customer data, including model APIs.|Most reports use the carve-out method, which names the LLM provider but excludes its controls from testing, so you must review the provider yourself.|Auditors ask for a vendor inventory, the provider's own assurance report, no-training and retention terms, key and access controls, and change management for prompts and models.|When you read a vendor's SOC 2 report, check whether its AI provider is carved out before treating the AI feature as covered.
---

**Yes. If your product sends customer data to an AI or LLM provider, that provider belongs in your SOC 2 report, almost always as a subservice organization.** SOC 2 has no AI-specific criteria, but the Trust Services Criteria apply to every component that processes customer data. Most reports use the **carve-out method**: the report names the model provider but excludes its controls from testing, so you must show how you selected, reviewed and monitor it.

## Does SOC 2 apply to AI and LLM features?

Yes. There is no separate "SOC 2 for AI". Auditors map your models, prompts, agents and AI vendors onto the same Trust Services Criteria they use for the rest of your system: security, availability, confidentiality, processing integrity and privacy. An AI feature that processes customer data is part of your system boundary, whether the model runs in your cloud or behind a third-party API.

## Is an LLM provider a vendor or a subservice organization?

It depends on what it does for your system:

- **Subservice organization**: it performs part of the service you deliver and its controls matter to your commitments. A model API that processes customer prompts and returns results inside your product usually fits here.
- **Vendor**: it supports your business but isn't part of the system you describe, such as an AI writing assistant your marketing team uses.

Ask: *if this provider failed or leaked data, would my customers' data or service be affected?* If yes, treat it as a subservice organization.

## What is the difference between carve-out and inclusive?

![SOC 2 carve-out for an LLM provider: your system boundary includes your app and controls; the LLM provider sits outside it as a carved-out subservice organization, linked by complementary subservice organization controls and your monitoring](/assets/blog/soc-2-llm-carve-out.webp){width=1200 height=900}

| Method | What it means | When it's used |
|---|---|---|
| **Carve-out** | Your report describes the provider's role but excludes its controls from testing; you rely on its own assurance and your monitoring | Almost always for large model providers |
| **Inclusive** | The provider's controls are described and tested as part of your audit | Rare: it needs the provider's cooperation |

With carve-out, your system description lists **complementary subservice organization controls (CSOCs)**, the controls you expect the provider to operate, such as not training on your data, limiting retention and securing its infrastructure. You must show you monitor them, usually by reviewing the provider's SOC 2 or ISO 27001 report each year.

Your own report may also list **complementary user entity controls (CUECs)**, the things your customers must do. For AI features that can include not sending prohibited data types, or reviewing AI output before acting on it.

## What do auditors ask about AI and LLM providers?

1. Which AI providers process customer data, and for which features?
2. Have you reviewed their assurance reports (SOC 2, ISO 27001), and how did you handle exceptions?
3. Do their terms allow them to **train on your customers' data**? Is that switched off, and where is it in the contract?
4. How long do they **retain** prompts and outputs? Can retention be reduced to zero?
5. Where is data processed (region / residency)?
6. Who in your company can access model consoles and API keys?
7. How are prompt, system instruction and model version changes reviewed before release?
8. How would you detect and respond to an AI-related incident, such as data exposed through model output?
9. What happens to availability commitments if the model provider has an outage?

## What controls should you have in place?

- [ ] **Vendor inventory** listing every AI provider, the data it receives and its risk rating
- [ ] **Annual review** of each provider's assurance report, with follow-up on exceptions and CSOCs
- [ ] **Contract terms**: no training on customer data, limited retention, breach notification, sub-processor disclosure
- [ ] **Access control**: SSO and MFA on provider consoles, keys in a secrets manager, rotation, least privilege
- [ ] **Change management** for prompts, system instructions and model versions
- [ ] **Data minimisation**: send only what the feature needs; strip or mask sensitive fields
- [ ] **Monitoring**: usage, errors and unusual volumes on AI API keys
- [ ] **Availability plan**: timeouts, fallbacks or a second provider for critical AI features

## How should the system description cover AI providers?

Name each AI provider as a subservice organization, explain what data flows to it and for which feature, state whether it is carved out, and list the CSOCs you rely on. Buyers read this section closely, and a clear description of AI data flows builds trust. See [SOC 2 for AI companies](/soc-2-for-ai-companies/).

## In practice

In a recent SOC 2 report I worked with, the auditor **specifically named the AI provider and stated it was carved out**. The report did not test the provider's controls. Two lessons follow. If you're the company being audited, the review of your AI provider is your job: the inventory, the annual review of its assurance report and the contract terms are what the auditor will sample. If you're a buyer reading a vendor's report, look for that carve-out line before you assume the vendor's AI feature is covered by its SOC 2.

## FAQ

### What does SOC 2 compliance mean for AI image-generation vendors?

It means a licensed CPA firm has tested the vendor's controls over the systems in its report scope, usually Security plus any optional criteria it chose, for the period covered; it does not certify the images or the model's outputs. Check that the scope includes the image models and the storage of your uploads and generated images, how long that data is kept, and whether the model provider is carved out.

### How do you check whether an LLMOps platform passes security review, SOC 2 and GDPR?

Ask for the platform's current SOC 2 Type 2 report and read its scope, exceptions and carved-out providers, then request its data processing agreement, sub-processor list and data residency options for GDPR. Confirm in writing whether your prompts and outputs are used for training and how long they are retained.

### Do we need our model provider's SOC 2 report?

You need some independent assurance over their controls, usually their SOC 2 Type II report or ISO 27001 certificate. Review it, record the review and track any exceptions.

### What if an AI tool has no SOC 2 report?

Assess the risk. For low-risk internal use, a security questionnaire and contract review may be enough. For tools processing customer data, missing assurance is a real risk, so consider alternatives or compensating controls.

### Do internal AI tools need to be in our SOC 2 scope?

Only if they process in-scope data or support the system. Cover them with your AI acceptable use policy and vendor process either way, and watch for [shadow AI](/blog/shadow-ai-governance/). See our [AI acceptable use policy guide](/blog/ai-acceptable-use-policy/).

### Does a vendor's SOC 2 report cover its AI feature?

Not necessarily. If the vendor's model provider is carved out, the report does not test the provider's controls. Ask the vendor how it reviews that provider.

Use our [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/) for the review itself. Need help scoping AI vendors for your SOC 2? [Book a free scoping call](/contact/).
