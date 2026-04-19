# BIE — Pricing Page Copy + Comparison Matrix
### Phase 0 Deliverable
**Purpose:** Marketing copy for the BIE pricing page. Customer-facing, not engineering-facing.
**Authored:** 2026-04-17

---

## 1. Hero copy (top of pricing page)

### Headline
**Insider risk you can defend in court.**

### Subhead
Every score has a citation chain. NLRA §7 and protected-absence carve-outs are enforced at the data layer. NYC Local Law 144 audit pack ships in the box. The scoring rubric is open-source.

### CTA buttons
- **[ Start a pilot ]** (primary) — links to design-partner intake form
- **[ See the rubric ]** (secondary) — links to `bie-ontology` GitHub repo

---

## 2. Three-tier pricing block

### Foundation — $15 / employee / month

> The auditable insider risk baseline.

For tech and SaaS organizations with 500–5,000 employees who need real insider risk coverage without the legal exposure of black-box tools.

**Includes:**
- Full behavioral scoring engine (Two Pyramids + FBI pathway + temporal velocity)
- Audit ledger with hash-chained tamper-evidence
- Standard signal sources: M365, Google Workspace, Slack
- Multi-tenant SaaS deployment
- SOC 2 Type II report
- Email support, 24-hour response
- Quarterly product updates
- US-only deployment

**[ Start a pilot ]**

---

### Compliance — $25 / employee / month
**Most popular**

> Audit-ready out of the box.

For organizations that need to defend their insider risk program to regulators, plaintiffs, and their own board.

**Everything in Foundation, plus:**
- Quarterly disparate-impact dashboard (auto-generated, retained for litigation discovery)
- NYC Local Law 144 audit pack (annual independent bias audit included)
- US jurisdictional matrix (federal + 50 states)
- Mandatory analyst rationale enforcement
- Full customer-side audit log access
- Per-tenant database isolation
- 24/7 SLA support, 1-hour response on critical
- Up to 25,000 employees

**[ Start a pilot ]**

---

### Enterprise — Custom (starts at $40 / employee / month)

> Built for your security, your encryption, your jurisdiction.

For F500 organizations and regulated industries that require dedicated infrastructure, customer-managed encryption, and white-glove integration.

**Everything in Compliance, plus:**
- Bring-your-own-key (BYOK) encryption — AWS KMS, Azure Key Vault, GCP KMS
- Single-tenant deployment option
- Custom jurisdictional matrix overrides
- Dedicated customer success engineer
- Quarterly executive briefings
- Beta access to new modules and signal packs
- Unlimited employees

**[ Talk to founder ]**

---

## 3. Add-on signal packs

| Add-on | Price | Available |
|---|---|---|
| Source code repository signals (GitHub, GitLab, Bitbucket Enterprise) | +$3 / employee / mo | Now |
| EU data residency | +$5 / employee / mo | Year 2 |
| Financial services compliance pack (FINRA / SEC) | +$10 / employee / mo | Year 2 |
| Healthcare HIPAA pack | +$10 / employee / mo | Year 3 |

---

## 4. Pilot / Design Partner Program

> Free for six months. We learn your environment. You shape the product.

We're selecting a small number of design partners in the tech/SaaS sector for our pilot program. Design partners get:

- **Six months free.** Full Compliance-tier deployment, no fees.
- **50% off your first paid year** after the pilot.
- **Direct access to product engineering** — your feature requests get prioritized.
- **Co-marketing if desired** — case study, joint content, conference appearances.

What we ask in return:
- Bi-weekly product feedback sessions (60 min each)
- Permission to publish a case study at month 6 (subject to your review)
- Permission to use your logo on our marketing site
- Reasonable cooperation with security review and DPA execution

**[ Apply for a pilot slot ]**

---

## 5. Comparison matrix (vs incumbents)

> The honest comparison. We've tried not to put a thumb on the scale.

| Capability | BIE | Microsoft Purview Insider Risk | DTEX InTERCEPT | Proofpoint Insider Threat | Forcepoint Insider Threat | Securonix UEBA | Code42 Incydr |
|---|---|---|---|---|---|---|---|
| **Explainability** — every score has a citation chain | ✅ | ❌ | Partial | ❌ | ❌ | ❌ | ❌ |
| **Open scoring rubric** | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **NLRA §7 carve-out** at data layer | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | N/A |
| **Protected-absence carve-out** (FMLA/ADA/etc.) | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | N/A |
| **NYC Local Law 144 audit pack** built in | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Quarterly disparate-impact dashboard** | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Temporal velocity scoring** (acceleration, not just state) | ✅ | ❌ | Partial | ❌ | ❌ | Partial | ❌ |
| **Multi-source signal ingestion** | ✅ | M365 only | ✅ | ✅ | ✅ | ✅ | File-only |
| **Privacy-first metadata-only** (no screen recording) | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ |
| **BYOK encryption** | ✅ Enterprise | ✅ | ✅ | ✅ | ✅ | ✅ | Partial |
| **Standalone deployment** (no SIEM dependency) | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |
| **SOC 2 Type II** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Starting price** | $15/user/mo | $0 (in E5) or $12 add-on | ~$5–10/user/mo | $5–15/user/mo | $10–20/user/mo | $5–20/user/mo | $8–15/user/mo |

Pricing for incumbents reflects publicly-reported ranges and RFP data; treat as ±30%. Confirmed pricing requires direct vendor quote.

---

## 6. Why we cost more than Microsoft Purview

Honest answer: because we're not bundled into a $57/user/month productivity license you've already bought.

What you get for the difference:

- **Defensibility.** Purview's scoring is opaque. When HR has to defend a termination based on Purview output, the answer is "Microsoft says so." That's the legal liability we built BIE to remove.
- **Multi-source signal.** Purview only sees M365. If your engineers live in Slack and GitHub, Purview is blind to half their workday.
- **No vendor-monitor conflict.** Microsoft built the platform you're being monitored on. We didn't. Conflict-of-interest matters when you're being assessed by a tool whose vendor controls your stack.
- **Audit pack in the box.** Purview's bias audit is a consulting engagement. Ours is a feature.

If Purview works for you, use Purview. We're built for the customers it doesn't serve.

---

## 7. FAQ

**Q: Is the rubric really open-source?**
Yes. github.com/AreteDriver/bie-ontology, Apache 2.0. Read the scoring engine. Run the tests. Submit a PR.

**Q: What stays proprietary?**
Multi-tenancy, BYOK, customer integrations, audit ledger implementation, dashboards, the validation corpus, and the operational tooling that runs the SaaS. The rubric stays open because the rubric is what should be inspectable.

**Q: Do you replace Purview / DTEX / Code42?**
We replace the *insider risk scoring* layer. We don't replace DLP, EDR, SIEM, or SOAR — those are signal sources for us. Several of our customers run BIE alongside an existing tool during the migration window.

**Q: How long does deployment take?**
Standard deployment: 4–6 weeks for Foundation, 6–10 weeks for Compliance. Enterprise BYOK deployments: 8–12 weeks. We don't sell hosted-by-Friday deployments — the carve-out tuning to your specific employee population is real work.

**Q: Do you take pilot customers outside tech/SaaS?**
Not in 2026. We're building depth in tech/SaaS first. Financial services in 2027, healthcare in 2028. If you're outside those verticals, get on our notify list — we'll reach out when we open.

**Q: Do you support EU customers?**
Not yet. EU launch is planned for 2027. If you have EU employees today, we can deploy for your US workforce only and exclude EU employees at the ingestion layer.

**Q: Is your scoring published?**
Yes. The full rubric, the confidence-factor decomposition, the carve-out logic, and the test suite are in the open-source repo. The validation corpus and weight calibration data are available to customers under NDA.

**Q: What happens if you go out of business?**
Standard SaaS escrow: source code (including the proprietary parts) is held by a third party. Customers receive escrow access in case of vendor failure. Detailed in the Master Services Agreement.

---

## 8. Trust signals (page footer)

- Open-source rubric: **github.com/AreteDriver/bie-ontology**
- SOC 2 Type II: report available on request
- DPA template: available on request
- Architecture documentation: available under NDA
- Annual third-party bias audit: published summary on the trust page

---

## 9. Sales-page voice notes (internal)

For copywriters and PMs editing this page later:

- **Don't** use the words "AI-powered," "predictive," "pre-crime," "Minority Report," "surveillance," "monitoring." Each loses customers, regulators, or both.
- **Do** use "explainable," "defensible," "auditable," "carve-out," "civil liberties as architecture," "rubric."
- **Do** name competitors directly. The customers buying BIE have already evaluated incumbents — pretending they don't exist signals weakness.
- **Don't** soften the price. $15 / $25 / $40+ is a premium positioning. We chose it deliberately.
- **Don't** add a "Free trial" tier. The pilot program IS the trial. Free trials at scale create incident risk and dilute the case-study pipeline.
- **Don't** add a self-serve checkout. This product requires DPA + security review + integration scoping. Self-serve is incompatible with the regime.
- **Do** keep the FAQ honest, including "Why we cost more than Purview." Customers respect honesty about pricing more than they respect handwaving.

---

*Pricing copy authored: 2026-04-17.*
*Review before publishing: legal (disclaimers, comparison claims), CRO (conversion testing), brand (voice consistency).*
*Owner: ARETE / AreteDriver*
