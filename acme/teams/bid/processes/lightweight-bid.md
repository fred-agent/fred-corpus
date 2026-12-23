# Lightweight Bid authoring dialogue

Use in **Bid > Processes**, as Léa. This is authoring input, not knowledge to ingest.
Copy the initial request, then supply the agreed decisions as the assistant asks.
The role names stay reusable; assign people only when applying the published process
to NOVA-DOC. See the [roadmap](../../../README.md#4-describe-and-publish-lightweight-bid)
for the publication checks and the distinction between replay and exact YAML transfer.

## Initial request

```text
I coordinate the Bid team at Acme. Two colleagues and I prepare small bids,
usually over about three weeks. I would like your help describing a simple way of working
that we can reuse whenever a new tender arrives. Let's call it Lightweight Bid.

I'm Léa. I coordinate the response, collect the commercial and staffing information, and
put the final submission pack together. Elena prepares the technical proposal and delivery
plan. Marta looks after security and risks. We can help each other, but I want it to be
clear who is responsible for each piece of work. Use roles in the process so we can assign
different people on another bid.

At the start of each bid, we need to read the tender documents and the buyer's
clarifications, agree what we must provide, and divide up the work. Then we should be able
to prepare our parts in parallel. I'd like one shared list of requirements and supporting
evidence so we don't miss anything or make inconsistent promises. We also need to find
each other's latest documents without constantly asking who has done what and where the
files are. Each bid will have its own project, documents and deadline.

One company rule I really don't want us to forget is a security risk review before we
finalise an offer. Our security lead should lead that review with us. We need to record
the risks, missing evidence, actions and the outcome. Sometimes a review raises issues
that we can fix; sometimes we should stop. I'm not sure how best to represent that in Fred.

Before submission, we need to check that the technical proposal, security response,
delivery plan, price and required attachments fit together. A person must decide whether
we can submit. I can assemble the pack, but I cannot approve a price reduction or a staffing
commitment on someone else's behalf. Missing approvals must stay visible.

We already have a Bid Assistant to help read documents and draft our responses. Keep the
process small enough for three people to use. Ask me one question at a time about anything
important that is unclear, especially who makes decisions and what happens when a review
finds a problem. Explain the proposed process in everyday language so I can check it
before we publish it. We will try it on a fictional bid first, with no real submission.
```

## Agreed decisions

### Security review authority

```text
For this demo, the Security Lead owns the security review decision, after consulting
the Bid Coordinator and Technical Lead.

Model it as a checkpoint with Go, Go with conditions, or No-Go. Record the evidence
reviewed, risks, decision and reasons. Each condition must identify an action, an
owner and the evidence needed to resolve it.

A conditional Go allows bid preparation to continue, but does not authorise
submission or replace commercial and staffing approvals.

Keep these as reusable roles, not fixed people. Do not publish yet.
```

### Dependencies and approval evidence

```text
Place the Security Risk Review checkpoint between Preparation and Finalization.
Finalization must explicitly wait for its Go or Go with conditions. Keep the
Security Lead as its decision owner and preserve the agreed conditions and evidence.

Keep commercial and staffing approvals distinct, with their supporting evidence
and any missing approvals visible. Do not assume that a Commercial Approver can
authorise staffing commitments.

Use a Final Consistency Review activity coordinated by the Bid Coordinator to check
the package and collect Commercial Approval Evidence and Staffing Approval Evidence.
It does not authorise submission. Assemble Submission Pack produces the final package.

Keep one final Submission Approval checkpoint, reviewing the Submission Pack and
both approval records. There must not be another activity authorising submission.
Ask me who owns this final decision before assigning it. Do not publish yet.
```

### Final submission authority

```text
For this demo, the Commercial Approver owns the final submission decision.
Submission requires explicit commercial approval, staffing approval from the
responsible authority, and resolution of all security conditions required before
submission. The Commercial Approver checks this evidence but cannot approve staffing
on someone else's behalf. Missing approvals block submission as a business rule;
make any limits of automatic enforcement explicit.

Keep this as a reusable role, not a named person. Summarize the resulting process
for my review. Do not publish; I will review and publish it myself.
```

The agreed C1 project assignment is Léa for Bid Coordinator and Commercial Approver,
Elena for Technical Lead, and Marta for Security Lead. Alice retains only her
organization responsibilities. These assignments belong to the project, not the
reusable process definition. They do not supply missing commercial or staffing evidence.
