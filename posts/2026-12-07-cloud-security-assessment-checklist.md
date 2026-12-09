---
title: Cloud Security Assessment Checklist (2026)
description: A cloud security assessment checklist for SaaS teams on AWS, Azure or Google Cloud: identity, logging, data, network, workloads, backups and SOC 2 evidence.
date: 2026-12-07
updated: 2026-12-07
tags: Cloud security, cloud security assessment, SOC 2, AWS
keyword: cloud security assessment checklist
takeaways: A cloud security assessment checklist should cover eight areas: accounts and governance, identity, logging, data protection, network exposure, workloads, backups and recovery, and incident readiness.|Start with each provider's free benchmarks: CIS publishes Foundations Benchmarks for AWS, Azure and Google Cloud at no cost, and the native posture tools check many of the same controls.|Automated scans find misconfigurations; a human review decides which ones are real risk for your product and fixes them in order.|Every finding should map to a SOC 2 control, so the assessment doubles as audit evidence.|A Secblox cloud security assessment starts from $1,500, depending on scope.
draft: false
---

**A cloud security assessment checklist covers eight areas: account structure and governance, identity and access, logging and monitoring, data protection, network exposure, workloads, backups and recovery, and incident readiness. Run the native benchmark checks for your provider (AWS, Azure or Google Cloud), have a person review and rank what they find, and map every finding to a SOC 2 control so the work also becomes audit evidence.** The checklist below is the one we work through on SaaS environments, written so your team can use it on its own first.

## What is a cloud security assessment?

A cloud security assessment is a structured review of how your cloud accounts are configured and run: who can access what, what is exposed to the internet, whether data is encrypted and backed up, and whether you would notice and recover from an incident. It is different from a penetration test, which tries to exploit weaknesses, and from a one-off scan, which lists misconfigurations without judging which matter.

Under the shared responsibility model your provider secures the underlying infrastructure, and you secure everything you configure on top of it: identities, network rules, storage settings, keys and workloads. That second half is what the assessment checks. For an AWS-only deep dive, see our [AWS security assessment checklist and process](/blog/aws-security-assessment/).

## What should a cloud security assessment checklist cover?

These are the checks that matter most for a SaaS company. The native service names differ by provider, but the questions are the same.

| Area | What to check | AWS | Azure | Google Cloud |
|---|---|---|---|---|
| Accounts and governance | Production separated from dev and test; org-level guardrails; no forgotten accounts or projects | AWS Organizations, SCPs | Management groups, Azure Policy | Resource hierarchy, Organization Policy |
| Identity and access | SSO for people; MFA everywhere; no long-lived keys for humans; least-privilege roles; root or global admins locked down | IAM, IAM Identity Center | Entra ID, RBAC | Cloud IAM |
| Logging and monitoring | Audit logs on in every account and region, stored centrally, protected from deletion, with alerts on risky events | CloudTrail, GuardDuty | Activity log, Microsoft Defender for Cloud | Cloud Audit Logs, Security Command Center |
| Data protection | Encryption at rest and in transit; key management with rotation; no public storage buckets; secrets out of code | KMS, S3 Block Public Access | Key Vault, storage settings | Cloud KMS, bucket policies |
| Network exposure | No databases or admin ports open to the internet; security groups and firewall rules reviewed; WAF on public apps | Security groups, AWS WAF | NSGs, Azure WAF | VPC firewall rules, Cloud Armor |
| Workloads | Patched images; container and VM vulnerability scanning; no secrets in environment variables; minimal runtime permissions | Inspector, ECR scanning | Defender for Cloud | Artifact Analysis |
| Backups and recovery | Backups automated, copied to another region, restore tested against your RTO and RPO | AWS Backup | Azure Backup | Backup and DR |
| Incident readiness | Runbook for cloud incidents; who gets paged; how to isolate an account or key | Incident runbook | Incident runbook | Incident runbook |

A short printable version for your next review:

- [ ] Production runs in its own account, subscription or project
- [ ] Every human signs in through SSO with MFA; no shared admin users
- [ ] No access keys older than your rotation policy; unused keys deleted
- [ ] Root or global admin accounts have MFA and are not used day to day
- [ ] Audit logging is on everywhere and logs can't be deleted by the people they record
- [ ] Alerts exist for root or admin sign-in, disabled logging and public exposure
- [ ] Storage is private by default and encryption is on
- [ ] Databases and admin ports are not reachable from the internet
- [ ] Container images and VMs are scanned and patched on a schedule
- [ ] Backups are copied to another region and a restore was tested this year
- [ ] There is a written plan for a leaked key or compromised account

## How do you run a cloud security assessment step by step?

![Cloud security assessment checklist process: scope accounts, run native benchmark checks, review findings by hand, fix in risk order, then map results to SOC 2 evidence and repeat](/assets/blog/cloud-security-assessment-checklist-flow.webp){width=1200 height=900}

1. **Scope.** List every account, subscription or project, and mark which ones hold production or customer data. Forgotten test accounts with old keys are a classic finding.
2. **Run the benchmark checks.** Turn on your provider's posture tooling and the relevant benchmark (details in the next section). This gives you a long, noisy list.
3. **Review by hand.** Decide which findings are real risk for your product. A public bucket that serves your marketing images is fine; one holding exports is not. Look at things scanners miss: who really has admin, how deploy pipelines authenticate, and how secrets move.
4. **Fix in risk order.** Identity and internet exposure first, then logging, then data protection, then the rest. Assign an owner and a date to each fix.
5. **Record evidence and repeat.** Keep screenshots, exports and tickets, map them to your controls, and re-run the checks on a schedule so drift is caught early.

## Which native tools can automate the checks?

Start with what your provider gives you before buying anything:

- **AWS:** Security Hub CSPM runs standards such as the AWS Foundational Security Best Practices and the CIS AWS Foundations Benchmark against your accounts ([AWS standards reference](https://docs.aws.amazon.com/securityhub/latest/userguide/standards-available.html)).
- **Azure:** Microsoft Defender for Cloud starts assessing resources against the Microsoft cloud security benchmark as soon as it is enabled, and the benchmark includes guidance for AWS and Google Cloud too ([Microsoft Learn](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance)).
- **Google Cloud:** Security Command Center scans for common misconfigurations, with detectors mapped to the CIS Google Cloud Foundations Benchmark. Which feature runs these checks depends on your service tier: on newer activations Google points to Compliance Manager instead of Security Health Analytics ([Google Cloud docs](https://docs.cloud.google.com/security-command-center/docs/concepts-security-health-analytics)).

The Center for Internet Security publishes Foundations Benchmarks for AWS, Azure and Google Cloud (and other providers) as free PDF downloads ([CIS](https://www.cisecurity.org/insights/blog/foundational-cloud-security-with-cis-benchmarks)), which makes them a good neutral baseline. For a side-by-side of the free and paid options, see our guide to [cloud security assessment tools](/blog/cloud-security-assessment-tools/). When native tooling stops being enough, usually with several clouds or many accounts, our guide to [cloud security posture management for startups](/blog/cloud-security-posture-management/) covers when a dedicated platform earns its cost.

## How often should you assess your cloud?

Run a full assessment at least once a year and after major changes: a new region, a new cloud provider, a large re-architecture or an acquisition. Keep the automated checks running continuously in between, and review new high-severity findings weekly. If you are working toward SOC 2, time the first full assessment before your audit or observation window starts, so fixes are in place while the auditor is looking. Our [cloud security compliance guide](/blog/cloud-security-compliance/) shows how these reviews fit into a wider compliance program.

## How does the checklist map to SOC 2?

Most of the checklist lines up with the SOC 2 Security criteria. Identity checks support logical access controls, logging and alerting support system monitoring, the backup restore test supports availability and recovery, and change and patching checks support change management. When each finding has a ticket and each fix has evidence, the assessment is already half of what your auditor will ask for. For the architecture side, such as account structure and network design, see [cloud security architecture for SaaS startups](/blog/cloud-security-architecture/).

## What does a cloud security assessment cost?

A Secblox cloud security assessment starts **from $1,500**, depending on scope: the number of accounts or subscriptions, which providers you use and whether you want hands-on remediation help. It covers AWS, Azure or Google Cloud and produces a ranked findings list mapped to SOC 2. If you also need a penetration test, it is included when you work with Secblox; standalone tests start from $1,000 depending on scope. See our [cloud security assessment service](/services/cloud-security-assessment/) for what's in it, and our [cloud security assessment cost guide](/blog/cloud-security-assessment-cost/) for published market ranges and what drives a quote.

## In practice

We work across AWS, Azure and Google Cloud, and do the implementation work, not just the report. On client AWS environments we have improved security and cut cloud cost in the same pass, because the review that finds over-permissioned roles and exposed resources also finds idle and oversized ones. For SOC 2 clients we run annual business continuity and disaster recovery tests: we copy backups to another AWS region, restore them there, measure the result against the agreed RTO and RPO, and hand the auditor an evidence appendix. That restore test is the checklist item teams most often tick without ever having done it.

## FAQ

### What is included in a cloud security assessment checklist?

Accounts and governance, identity and access, logging and monitoring, data protection, network exposure, workloads, backups and recovery, and incident readiness, with each item checked in every account, subscription or project that holds production or customer data.

### Is a cloud security assessment the same as a penetration test?

No. An assessment reviews configuration and controls across your cloud; a penetration test actively tries to exploit weaknesses in your app, APIs and cloud. Most SaaS companies preparing for SOC 2 need both.

### Can we use the CIS Benchmarks on our own?

Yes. CIS publishes the Foundations Benchmarks for AWS, Azure and Google Cloud free of charge, and the native posture tools on each cloud can check many of the controls automatically. The hard part is deciding which findings matter and fixing them in order.

### How long does a cloud security assessment take?

It depends on the number of accounts and providers in scope. A single-cloud startup environment is a much smaller job than several clouds with dozens of accounts, which is why the price is set by scope.

Want a second pair of eyes on your cloud? [Book a free scoping call](/contact/) and we'll agree the scope and send a fixed quote.
