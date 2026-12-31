# ISO 18626:2027 — Proposed revision

Interlibrary loan and resource-sharing transactions

> **Working draft for review — not an adopted International Standard.**
>
> This repository contains proposed amendments to ISO 18626, including a consolidated XML Schema (XSD), proposed normative text, and illustrative message exchanges. It supports the work of ISO 18626 WG4. The material is being circulated for working-group and subject-matter expert review. This is not the formal ISO commenting or ballot period, and the proposals remain subject to revision.

## Purpose

The proposed revision builds on ISO 18626:2017 and ISO 18626:2021. Its objective is to improve interoperability among library systems, resource-sharing platforms, consortia and networks while retaining the established transaction model where practicable.

The work seeks to:

- Support a wider range of resource-sharing services and fulfillment workflows.
- Make agreements, transaction events, financial obligations and message-processing outcomes more explicit.
- Improve communication across independently managed systems and brokered networks.
- Enable implementations to advertise their supported capabilities and diagnose interoperability problems.
- Provide an extensible framework through which the community can develop and adopt new capabilities without waiting for a subsequent revision of the core standard.

The protocol defines information exchanged between systems. It does not prescribe local circulation policies, staff workflows, user interfaces, supplier-selection algorithms or business rules.

## Start here

The `18--consolidationAndReview` branch is the current integration and review branch for the proposed revision.

| Document | Purpose |
|---|---|
| [ISO-18626-2027.xsd](ISO-18626-2027.xsd) | Consolidated candidate XML Schema |
| [Core messages and structures](docs/core-messages.md) | Reference for the message envelope, message types and headers |
| [Core elements and structures](docs/core-elements.md) | Reference for schema elements, types, occurrence requirements and closed codes |
| [Consolidation notes](docs/consolidated-2027-notes.md) | Integration decisions, validation results and remaining review questions |

The core references describe the structure of the consolidated schema. The functional documents describe the proposed semantics and requirements; illustrative examples help explain their intended use. Where these documents and the XSD differ, the discrepancy should be reported for reconciliation rather than taken as an approved interpretation.

## Proposed functional areas

| Area | Proposal and examples |
|---|---|
| Extensibility | [Extension framework](docs/extensions.md); [extension error handling](docs/extensionErrorHandling.md) |
| Negotiation of service terms | [Conditional negotiation](docs/conditionals.md) |
| Financial transactions | [Financial information](docs/financials.md) |
| Multi-volume and multi-issue requests | [Multi-volume fulfillment](docs/multivol.md) |
| Lost, damaged and replacement material | [Lost and damaged workflows](docs/lostDamaged.md) |
| Transaction status | [Status information](docs/statusInfo.md) |
| Electronic lending | [Ebook lending](docs/ebookLending.md) |
| Physical delivery and returns | [Shipping and tracking](docs/shippingTracking.md) |
| Brokered and inter-network transactions | [Broker requirements](docs/broker.md); [message chains](docs/brokerMessageChains.md) |
| Human-directed correspondence | [Human communication](docs/humanCommunication.md) |
| Reversal and reconciliation of events | [Undo](docs/undo.md) |
| Transfer of request management | [TransferRequest](docs/transferRequest.md) |
| Authentication and authorization | [Authentication and authorization](docs/authentication.md) |
| Changes to service or material format | [Request conversion](docs/requestConversion.md); [message chains](docs/requestConversionMessageChains.md) |
| Open-code governance | [Open codes](docs/openCodes.md); [candidate registry and schemas](docs/openCodes/) |
| Implementation capability discovery | [Implementer profiles](docs/implementerProfile.md); [message chains](docs/implementerProfiles/implementerProfileMessageChains.md) |
| Message acknowledgements and diagnostics | [Error handling](docs/errorHandling.md); [message chains and revised candidate error-code registry](docs/errorHandling/); [profile confirmation examples](docs/errorHandling/profileConfirmationExamples.md) |

### Scope of electronic lending

The electronic lending proposal addresses interoperability for the lending of electronic books where that lending is permitted. It retains the Loan service type and describes the exchange of information needed to deliver and manage a time-limited electronic loan, including applicable access credentials, expiration, renewal, recall and use restrictions.

The proposal does not establish a right to lend electronic content, create or extend a licence, prescribe controlled digital lending (CDL), or authorize the digitization or redistribution of material. Copyright compliance, contractual permissions, rights-holder requirements and the selection of eligible suppliers remain outside the determination of the transaction protocol. The exchange of copyright and licence-related information does not confer permission.

### Extensibility and implementation capabilities

The extension framework, open-code registries and machine-readable implementer profiles are intended to support incremental adoption across a diverse implementation community. An implementation may advertise capabilities appropriate to an institution, network or other applicable implementation context. Capability declarations are not a substitute for authentication, authorization, institutional agreements or local policy.

The proposed open-code registries are examples for review, not an assertion that new codes or maintenance arrangements have been approved. The intended governance of the registries, including their maintenance with CILLT, remains subject to agreement.

## Review and validation

The consolidated candidate has been checked for XSD 1.0 compilation and against selected XML message chains. See the [consolidation notes](docs/consolidated-2027-notes.md) for the recorded coverage and limitations. Earlier functional examples still require complete cross-document validation and editorial reconciliation. Schema-valid XML alone does not establish protocol conformance; implementations must also satisfy the applicable semantic, security and state-dependent requirements.

Reviewers are invited to consider:

- Whether the proposed requirements represent actual resource-sharing practice and foreseeable interoperability needs.
- Whether message structures, terminology, data types and occurrence requirements are clear and implementable.
- Whether state changes, acknowledgements, errors and business outcomes are distinguished correctly.
- Whether behaviour remains consistent across direct, brokered and inter-network transactions.
- Whether optional capabilities and extensions can be adopted incrementally without ambiguity.
- Whether there are gaps, contradictions or implementation burdens, including on existing 2017 and 2021 implementations.

Please identify the branch or commit reviewed, document and section, XSD element or message where applicable, and the specific concern. A concrete use case, example exchange or proposed alternative is particularly helpful.

Working-group members should record comments or approval for each functional area in the review worksheet when it is circulated. Subject-matter experts and implementers are also invited to provide technical feedback through the agreed review channels. Such feedback informs the working-group discussion; it does not constitute formal ISO approval.

## Repository organization and status

Earlier functional branches are retained as development checkpoints. The consolidation branch is intended to provide a common baseline for reviewing the complete proposed revision. Changes accepted during review should be reflected consistently in the schema, functional documentation, core references, examples and relevant code registries.

This repository does not replace the published editions of ISO 18626. Until the revision is formally adopted, its contents should be treated as proposals, not as a basis for claiming compliance with ISO 18626:2027.

See [LICENSE](LICENSE) for the repository's licence information.
