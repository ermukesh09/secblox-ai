---
title: AWS SOC 2 Compliance (2026): What You Must Prove
description: AWS SOC 2 compliance explained: what the AWS report covers, which controls stay yours, the native services that produce evidence, and a readiness checklist.
date: 2026-12-10
updated: 2026-12-10
tags: Cloud security, AWS, SOC 2, cloud compliance
keyword: aws soc 2 compliance
takeaways: AWS has its own SOC 2 report, but it covers AWS's controls, not yours; your company needs its own controls, evidence and audit.|The Spring 2026 AWS SOC reports cover 188 services for the 12 months from April 1, 2025 to March 31, 2026, and you download them from AWS Artifact.|AWS Audit Manager closed to new customers on April 30, 2026, so a startup beginning SOC 2 now should plan around AWS Config, Security Hub CSPM and CloudTrail instead.|CloudTrail event history keeps only 90 days of management events in one Region, so create a trail before your Type 2 window starts.|AWS Config has a managed SOC 2 conformance pack with up to 290 rules, but AWS says these packs neither ensure compliance nor guarantee passing an assessment.
draft: false
---

**AWS SOC 2 compliance means proving that your own controls inside AWS meet the SOC 2 criteria. AWS has a SOC 2 report for its data centres, hardware and managed services, and your auditor can rely on it for that layer. You still have to prove the rest: who has access, how you log, encrypt, change, back up and recover what you run there.** This guide shows where the line sits, which AWS services produce the evidence, and what changed in 2026.

## Is AWS SOC 2 compliant?

Yes, AWS publishes SOC 2 reports on its own controls. Four details matter when an auditor or a customer asks:

- **Categories.** AWS's SOC 2 covers [Security, Availability, Confidentiality and Privacy](https://aws.amazon.com/compliance/soc-faqs/). Processing Integrity isn't on that list, so if your report includes it, the work is yours.
- **Period.** SOC 2 reports come out twice a year, each covering 12 months ending March 31 or September 30. The [Spring 2026 reports](https://aws.amazon.com/blogs/security/spring-2026-soc-1-2-and-3-reports-are-now-available-with-188-services-in-scope/) cover 188 services from April 1, 2025 to March 31, 2026.
- **Services.** Not every service is automatically in scope. Check each one you use on the [services in scope page](https://aws.amazon.com/compliance/services-in-scope/SOC). Amazon EC2, S3, RDS, Lambda, EKS and Cognito are listed, and so is Amazon Bedrock, excluding Bedrock Marketplace. That exception matters if your AI feature uses a Marketplace model.
- **Access.** You download the report from AWS Artifact in your own console and accept its terms. You can't forward it freely: AWS lets you share confidential reports [with your company, regulators and auditors, not with customers](https://docs.aws.amazon.com/artifact/latest/ug/downloading-documents.html). Point customers to the public SOC 3 report instead.

## Does using AWS make your company SOC 2 compliant?

No. AWS's report says nothing about how you configured your account. In SOC 2 terms, AWS is a subservice organization, and cloud providers are usually handled with the [carve-out method](https://soc2auditors.org/insights/soc-2-carve-out-vs-inclusive-method/): your report names AWS and lists the controls you rely on it for, but your auditor doesn't test them.

Carving AWS out doesn't remove your responsibility for it. You are expected to get its report each year, read the opinion and exceptions, check that the period is current, and keep a record that you did. You also pick up complementary user entity controls: things a provider assumes its customers do. AWS's free [SOC 2 compliance guide](https://aws.amazon.com/blogs/security/new-whitepaper-available-aicpa-soc-2-compliance-guide-on-aws), published in July 2025, explains how to handle them and maps each criterion to AWS services.

The same logic applies to model providers, covered in [does SOC 2 cover AI and LLM vendors](/blog/does-soc-2-cover-ai-llm-vendors/).

## Which SOC 2 controls does AWS cover, and which are yours?

The [AWS shared responsibility model](https://aws.amazon.com/en/compliance/shared-responsibility-model/) splits controls three ways: inherited from AWS, shared between you, and yours alone. How much is yours depends on what you run.

| Control area | AWS proves | You prove |
|---|---|---|
| Physical security | Data centre access, hardware, environment | That you reviewed AWS's report |
| Patching | Its own infrastructure and managed platforms | Guest operating systems on EC2, container images, your code and dependencies |
| Identity | That the IAM service works as designed | Who has access, MFA, least privilege, access reviews, leavers removed |
| Network | The underlying network | Security groups, public exposure, private subnets |
| Data protection | That encryption features work | That you turned them on, and who can use the keys |
| Logging | That logging services operate | That logs are on, retained, protected and reviewed |
| Recovery | Resilient Regions and Availability Zones | Backups, restore tests, recovery targets |
| Change management | Changes to AWS services | Changes to your code and infrastructure |

With EC2 you manage the operating system, the software and the firewall rules. With S3 or DynamoDB, AWS runs the platform and you manage data, encryption choices and permissions. Managed services shrink your list, but they never empty it.

![AWS SOC 2 compliance split: AWS proves physical security, hardware and managed platforms; both sides patch and train; you prove access, logging, encryption settings, change approval, restore tests and vendor review](/assets/blog/aws-soc-2-compliance-split.webp){width=1200 height=900}

## Which AWS services help with SOC 2 compliance?

These native services cover most of the technical evidence. The last column is where we'd look first for a gap.

| SOC 2 area | AWS services | Evidence they give you | Common gap |
|---|---|---|---|
| Logical access (CC6) | IAM Identity Center, IAM Access Analyzer, KMS | User and role lists, external access findings, key policies | Old IAM users with long-lived keys |
| Monitoring (CC7) | CloudTrail, GuardDuty, Security Hub CSPM, CloudWatch | Activity logs, threat findings, alarms | Findings nobody triages |
| Vulnerabilities (CC7.1) | Amazon Inspector, ECR image scanning | Scan results and fix dates | Scans on, no fix deadline |
| Change management (CC8) | AWS Config, CloudFormation, your Git platform | Configuration timeline, approved pull requests | Console changes that skip review |
| Availability (A1) | AWS Backup, Multi-AZ, cross-Region copies | Backup reports, restore test results | Backups that were never restored |

Two limits are easy to miss:

**CloudTrail's default history is too short.** [Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) holds the past 90 days of management events, one account and one Region at a time. [Type 2 windows usually run from three to twelve months](https://cloudsecurityalliance.org/articles/what-should-the-scope-period-be-for-my-soc-2-type-2-report), so an auditor can ask for records you no longer have. Create a trail, ideally for the whole organization, that writes to a protected S3 bucket.

**Security Hub CSPM has no SOC 2 standard.** Its [list of standards](https://docs.aws.amazon.com/securityhub/latest/userguide/standards-reference.html) includes AWS Foundational Security Best Practices, the CIS AWS Foundations Benchmark, NIST SP 800-53 and PCI DSS, but not SOC 2. The findings are still useful evidence; you just have to map them yourself.

## Can you still use AWS Audit Manager for SOC 2?

Only if you already had it. AWS moved Audit Manager to maintenance mode, and [since April 30, 2026 it can't be set up in new accounts](https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html). Existing customers can keep creating assessments where it is already enabled, but can't extend it to more Regions. Some published AWS SOC 2 guides still tell startups to begin there.

AWS points people to AWS Config conformance packs. There is now a [managed SOC 2 conformance pack](https://docs.aws.amazon.com/config/latest/developerguide/managed-cpack-soc-2-2023.html) that maps up to 290 Config rules to the Trust Services Criteria. For example, the rule that checks backup frequency and retention maps to A1.2, and the rule that checks HTTP to HTTPS redirection on load balancers maps to CC6.7.

Use it as a continuous check, not a verdict. AWS says Config packs aren't a direct replacement for Audit Manager frameworks, and that its packs [don't ensure compliance or guarantee you'll pass an assessment](https://docs.aws.amazon.com/config/latest/developerguide/conformancepack-sample-templates.html). [Config is billed by usage](https://aws.amazon.com/config/pricing/), including each conformance pack evaluation, so review which rules you need before switching on all of them.

## How do you get AWS ready for a SOC 2 audit?

Work in this order. The early items take the longest to build a history, so they go first.

- [ ] List every AWS account and Region, and mark which hold production or customer data
- [ ] Create an organization-wide CloudTrail trail with log file validation, stored in a separate locked-down account
- [ ] Protect root users with MFA, remove their access keys, and move people to single sign-on with MFA
- [ ] Replace long-lived access keys in pipelines with short-lived roles
- [ ] Turn on GuardDuty, Security Hub CSPM and AWS Config in every account and Region you use, and name an owner for findings
- [ ] Block public access to S3 at account level and check for public snapshots and databases
- [ ] Confirm encryption at rest and in transit, and list who can administer keys
- [ ] Require a reviewed pull request for every infrastructure and application change
- [ ] Schedule backups, then restore one and record how long it took
- [ ] Run the first access review and save the result
- [ ] Download the AWS SOC 2 report, review it, and file your notes

For the deeper technical review, use our [AWS security assessment checklist](/blog/aws-security-assessment/). Not sure about the non-AWS half, such as policies, HR and vendors? The free [SOC 2 readiness checklist](/soc-2-readiness-checklist/) scores it in 15 questions.

## What AWS evidence will a SOC 2 auditor ask for?

A Type 1 report looks at whether controls are designed properly on one date. A Type 2 looks at whether they worked over a period, so the auditor picks samples from across it. Expect requests like these:

1. The full list of users and roles with production access, and proof the list is complete.
2. Access review records, plus tickets for a sample of joiners and leavers.
3. A sample of production changes with the approval and the deployment record.
4. Proof that logging was on for the whole period, not only on the day you exported it.
5. A sample of security alerts and what someone did about each one.
6. Backup configuration and the latest restore test.
7. Your review of the AWS SOC 2 report.

Dates matter as much as settings. A screenshot taken in the last week shows how things look now. A Config timeline, a closed ticket or a dated review shows the control was running. [Continuous SOC 2 compliance](/blog/continuous-soc-2-compliance/) explains how to make that a monthly habit.

## In practice

Most of our SOC 2 work is for SaaS companies on AWS, from readiness to the report and the yearly renewals after it, and we make the changes in the account rather than only listing them. One control we run end to end is recovery. Each year we run BCP/DR tests for SOC 2 clients: we copy backups to another AWS Region, restore them there, measure the result against the agreed RTO and RPO, and give the auditor an evidence appendix.

The pattern we see is that teams underestimate two things: the system description, and the evidence gaps that open up across the observation window. Neither is fixed by a tool switched on the month before the audit. The upside is that this work can also pay back. On client AWS environments we have cut costs while improving security.

## FAQ

### Is AWS SOC 2 Type 2 certified?

AWS has SOC 2 reports covering 12-month periods, available through AWS Artifact. SOC 2 is an attestation report rather than a certification, so "has a SOC 2 report" is the accurate wording, for AWS and for you.

### Can I share the AWS SOC 2 report with my customers?

No. AWS permits sharing confidential Artifact documents within your company and with your regulators and auditors, not with customers. Send customers the public AWS SOC 3 report, and your own SOC 2 report under NDA.

### What if AWS's SOC 2 report doesn't cover my whole audit period?

Use the AWS continued operations letter. AWS updates it monthly in Artifact, and it covers the gap between the last SOC report and the letter's date. Your auditor can tell you what they need for your period.

### Is Amazon Bedrock covered by the AWS SOC 2 report?

Yes. Amazon Bedrock is on the AWS services in scope list, excluding Amazon Bedrock Marketplace. Your prompts, access rules, logging and data handling around it are still your controls to prove.

### Do I need a compliance platform to pass SOC 2 on AWS?

No. SOC 2 doesn't require any particular tool. Native AWS services, a ticketing system and a disciplined evidence folder can be enough for a small team. Our comparison of a [SOC 2 consultant and a compliance platform](/blog/soc-2-consultant-vs-compliance-platform/) covers when each makes sense.

Want someone to find and fix the gaps with you? A Secblox [cloud security assessment](/services/cloud-security-assessment/) maps your AWS findings to SOC 2, and our [SOC 2 compliance service](/soc-2-compliance/) takes you through readiness and the audit, which a licensed CPA firm performs. [Book a free scoping call](/contact/).
