---
title: EU AI Act Article 50: Transparency for AI Features
description: EU AI Act Article 50 compliance for SaaS: chatbot disclosure, AI content marking, deepfake labels, provider vs deployer duties, dates, fines and a checklist.
date: 2026-11-17
updated: 2026-12-09
tags: EU AI Act, AI governance, transparency
keyword: eu ai act article 50
takeaways: Article 50 of the EU AI Act requires that people know when they are dealing with AI, and it has applied since 2 August 2026.|Providers must disclose AI interaction (chatbots, assistants, voice agents) and mark synthetic content in a machine-readable way; deployers must disclose deepfakes, public-interest AI text, emotion recognition and biometric categorisation.|Generative AI systems already on the market before 2 August 2026 had until 2 December 2026 to meet the marking rule, so that grace period is now over.|US companies are in scope when their AI system's output is used in the EU, and breaches can be fined up to €15 million or 3% of worldwide annual turnover.
draft: false
---

**Article 50 of the EU AI Act requires that people know when they are dealing with AI: chatbots must say they are AI, AI-generated content must be marked in a machine-readable way, and deepfakes, public-interest AI text, emotion recognition and biometric categorisation must be disclosed.** It has applied since 2 August 2026, the short grace period for older generative AI systems ended on 2 December 2026, and breaches can be fined up to €15 million or 3% of worldwide annual turnover. It covers everyday AI features, not just high-risk systems.

## What does Article 50 of the AI Act require?

Article 50 sets four transparency obligations, split between the provider (who builds the AI system) and the deployer (who uses it), plus a rule on how the information is given ([Article 50, AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)):

| Paragraph | Situation | Who must act | What's required | Main exceptions |
|---|---|---|---|---|
| **50(1)** | People interact directly with an AI system (chatbots, assistants, voice agents) | Provider | Design the system so people are told they're interacting with AI | Obvious to a reasonably well-informed person from context; authorised law enforcement uses |
| **50(2)** | AI generates synthetic audio, image, video or text | Provider | Mark outputs in a machine-readable format so they are detectable as AI-generated or manipulated | Assistive standard editing; outputs that don't substantially alter the input |
| **50(3)** | Emotion recognition or biometric categorisation | Deployer | Inform the people exposed to it, and process personal data under the GDPR | Authorised law enforcement uses |
| **50(4)** | Deepfake image, audio or video, or AI text published to inform the public on matters of public interest | Deployer | Disclose that the content is AI-generated or manipulated | Lighter touch for evidently artistic or satirical work; text that has had human review and has an accountable editor |
| **50(5)** | All of the above | Both | Information must be clear and distinguishable, given at the latest at first interaction or exposure, and meet accessibility requirements | None |

The marking in 50(2) has to be effective, interoperable, robust and reliable as far as technically feasible, taking into account the type of content, cost and the state of the art. In other words, the law sets the outcome and leaves the method (metadata, watermarking or similar) to you and your model provider.

## Who does Article 50 apply to: provider or deployer?

The Commission's definitions decide which column you sit in ([Commission FAQ on Article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)):

- A **provider** develops an AI system, or has one developed, and places it on the EU market or puts it into service under its own name or trademark.
- A **deployer** uses an AI system under its own authority in a professional context.

![EU AI Act Article 50: providers must disclose AI interaction and mark synthetic content, deployers must disclose deepfakes, public-interest AI text, emotion recognition and biometric categorisation](/assets/blog/eu-ai-act-article-50-transparency-roles.webp){width=1200 height=900}

A typical US SaaS company can be both. If you ship an in-app assistant under your brand on top of an LLM API, you likely fit the provider definition for that feature, even though someone else built the model. If your marketing team publishes AI-generated video, you are the deployer of that tool. Map each feature and each internal use separately; the answer often differs.

Being outside the EU does not take you out of scope. The Commission states that providers established outside the EU are subject to the AI Act if the output of their AI system is used in the EU. See [EU AI Act for US SaaS companies](/blog/eu-ai-act-for-us-saas-companies/) for scope and roles across the whole Act.

## When does Article 50 apply, and what are the fines?

Article 50 has applied since **2 August 2026**. Generative AI systems already on the market before that date got a short extension for the machine-readable marking rule in 50(2) only, until **2 December 2026**. That date has now passed, so every generative AI system in scope should be marking its outputs. Content generated before 2 August 2026 doesn't have to be labelled retroactively, although the Commission encourages it where possible.

Fines for breaching Article 50 can reach **€15 million or 3% of total worldwide annual turnover** for the preceding financial year, with proportionality considered for SMEs and small mid-caps. National market surveillance authorities do most of the enforcement.

Two documents help you interpret the rules: the Commission's guidelines on transparency of AI-generated content, and a voluntary Code of Practice on transparency of AI-generated content, which the Commission and the AI Board have assessed as adequate and which covers paragraphs 50(2), 50(4) and 50(5). The high-risk rules are on a separate, later timeline; Article 50 is the part of the Act most SaaS products have to deal with now.

## What does good EU AI Act chatbot disclosure look like?

The test in 50(5) is "clear and distinguishable, at the latest at first interaction". In practice, good disclosure is:

- Shown **before or at the start** of the conversation, not after the fifth message
- In plain language and in the user's language ("You're chatting with an AI assistant")
- Present on every channel: web, mobile, email replies and voice
- Accessible, for example readable by screen readers
- Backed by a route to a human where the stakes are high, such as billing or account access

A line in your terms of service is not enough on its own. The "obvious from context" exception is narrow; a support chat with a human name and avatar is exactly the case where users may not realise they are talking to AI.

## How do you comply with Article 50 as a US SaaS company?

Use this as your Article 50 compliance checklist:

- [ ] Inventory every AI feature that talks to people or generates content, plus internal uses such as marketing
- [ ] Assign a role (provider, deployer or both) to each feature and use
- [ ] Add an AI-interaction notice at the start of every chat, assistant and voice experience
- [ ] Confirm generated images, audio, video and text carry machine-readable marking, and check what your model provider supports
- [ ] Label deepfakes and AI-written public-interest content you publish, unless a human editor reviews and takes responsibility for it
- [ ] Notify people before any emotion recognition or biometric categorisation, and check the GDPR basis
- [ ] Make notices accessible and consistent across web, mobile and voice
- [ ] Add the notices to change management so a redesign can't quietly remove them
- [ ] Keep evidence: screenshots, design decisions, test records and vendor confirmations
- [ ] Put marking and disclosure support into your AI vendor contracts and reviews

## How does Article 50 fit with your wider AI governance program?

Article 50 controls sit naturally in an AI governance program, next to your AI inventory, AI policy and risk assessments. They also fit SOC 2: change management protects the disclosures, and your vendor management process is where you confirm your LLM provider supports marking. Our [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/) cover the vendor side, and [AI governance for SaaS startups](/blog/ai-governance-for-saas-startups/) covers the rest of the program.

## In practice

When we review AI vendors for clients, the most common gap is data retention: companies rarely check whether the provider trains on their data, who its sub-processors are, or what the provider's SOC 2 report actually covers. Article 50 adds one more question to that same review: does the provider support the content marking your product now needs? We also pen test LLM features in-house, and the same engagement is a natural point to check that AI disclosures appear where they should and can't be bypassed. I'm studying AI governance and compliance, including the EU AI Act and the NIST AI RMF, and my approach is the same as with SOC 2 over 15+ years of hands-on security work: build the control into the product, then keep the evidence, rather than writing a policy nobody can verify.

## FAQ

### Does Article 50 apply to US companies?

Yes, if the output of your AI system is used in the EU. The Commission confirms that providers outside the EU are subject to the AI Act in that case. If EU users chat with your AI assistant, assume Article 50 applies.

### Is a line in our terms of service enough?

Generally no. Article 50 expects people to be informed clearly, at the latest at the first interaction or exposure, not in documents they may never read.

### Is "AI Act Artikel 50" the same as Article 50?

Yes. Artikel 50 is the German name for the same article of the EU AI Act. The obligations are identical in every EU language.

### Is this legal advice?

No. It's a practical overview; confirm your obligations with EU legal counsel. We help build the inventory, controls and evidence.

Related: [the EU AI Act for US SaaS companies](/blog/eu-ai-act-for-us-saas-companies/) and [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/). See our [AI governance service](/ai-governance/) or, for an Article 50 readiness check, [book a free scoping call](/contact/).
