---
title: AWS Security Assessment: 2026 Checklist & Process
description: AWS security assessment explained: a 10-area AWS security checklist, the 7-step process, native AWS tools, pen testing rules and how findings map to SOC 2.
date: 2026-11-21
updated: 2026-12-09
tags: AWS, cloud security, SOC 2
keyword: aws security assessment
takeaways: An AWS security assessment reviews how your AWS accounts are configured, accessed, monitored and recovered, and ends in a prioritised list of fixes with owners.|A good AWS security checklist covers ten areas, from account structure and root user protection to logging, threat detection, backups and incident response.|AWS-native tools such as Security Hub CSPM, IAM Access Analyzer, GuardDuty, AWS Config and Amazon Inspector automate much of the baseline; expert review decides what actually matters.|For SaaS companies, an AWS security assessment doubles as SOC 2 preparation, because the same controls become audit evidence.
draft: false
---

**An AWS security assessment is a structured review of how your AWS environment is configured, accessed, monitored and recovered, ending in a prioritised list of fixes.** It covers identity and access, logging, threat detection, network exposure, data protection, vulnerabilities, backups and incident response across every account and region you use. It combines automated checks with expert review and, where needed, penetration testing. For SaaS companies it also doubles as SOC 2 preparation, because the same controls become audit evidence.

## What is an AWS security assessment?

An AWS security assessment checks your side of the shared responsibility model. AWS secures the underlying cloud; you secure how you use it — your accounts, identities, configurations, networks and data. That customer side is what the assessment examines.

The assessment combines two things. Automated checks compare your configuration with established baselines such as the AWS Foundational Security Best Practices standard and the CIS AWS Foundations Benchmark. Expert review covers what tools can't judge: whether a role's permissions match what the workload really needs, whether the architecture keeps production data isolated, and whether your recovery plan would actually work.

It's sometimes called an **AWS security audit** or **AWS security risk assessment**. The difference is mostly emphasis: an audit checks against a defined standard and reports pass or fail, while an assessment also ranks risk and recommends fixes. A useful engagement does both.

## Why do SaaS companies need an AWS security assessment?

- **Enterprise security questionnaires** ask detailed questions about your AWS controls — MFA, logging, encryption, backups, incident response. An assessment gives you tested answers.
- **SOC 2 and ISO 27001** auditors test the same controls: access, logging, change management, backups and monitoring.
- **Configuration drift**: environments built quickly by small teams accumulate old access keys, broad permissions, unused resources and public endpoints.
- **Prioritisation**: posture tools can produce hundreds of findings. An assessment tells you which few to fix first.

## What does an AWS security checklist cover?

This is the checklist we work through, aligned with AWS's own IAM and CloudTrail best-practice guidance:

| Area | What gets reviewed |
|---|---|
| 1. Account structure | AWS Organizations, separate production and non-production accounts, service control policies as guardrails, unused regions blocked or monitored |
| 2. Root user | MFA on the root user, no root access keys, root credentials centralised or removed from member accounts |
| 3. Human identity | Federation through IAM Identity Center or your identity provider with temporary credentials; phishing-resistant MFA where possible |
| 4. Permissions | Least privilege, unused users, roles and access keys, public and cross-account access found by IAM Access Analyzer |
| 5. Logging | A multi-Region (ideally organisation) CloudTrail trail, log file integrity validation, logs in a dedicated log-archive account; AWS Config recording |
| 6. Threat detection | GuardDuty across accounts and regions; alerts routed to a person who acts on them |
| 7. Network exposure | Security groups open to the internet, public IPs, default VPC use, administrative ports, Session Manager instead of SSH bastions |
| 8. Data protection | Encryption at rest with KMS, TLS in transit, S3 Block Public Access, secrets in Secrets Manager rather than code |
| 9. Vulnerabilities and backups | Scanning of EC2 instances, container images and Lambda functions (for example with Amazon Inspector); automated backups with cross-region or cross-account copies and a tested restore |
| 10. Incident response | A written plan, tested runbooks, and investigation access ready before you need it |

![AWS security assessment in seven steps: scope, read-only access, automated baseline, expert review, optional pen test, risk-ranked report and re-test, covering ten assessment areas](/assets/blog/aws-security-assessment-process.webp){width=1200 height=900}

Running more than one cloud? Our [cloud security assessment checklist](/blog/cloud-security-assessment-checklist/) covers the same areas across AWS, Azure and Google Cloud.

## How does the AWS security assessment process work?

1. **Scope** — accounts, regions, workloads and the standard you want to measure against (for example SOC 2 or the CIS AWS Foundations Benchmark).
2. **Read-only access** — a dedicated, read-only, time-limited IAM role for the assessor. No long-lived keys.
3. **Automated baseline** — posture checks across all accounts and regions, not just the main one.
4. **Expert review** — IAM policies, architecture, data flows, logging design and recovery plans.
5. **Optional penetration test** — of your application, APIs and exposed infrastructure.
6. **Report** — findings ranked by risk, each with a clear fix, an owner and the evidence it will produce.
7. **Re-test** — confirm the critical and high findings are fixed.

## Which AWS tools help with an AWS security assessment?

AWS's native tooling is strong and usually the cheapest place to start:

- **AWS Security Hub CSPM** — [cloud security posture management](/blog/cloud-security-posture-management/) that runs automated checks against standards including AWS Foundational Security Best Practices, the CIS AWS Foundations Benchmark, PCI DSS and NIST. It also gives each standard a **security score**: the percentage of enabled controls that passed. A useful trend line, not a verdict.
- **AWS Security Hub** — since December 2025, AWS also offers a unified Security Hub that correlates signals from GuardDuty, Inspector, Security Hub CSPM and other services to help prioritise risk.
- **IAM Access Analyzer** — finds resources shared outside your account or organisation, flags unused access, validates policies and can generate least-privilege policies from CloudTrail activity.
- **Amazon GuardDuty** — threat detection that analyses CloudTrail management events, VPC flow logs and DNS logs as soon as it's enabled.
- **AWS Config** — records resource configurations and changes over time and evaluates them against rules and conformance packs.
- **Amazon Inspector** — vulnerability scanning for EC2 instances, container images in ECR and Lambda functions.

For maturity rather than findings, the publicly available **AWS Security Maturity Model** groups recommended actions into phases — Quick Wins, Foundational, Efficient and Optimized — which is a handy way to plan what comes after the assessment.

Tools find misconfigurations. They don't decide whether a permission is actually needed, whether your recovery plan works, or which finding matters most for your business — that's the expert part. Our guide to [cloud security assessment tools](/blog/cloud-security-assessment-tools/) compares the native options on AWS, Azure and Google Cloud.

## Can you do AWS security testing and penetration testing?

Yes, within AWS's rules. Under the [AWS penetration testing policy](https://aws.amazon.com/security/penetration-testing/), customers can test their own resources on a list of permitted services — including EC2, RDS and Aurora, CloudFront, API Gateway, Lambda, ECS and Fargate — without prior approval. Testing other services needs AWS's agreement. Denial-of-service testing, flooding, DNS zone walking and subdomain takeover attempts are prohibited, command-and-control testing and other simulated events need prior approval, and DDoS simulations follow a separate policy. Confirm scope against the current policy before starting. See our [penetration testing service](/services/penetration-testing/).

## What should AWS security assessment services include?

If you're comparing AWS security assessment services, ask each provider for:

- [ ] Coverage of **every** account and region, not a sample
- [ ] Read-only, time-limited access with no long-lived keys
- [ ] Manual review of IAM and architecture, not only a tool export
- [ ] Findings ranked by business risk, with fixes and owners
- [ ] A mapping of findings to SOC 2 or ISO 27001 if an audit is coming
- [ ] Hands-on help with remediation and a re-test included

The last point matters most. A report nobody acts on doesn't change your risk.

## How does an AWS security assessment help with SOC 2?

Most SOC 2 security criteria for a cloud-native company are implemented in AWS: logical access, change management, monitoring, encryption, backups and incident response. Fixing assessment findings closes the same gaps an auditor would find, and the AWS-native tools can produce continuous evidence. Our [AWS SOC 2 compliance guide](/blog/aws-soc-2-compliance/) shows which controls AWS covers and which you must prove. If SOC 2 is on your roadmap, run the assessment early — see [what a SOC 2 readiness assessment covers](/blog/soc-2-readiness-assessment/) and how to keep controls running with [continuous SOC 2 compliance](/blog/continuous-soc-2-compliance/).

## In practice

I've spent more than 15 years in security, and most of our SOC 2 work is for SaaS companies running on AWS, so an AWS assessment is rarely a standalone report for us — we implement the fixes as well as find them. Backup and recovery gets a real test: each year we run BCP/DR exercises for SOC 2 clients that copy backups to another AWS region and restore them there, measure the result against the agreed RTO and RPO, and package the evidence as an appendix for the auditor. We work across AWS, Azure and Google Cloud, and on client AWS environments we've delivered cost savings while improving security, so the assessment work can help pay for itself.

## FAQ

### How much does an AWS security assessment cost?

It depends on the number of accounts, regions and workloads, and whether a penetration test is included. A Secblox cloud security assessment starts from $1,500, and pen testing is included when you work with us on SOC 2. Our [cloud security assessment cost guide](/blog/cloud-security-assessment-cost/) shows published market ranges and what drives a quote.

### How long does an AWS security assessment take?

It depends mainly on how many accounts and regions are in scope and whether a penetration test is added. A single-account startup environment is far quicker to review than a large multi-account organisation; we agree a timeline at scoping.

### What access does the assessor need?

Read-only access through a dedicated IAM role, limited in time and removed afterwards. No write access or long-lived keys are needed for the review itself.

### Is an AWS security assessment the same as a SOC 2 audit?

No. The assessment finds and prioritises security gaps in AWS. A SOC 2 audit is performed by a licensed CPA firm and reports on whether your controls were designed and operated effectively. Fixing assessment findings is good preparation for that audit.

### Is there a free AWS security assessment tool?

AWS's own services are the natural starting point: Security Hub CSPM, IAM Access Analyzer, GuardDuty, AWS Config and Inspector are built in and billed by usage, and the AWS Security Maturity Model is publicly available. They automate the baseline but don't replace expert review.

### How often should we assess our AWS security?

Run automated checks continuously, and a full expert assessment at least annually — and after major architecture changes, new regions or before a SOC 2 audit.

Related: [cloud security architecture for SaaS startups](/blog/cloud-security-architecture/), [cloud security compliance for SaaS](/blog/cloud-security-compliance/) and [how long SOC 2 takes](/blog/how-long-does-soc-2-take/). See our [cloud security assessment service](/services/cloud-security-assessment/) or [book a free scoping call](/contact/).
