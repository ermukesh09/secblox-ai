---
title: ISO 42001 vs NIST AI RMF: Which First?
description: ISO 42001 vs NIST AI RMF: certifiable standard vs voluntary framework, how the four functions map to the clauses, and which an AI startup should start with.
date: 2026-11-19
updated: 2026-12-09
tags: ISO 42001, NIST AI RMF, AI governance
keyword: iso 42001 vs nist ai rmf
takeaways: ISO/IEC 42001 is a certifiable AI management system standard; NIST AI RMF 1.0 is a voluntary US framework with no certification.|NIST AI RMF organises AI risk work into four functions, 19 categories and 72 subcategories; ISO 42001 wraps similar work in a management system with clauses 4–10 and Annex A controls.|A crosswalk published on NIST's AI Resource Center maps every AI RMF function to ISO 42001 clauses, so work done for one carries into the other.|Most AI startups start with NIST AI RMF to build the risk practice, then formalise into ISO 42001 when customers ask for a certificate.|ISO 42001 adds internal audit, management review and an external audit, which is where the extra effort goes.
draft: false
---

**ISO/IEC 42001 is a certifiable management system standard for AI; the NIST AI Risk Management Framework (AI RMF 1.0) is a voluntary US framework for managing AI risk, with no certification.** NIST AI RMF tells you what good AI risk management looks like. ISO 42001 turns that work into a management system an accredited certification body can audit and certify. Most AI startups get the best result by using NIST AI RMF to build the risk practice, then formalising it into ISO 42001 when customers start asking for proof.

The two overlap heavily. A crosswalk listed on NIST's AI Resource Center maps every AI RMF function to ISO 42001 clauses ([NIST crosswalk documents](https://airc.nist.gov/airmf-resources/crosswalks/)), so the choice is mostly about order and evidence, not about picking the wrong framework.

## What is the difference between ISO 42001 and NIST AI RMF?

| | ISO/IEC 42001 | NIST AI RMF 1.0 |
|---|---|---|
| Type | International management system standard | Voluntary framework from the US National Institute of Standards and Technology |
| Published | 18 December 2023 | 26 January 2023 (Generative AI Profile, AI 600-1: 26 July 2024) |
| Certifiable? | Yes, by an accredited certification body ([cost and timeline](/blog/iso-42001-certification-cost-timeline/)) | No; you can be assessed against it, but no certification exists |
| Structure | Clauses 4–10 plus Annex A: 38 controls in 9 control objectives | Four functions (Govern, Map, Measure, Manage), 19 categories, 72 subcategories |
| Who uses it | Organisations that develop, provide or use AI and want a certificate customers can check | Organisations designing, developing, deploying or using AI that want a shared language for AI risk |
| Effort | Higher: a documented management system, internal audit, management review and a two-stage external audit | Lower: proportionate, self-directed; no external audit |
| How they map | Clauses cover all four AI RMF functions | Each function maps to ISO 42001 clauses in a published crosswalk |

Sources: [ISO](https://committee.iso.org/standard/42001); [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework); [AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/); Annex A count from the [Cloud Security Alliance](https://cloudsecurityalliance.org/blog/2025/05/08/iso-42001-lessons-learned-from-auditing-and-implementing-the-framework).

## What does ISO 42001 require?

ISO 42001 follows the same management system structure as ISO 27001, so it will look familiar if you already run an ISMS. Its clauses cover context and scope (4), leadership and the AI policy (5), planning, including AI risk assessment, risk treatment and AI system impact assessment (6), support such as competence and documented information (7), operation (8), performance evaluation through monitoring, internal audit and management review (9), and improvement (10).

On top of the clauses, you select Annex A controls and justify the choice in a Statement of Applicability. The controls cover areas such as policies, risk and impact assessments, the AI system lifecycle and data management ([CSA](https://cloudsecurityalliance.org/blog/2025/05/08/iso-42001-lessons-learned-from-auditing-and-implementing-the-framework)). A certification body then runs a Stage 1 and Stage 2 audit, and the certificate is kept for three years with annual surveillance audits.

## What does the NIST AI RMF ask for?

The AI RMF Core has four functions:

- **Govern**: policies, accountability and a culture of AI risk management, including third-party AI risk. It's cross-cutting.
- **Map**: the context of each AI system: purpose, users, data, benefits and impacts.
- **Measure**: methods to analyse, test and monitor AI risks.
- **Manage**: prioritising and acting on risks, plus response, recovery and communication.

NIST describes the framework as voluntary, and it is being revised as part of the White House AI Action Plan ([NIST](https://www.nist.gov/itl/ai-risk-management-framework)). The Generative AI Profile, NIST AI 600-1, applies it to LLM risks such as confabulation, data privacy and information security. For the full walkthrough, see [NIST AI RMF explained](/blog/nist-ai-rmf-explained/).

## How do the NIST AI RMF functions map to ISO 42001?

![How NIST AI RMF functions map onto an ISO 42001 AI management system: Govern to clauses 4 to 7 and management review, Map to context, scope and impact assessment, Measure to risk assessment, monitoring and internal audit, Manage to risk treatment and corrective action](/assets/blog/iso-42001-vs-nist-ai-rmf-mapping.webp){width=1200 height=900}

NIST's AI Resource Center lists a crosswalk, contributed by an outside organisation, that maps each AI RMF subcategory to ISO 42001 clauses and controls ([crosswalk PDF](https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf)). It was written against the final draft (FDIS) of ISO 42001, so control numbering differs slightly from the published standard, but the clause mapping is the useful part:

- **Govern** maps mainly to clauses 4 to 7: context, leadership and AI policy (5.1–5.3), planning (6.1, 6.2) and support (7.1–7.4), plus management review (9.3). For example, Govern 2.3, executive leadership taking responsibility for AI risk decisions, maps to 5.1, 5.2 and 9.3.
- **Map** maps to context and scope (4.1, 4.3), AI objectives (6.2), AI system impact assessment (6.1.4) and documented information (7.5), plus the impact-assessment, lifecycle and data controls.
- **Measure** maps to AI risk assessment (6.1.2, 8.2), monitoring and evaluation (9.1), the internal audit programme (9.2.2) and continual improvement (10.1).
- **Manage** maps to AI risk treatment (6.1.3, 8.3), management review outputs (9.3.2, 9.3.3) and nonconformity and corrective action (10.2).

The practical reading: AI RMF work fills in most of clauses 6 and 8. What ISO 42001 adds is the management system wrapper: documented scope, objectives, internal audit, management review and an external certification audit.

## Can you use ISO 42001 and NIST AI RMF together?

Yes, and most teams should. Use the AI RMF's subcategories and the Generative AI Profile as the detailed playbook for risk work, and ISO 42001 as the structure that proves the work happens and keeps happening. One AI inventory, one risk register and one set of impact assessments can serve both, mapped through the crosswalk.

If you also have SOC 2, add it to the same map. SOC 2 remains the security report US buyers expect, and its risk assessment, vendor and change management controls already line up with much of this work; see [SOC 2 vs ISO 42001](/blog/soc-2-vs-iso-42001/).

## Which should an AI startup start with?

**Start with NIST AI RMF if:**

- No customer has asked for an AI certificate yet
- You need a working AI risk process quickly and without an external audit
- Your buyers mainly ask "how do you manage AI risk?"

**Go straight to ISO 42001 if:**

- Enterprise or regulated customers ask for a certificate in security reviews
- You sell into markets that favour ISO certificates, or want a recognised standard behind your AI governance
- You already run ISO 27001 and can extend the same management system

A lean path that works for either:

- [ ] Build an AI inventory, including third-party models and AI features in your SaaS tools
- [ ] Name an owner for each AI system and write an AI policy and an [AI acceptable use policy](/blog/ai-acceptable-use-policy/)
- [ ] Run an AI RMF-style risk and impact assessment for each system
- [ ] Review AI vendors for data retention, training on your data, sub-processors and SOC 2 coverage
- [ ] Record risk treatment decisions with owners and dates
- [ ] When customers ask for proof, add internal audit and management review, then book an ISO 42001 certification audit

## In practice

I'm studying AI security strategy, risk, governance and compliance, including the NIST AI RMF, MITRE ATLAS and the EU AI Act, on top of more than 15 years of hands-on security work. When we review AI vendors for clients, the most common gap is data retention: companies rarely check whether the provider trains on their data, who its sub-processors are, or what the provider's SOC 2 report actually covers. That review is Govern and Manage work under the AI RMF and supplier work under ISO 42001, so doing it once serves both. We also pen test LLM features in-house and map the findings to SOC 2 evidence, with retesting included, which gives the Measure function, and an ISO 42001 auditor, real test results instead of a policy statement.

## FAQ

### Is NIST AI RMF mandatory?

No. NIST says it is intended for voluntary use, though some customers and public-sector buyers use it as their reference for AI risk management.

### Can you be "NIST AI RMF certified"?

No. There is no official certification. You can be assessed against it and share the results, or formalise the same work into ISO/IEC 42001, which is certifiable.

### Is there an official NIST AI RMF to ISO 42001 mapping?

NIST's AI Resource Center lists a crosswalk from the NIST AI RMF to ISO/IEC 42001, contributed by an outside organisation and based on the draft standard. NIST also lists crosswalks to related ISO standards such as ISO/IEC 23894 and ISO/IEC 42005.

### Does ISO 42001 help with the EU AI Act?

It helps you build the governance, risk management and documentation the Act expects, but certification does not by itself make you compliant. See [the EU AI Act for US SaaS companies](/blog/eu-ai-act-for-us-saas-companies/).

Related: [NIST AI RMF explained](/blog/nist-ai-rmf-explained/) and [SOC 2 vs ISO 42001](/blog/soc-2-vs-iso-42001/). See our [AI governance](/ai-governance/) and [ISO 42001](/iso-42001/) services, or [book a free scoping call](/contact/).
