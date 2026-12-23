# AtlasDocs and Our Services

**Document:** ORG-02 | **Version:** 1.0 | **Effective:** 22 January 2027
**Audience:** all colleagues | **Content steward:** Elena Rossi
**Classification:** internal, organization-wide. Company and customer examples are fictional.

## Explain the offer in ordinary language

AtlasDocs is Acme's document collaboration and search platform. Around it, Acme provides
services that help a customer understand existing information, connect systems, move content
and introduce the resulting service to its users. A software capability describes what the
product can do. A delivery service describes work people must perform for a particular customer.
The contract defines which combination has actually been purchased.

Preserving folder paths is a migration capability. Agreeing which folders are in scope,
resolving inconsistent access rules and obtaining acceptance are delivery activities.
An estimate mentioning the capability does not automatically include unlimited cleanup
of every source repository. Bid makes data-quality assumptions and exclusions explicit.

## Offer catalogue

| Offer | Typical need | Outputs to agree | Dependencies |
| --- | --- | --- | --- |
| AtlasDocs platform | Collaborate on and find documents | Tenant, access model and service configuration | Identity integration, hosting and operational scope |
| Discovery and migration | Transfer documents and their meaning | Inventory, mapping, pilot and reconciliation | Representative data, source access and customer validation |
| Integration | Connect document work with other applications | Interface contracts, tested integrations and support ownership | Available APIs, authentication and failure handling |
| Adoption and transition | Introduce and operate the service | Guidance, training and handover | Customer participants and accepted operating procedures |

This catalogue is not a price list and does not commit a delivery date or staffing allocation.
Those belong in an approved proposal for a named scope.

## Current capability baseline

| Area | Current statement | Qualification to retain |
| --- | --- | --- |
| Hosting | Dedicated private-cloud tenants in Frankfurt and Dublin | Actual location is a deployment choice to verify |
| Data location | Production data, backups and operational logs can be pinned to Frankfurt | Do not assume every tenant already uses this configuration |
| Support access | Personnel outside the EU can be denied production access | Verify the selected access arrangement |
| Integration | REST APIs, SAML 2.0 and OpenID Connect | Customer compatibility still needs integration work |
| Availability | Standard monthly service level of 99.95% | Maximum two hours of announced maintenance; preserve the definition |
| Priority-1 support | Acknowledgement within 15 minutes; current restoration target of three hours, 24/7 | A target is not a record of actual incident outcomes |
| Migration throughput | Demonstrated 900,000 documents per month after discovery and mapping | Check source quality and constraints before extrapolating |
| Pilot | A 100,000-document pilot normally takes eight weeks after representative-data access | The starting dependency matters |
| Metadata | Folder paths, timestamps, author and configurable metadata are preserved | Confirm mapping and reconciliation for the specific source |

The November 2025 accessibility audit identified three remaining WCAG 2.1 AA failures in
keyboard focus and error identification. Product planning targets closure in August 2027,
without contractual prioritization. A demonstration of a different screen is not evidence
that these findings have been resolved. Software Development needs accepted fixes and
verification; Bid needs accurate wording until that evidence exists.

## Follow an engagement from question to operation

First, learn what the customer is trying to change. Record users, source systems, volume,
deadlines and success criteria. Establish what must be discovered before committing.
An unknown metadata-quality problem becomes a discovery activity or a stated assumption,
not an unpriced promise hidden in a technical paragraph.

During a pilot, compare expected and actual results. Count migrated and excluded objects,
record reasons and obtain a decision on discrepancies. A larger rollout uses the approved
mapping and operating controls, with a plan for interruptions and acceptance. Handover
explains support ownership, monitoring, recovery expectations and remaining work.

Cybersecurity participates when data sensitivity, access, external dependencies or a known
weakness affects the service. Software Development participates when a requirement needs
product changes or an integration correction. Bid coordinates their contributions but does
not replace technical assessment with an optimistic schedule.

## A persuasive answer with honest boundaries

A buyer asks for a very large migration and an earlier production date. A useful answer
explains demonstrated throughput, identifies discovery and pilot dependencies and proposes
an evidence-based plan. Dividing volume by throughput does not establish guaranteed duration:
source extraction, validation, rework and customer availability can constrain the schedule.

An open security item does not automatically affect every product offering. Identify the
component, environment and version before making a claim. A correction merged into a
development branch is not yet a deployed correction. A compensating measure reduces a
specified exposure but does not mean the underlying defect has disappeared.

The preserved baseline is [candidate capabilities](../../teams/bid/projects/nova-doc-2027/documents/05-candidate-capabilities.md).
Certification dates and references remain in the
[evidence register](../../teams/bid/projects/nova-doc-2027/documents/06-references-and-evidence.md). This guide adds explanation,
not certifications, reference projects or delivery commitments. Ask Elena about technical
interpretation, Léa about a bid's scope and Marta about security evidence.
