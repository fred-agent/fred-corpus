# Cybersecurity, Engineering and Customer Commitments

**Document:** ORG-05 | **Version:** 1.0 | **Effective:** 22 January 2027
**Audience:** all colleagues | **Content steward:** Marta Silva
**Classification:** internal, organization-wide. Sanitized fictional operating model.

## One finding, several decisions

A weakness matters when it affects something Acme uses or supplies. Cybersecurity follows
advisories, checks applicability and coordinates treatment. Software Development investigates
product changes and prepares verified corrections. Operations applies deployed-service changes.
Bid needs accurate statements about the service it proposes. Each group has a different
decision, but all should refer to the same assessed scope.

Software Development is described without creating another Fred team. Elena is the engineering
liaison, not the sole developer of an imagined company. Marta coordinates security. Léa
coordinates the bid response. Alice publishes common material; workspace administration is
not operational risk authority.

## From advisory to closure

1. **Register and qualify.** Record source, observation date, component and affected versions.
   Compare with the service inventory. Unknown applicability stays unknown until assessed.
2. **Assess exposure.** Consider severity, exposure, affected data, business criticality,
   exploitation information and safeguards. Keep the assessment and its date.
3. **Choose treatment.** Assign correction and verification. Record mitigation separately,
   with limits and review date. Escalate exceptions requiring a business decision.
4. **Deliver and verify.** Identify the released correction and where it has been applied.
   A completed development ticket is insufficient while deployment or verification is outstanding.
5. **Communicate and close.** Record evidence, reviewer and date. Publish an appropriate summary
   and update customer commitments that depended on the outcome.

For real advisories, vendor information is checked alongside sources such as CISA's Known
Exploited Vulnerabilities catalogue and FIRST's EPSS. Exploitation information and predicted
exploitation probability differ from technical severity and evidence that Acme itself has
been compromised. They inform prioritization; they do not replace applicability analysis.
No live feed is connected in this fictional workbook.

## Illustrative internal response targets

These are Acme scenario choices, not legal requirements or customer service-level commitments.
Treatment targets use calendar days from identification of an applicable finding.

| Assessment | Initial coordination | Treatment target | If the target cannot be met |
| --- | --- | --- | --- |
| Critical | Same-day assessment and escalation | Within 7 days | Record mitigation, accountable decision and next review |
| High | Assign an owner within 1 working day | Within 30 days | Escalate dependency and retain original due date |
| Medium | Include in the regular review | Within 90 days | Record prioritization and affected commitments |

Active exploitation or an ongoing incident triggers immediate handling regardless of deadline.
The workbook stores agreed due dates explicitly; its calculation does not automate assessment
or approve exceptions.

## A connector concern before a bid review

In the January exercise, V-001 concerns a fictional connector in staging. Cybersecurity
assesses it as Critical. Temporary isolation is recorded, but closure verification is pending.
Elena coordinates engineering evidence. Marta checks treatment and other environments'
applicability. Léa must not turn "temporarily isolated in staging" into "fixed across all
customer deployments".

Another finding concerns a development dependency whose applicability is under review.
Unknown cannot be counted as clean. A third has a deployed correction without closure
verification. A fourth has verified closure. These states distinguish progress from
completion without exploit instructions or actual vulnerability identifiers.

## What the organization can see

The shared workbook contains service aliases, severity, status, action ownership, due dates
and sanitized evidence summaries. It omits network addresses, customer identities, credentials,
reproduction procedures and scanner output. Those belong in restricted operational records
if this workflow is implemented for real.

Bid uses the snapshot to ask the right questions and identify dependencies. Cybersecurity
uses it for cross-team follow-up. Software Development uses it to understand acceptance and
evidence expectations. Specialist work can remain separate while using the same finding and
action IDs. A commercial dependency does not make sensitive details organization-visible.

## The expected assistant experience

Ask for overdue Critical findings at the review date, with record IDs and unresolved
prerequisites. Ask for engineering actions needed to close an item, or an internal update
for Bid preserving qualifications. Do not infer certification or approve risk from a count.

An organization assistant should offer common explanations wherever the colleague works,
subject to supported availability and permissions. Its presence does not confer access to
restricted investigations. A team assistant may combine common knowledge with its own work
only when that access path has been implemented and verified.

References: [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog),
[FIRST EPSS](https://www.first.org/epss/). All V- and ACT- records are invented examples,
not real CVE records or reports about third-party products.
