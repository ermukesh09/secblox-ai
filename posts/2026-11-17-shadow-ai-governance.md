---
title: Shadow AI Governance: Find and Control AI Tools
description: Shadow AI governance for SaaS teams: how to find unapproved AI tools, run a shadow AI audit, use CASB and SSO data, and control it without blocking AI.
date: 2026-11-17
tags: AI governance, shadow AI, SOC 2
updated: 2026-12-07
keyword: shadow ai governance
takeaways: Shadow AI is any AI tool or feature staff use with company data without security or IT review, including personal chatbot accounts, browser extensions, meeting bots and AI features inside approved SaaS apps.|You find it by combining CASB or web proxy data, SSO and OAuth grants, browser extension inventories, expense reports and a short staff survey; no single source sees everything.|The most damaging pattern is company data going into personal AI accounts, which you can stop by allowing only company-managed AI accounts for company data.|Govern it with an approved tool list, a fast request path, clear data rules and a few technical guardrails instead of a blanket ban.|Shadow AI controls map to SOC 2 vendor management (CC9), logical access (CC6), monitoring (CC4) and incident response (CC7).
---

**Shadow AI governance means finding the AI tools your staff use with company data without security review, then giving them a safe, approved way to keep using AI.** Shadow AI includes personal chatbot accounts, browser extensions, AI meeting bots and AI features switched on inside SaaS apps you already pay for. A ban rarely works. What works is discovery, a short list of approved tools, a fast request path and a few guardrails that stop company data reaching accounts you don't control.

## What is shadow AI?

Shadow AI is the AI branch of shadow IT: any AI application, model or embedded AI feature used for work without IT or security approval. It is usually well-intentioned. People want to write, summarise and code faster, and the approved route is slow or doesn't exist.

The difference from classic shadow IT is how little it leaves behind. There is often no install, no purchase order and no new vendor. A personal chatbot login in a browser tab, an extension that reads every page, or an "AI assistant" toggle inside a CRM can all move customer data out of your control in seconds.

## Why is shadow AI a real risk?

- **Data leakage**: customer data, source code, contracts and credentials pasted into tools with unknown retention or training terms
- **Personal accounts**: data in an employee's personal AI account sits outside your retention, offboarding and legal hold, and you cannot delete it when they leave
- **Contract breaches**: customer agreements often restrict where their data may be processed and by which sub-processors
- **Audit gaps**: SOC 2 auditors and enterprise buyers now ask how you control AI tool use and want evidence, not just a policy
- **Over-privileged integrations**: AI apps granted broad OAuth access to email, drives or code repositories
- **Unreviewed output**: AI-generated content reaching customers or decisions without a human check

## Where does shadow AI hide?

| Place | Examples | Best discovery source |
|---|---|---|
| Personal AI accounts | Staff signed in to a personal chatbot account for work | CASB or secure web gateway (account/instance detection) |
| Browser extensions | Writing assistants, summarisers, "chat with this page" tools | Device management extension inventory |
| Meeting tools | AI note-takers joining calls automatically | Calendar and meeting platform admin logs |
| SaaS AI features | AI assistants enabled inside CRM, docs, ticketing or design tools | SaaS admin consoles and release notes |
| OAuth-connected apps | AI tools granted access to email, calendars, drives or repositories | Identity provider and workspace OAuth grants |
| Developer tools | AI coding assistants, CLI tools, API keys on personal cards | Repository and IDE policies, expense reports |

## How do you find shadow AI?

No single tool sees everything, so combine sources. Network tools see traffic to AI sites but can miss AI features inside approved apps; identity logs see OAuth grants but not a personal account in a browser tab.

![Shadow AI governance cycle: discover AI use from CASB, SSO and OAuth, device, expense and survey data; assess data and risk; decide to approve, restrict or block; then monitor and repeat quarterly](/assets/blog/shadow-ai-governance-cycle.webp){width=1200 height=900}

1. **Use your CASB or secure web gateway.** Pull the list of AI applications in use, who uses them and how much data is uploaded. Most modern CASBs can tell a company instance of an AI tool from a personal one. That distinction matters most.
2. **Review SSO and OAuth grants** in your identity provider and workspace admin consoles. Look for AI apps with access to mail, files or code.
3. **Check browser extension inventories** through your device management tooling.
4. **Review SaaS admin settings** for AI features that are on by default.
5. **Check expenses and card statements** for AI subscriptions.
6. **Ask people.** A short, blame-free survey ("which AI tools help you work?") often finds more than technical discovery, and tells you which tools to approve first.

## Can a CASB detect shadow AI?

Yes, for a large part of it. A CASB or secure web gateway can see traffic to AI services, classify them, show upload volumes and, in many products, tell personal accounts from company accounts. That makes it the best single source for the riskiest pattern: company data going into personal AI accounts.

What it can miss: AI features embedded inside SaaS apps you already approved, traffic from unmanaged personal devices, and AI tools calling other services through APIs. That's why the identity, SaaS-admin and survey steps above still matter.

## How do you run a shadow AI audit?

A shadow AI audit is a point-in-time review that turns discovery data into decisions. A practical version takes one to two weeks:

- [ ] Pull 30–90 days of CASB or proxy data for AI categories, plus OAuth grants and extension inventories
- [ ] Build one inventory: tool, users, data types involved, personal vs company account, current terms
- [ ] Classify each tool by data sensitivity (public, internal, confidential, customer, regulated)
- [ ] Decide a status for each: **approved**, **approved with restrictions**, **replace with an approved alternative**, or **blocked**
- [ ] Close the highest risks first: personal accounts with company data, over-privileged OAuth apps, unreviewed tools touching customer data
- [ ] Record the results and owners. This becomes evidence for your auditor and the baseline for quarterly reviews

## How do you govern shadow AI without blocking it?

**Approve good tools quickly.** Pick a small set of approved AI tools with company accounts and enterprise data terms: no training on your data, limited retention, SSO. If people have a good approved option, most shadow use disappears.

**Make the request path fast.** A simple form and a decision within days. Review data use, retention, training terms, security assurance and the access the tool needs. Our [AI vendor risk assessment questions](/blog/ai-vendor-risk-assessment-questions/) cover the review. A slow process creates more shadow AI.

**Set clear data rules.** Spell out which data classes can go into which tools, and that credentials, keys and restricted personal data never go into any AI tool. Our [AI acceptable use policy guide](/blog/ai-acceptable-use-policy/) has a ready-made table.

**Put technical guardrails where they matter.**
- Allow company data only into company-managed AI accounts, and block uploads to personal instances
- Restrict OAuth consent so users can't grant AI apps broad access without approval
- Manage browser extensions on company devices
- Turn off AI features in SaaS apps until reviewed
- Apply data loss prevention to the highest-risk data, such as customer records, source code and credentials

**Train and keep reviewing.** Include AI in onboarding and annual awareness training, show people the approved list, and review it quarterly. AI tools change fast.

## In practice

When we ran discovery through a CASB, the finding that mattered most wasn't an obscure tool. It was people using **personal AI accounts with company data**. The fix was not to ban AI. We used that finding to set a rule, enforced in the CASB, that company data can only go to company-managed AI accounts: personal-account logins were blocked for company data while the approved company tools stayed available. That removed the biggest leak without slowing anyone down, and gave us clear evidence for the SOC 2 vendor and access controls.

## How does shadow AI governance map to SOC 2?

| Shadow AI control | SOC 2 area |
|---|---|
| Approved AI tool list and request process | Vendor management (CC9) |
| Company-account-only rule, OAuth and extension restrictions | Logical access (CC6) |
| AI acceptable use policy and training | Control environment, communication (CC1, CC2) |
| Quarterly discovery reviews and shadow AI audit | Monitoring (CC4) |
| AI data incidents in your playbook | Incident response (CC7) |

See [AI governance for SaaS startups](/blog/ai-governance-for-saas-startups/) for the wider program, and [does SOC 2 cover AI and LLM vendors](/blog/does-soc-2-cover-ai-llm-vendors/) for how approved AI providers appear in your report.

## FAQ

### Should we block public AI tools?

Block company data going to personal accounts, and give people an approved company alternative. Blocking everything without an alternative pushes usage onto personal devices where you have no visibility at all.

### How often should we look for shadow AI?

Run a full review at least quarterly, and check OAuth grants, new SaaS AI features and CASB alerts monthly if you can.

### Is shadow AI governance software necessary?

Not to start. Most teams already have the data they need in their CASB or web gateway, identity provider and device management. Dedicated AI governance tooling helps at scale, but the inventory, decisions and owners matter more than the tool.

### Is a policy enough?

No. A policy sets expectations, but you need discovery, an approved tool list and a few technical controls to make it real. Auditors will look for evidence of all three.

Need help getting AI tool usage under control? [Book a free scoping call](/contact/) or see our [AI governance service](/ai-governance/).
