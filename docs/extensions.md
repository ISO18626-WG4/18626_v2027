[link to Extensions Presentation](https://docs.google.com/presentation/d/1Ko6B24uS5HTPA9jrcZoDjNVvZqX3ghlI6LVdBRLcstk/edit?slide=id.p#slide=id.p)

# ISO 18626 Extension Framework (Draft)

This document defines a proposed extension framework for ISO 18626 to support structured, interoperable enhancements without modifying the core standard.

## 1. Purpose

The extension framework enables systems to:

* Exchange additional data beyond the core schema
* Introduce new functionality without breaking compatibility
* Support vendor, consortium, and ISO-defined features
* Ensure forward-compatible message processing

## 2. Core Concepts

### 2.1 Extensions Container

An optional `extensions` container MAY occur at message level or within an individual data structure wherever the core XSD explicitly permits it. It SHALL be the last element of its containing structure. When present, it SHALL contain one or more `extension` elements. The container is not an arbitrary insertion point for foreign XML elsewhere in the core message.

### 2.2 Extension Element

Each extension instance consists of three children, in this order:

| Element | Cardinality | Description |
|---|---|---|
| `processingLevel` | 1 | Required processing instruction: `ignore`, `bestEffort` or `mustUnderstand`. |
| `extensionVersion` | 1 | Required, non-blank version identifier defined by the extension authority. |
| Foreign payload root | 1 | A single XML element from a namespace other than the core ISO 18626 namespace. |

~~~xml
<extension xmlns="http://illtransactions.org/2027/iso18626">
  <processingLevel>mustUnderstand</processingLevel>
  <extensionVersion>1.0</extensionVersion>
  <ei:environmentalImpact xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact">
    <!-- Payload content as defined by the extension -->
  </ei:environmentalImpact>
</extension>
~~~

There is no default processing level or extension version. Both are sent explicitly. Each extension instance may carry its own processing level and version.

## 3. Namespace Model

### 3.1 Structure

ISO-defined extension namespaces SHALL use the base URI:

~~~text
https://illtransactions.org/iso18626/v4/extensions/
~~~

For example, `https://illtransactions.org/iso18626/v4/extensions/environmental-impact`.

Third-party authorities SHOULD use globally unique namespaces under their own control, preferably following the same URI pattern. Whether the pattern is mandatory for third-party extensions remains a working-group decision.

The `v4` path segment identifies the core protocol generation, not the version of the extension itself. The extension's version is carried separately in `extensionVersion`.

### 3.2 Extension identity and versioning

An extension is identified by the expanded name of its payload root element: the namespace URI together with the local element name. For example:

- Namespace URI: `https://illtransactions.org/iso18626/v4/extensions/environmental-impact`
- Local name: `environmentalImpact`
- Extension version: `1.0`

An XML prefix such as `ei` is merely a local abbreviation. Different prefixes referring to the same URI and local name identify the same extension. Conversely, two different root element names in the same namespace can identify different extension types.

The combination of expanded name and `extensionVersion` identifies the particular extension contract to validate and process. Receivers SHALL determine whether they support that combination, not merely whether they recognize the namespace. A receiver SHALL NOT assume that an unknown version is compatible; compatibility must be established by the extension specification or implementation.

Namespace URIs SHALL be globally unique and stable once published, and SHOULD resolve to documentation. A namespace URI is an identifier, not a requirement to fetch a schema over the network. Extension authorities define the version syntax and compatibility policy. The core XSD defines extensionVersion as type_extensionVersion, derived from xs:token with a minimum length of one. Empty and XML-whitespace-only version identifiers are invalid. Receivers SHALL use the whitespace-normalized version identifier.

### 3.3 Root Declaration

Extension namespace declarations MAY appear on the enclosing message or locally in the payload, as XML namespace scoping permits. For example, the opening tag of the core envelope is:

~~~xml
<ISO18626Message xmlns="http://illtransactions.org/2027/iso18626"
                 xmlns:ill="http://illtransactions.org/2027/iso18626"
                 xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
                 ill:version="2027">
~~~

The version shown is illustrative. The prefix on the existing core version attribute reflects the current XSD’s qualified attribute declaration; the extension metadata itself uses elements. Message-level extensions belong inside the selected message element (e.g. `request`), not directly inside `ISO18626Message`.

## 4. Processing Model

### 4.1 Processing levels

Each sender SHALL specify one of the following processing levels for every extension instance. The level governs handling of extension-specific failures; it does not weaken core message validation.

| Level | Receiver behavior if extension is unsupported, invalid or cannot be processed | Diagnostic severity |
|---|---|---|
| `ignore` | MAY process a supported extension; otherwise omit its interpretation and continue core processing where safe. No protocol error or warning is required for the extension failure. | Silent to the sender; informational (INFO) at most for extension-specific diagnostics. |
| `bestEffort` | SHOULD attempt to validate and process supported extensions; if unsuccessful, continue core processing where safe without relying on invalid or unsupported extension data. | WARNING (WARN); record or report the extension failure. |
| `mustUnderstand` | MUST validate, understand and successfully process the extension to the extent required by its specification before accepting the dependent operation. If unable to do so, reject the affected message/operation. | ERROR or FATAL; report failure through the applicable protocol error mechanism. |

Diagnostic labels are logical severity categories; an implementation need not adopt a particular logging framework. For optional levels, diagnostic reporting does not make an otherwise valid core message fail. The concrete protocol error codes and representation of extension diagnostics will be specified in the error-handling revision.

### 4.2 Receiver behavior

Receivers SHALL:

1. Validate the core message structure, including extension wrapper elements and their cardinalities.
2. Identify each extension by expanded name and declared version.
3. Determine whether it is supported in the message and section in which it appears.
4. Validate supported payloads against the applicable extension contract before using their data.
5. Apply the processing level to unsupported names, versions, invalid payloads, and processing failures.
6. Avoid any irreversible operation dependent on a `mustUnderstand` extension until its requirements have been satisfied.

Validation alone does not establish understanding: the application must be able to perform the semantics required by the extension. A receiver SHALL NOT partially apply an extension in a way that violates its specification, nor reinterpret an unrecognized version as a supported version without established compatibility.

Where several extensions are present, each is evaluated independently, including its scope and processing requirement. Failure of a mandatory extension prevents acceptance of the affected message/operation even when other extensions are optional.

## 5. Schema Design

### 5.1 Extension types

The following definitions reflect the XSD on the extensions branch.

~~~xml
<xs:complexType name="type_extensions">
    <xs:sequence>
        <xs:element name="extension"
            type="type_extension"
            minOccurs="1"
            maxOccurs="unbounded"/>
    </xs:sequence>
</xs:complexType>

<xs:complexType name="type_extension">
    <xs:sequence>
        <xs:element name="processingLevel"
            type="type_extensionProcessingLevel"
            minOccurs="1"
            maxOccurs="1"/>
        <xs:element name="extensionVersion"
            type="type_extensionVersion"/>
        <xs:any
            namespace="##other"
            processContents="skip"
            minOccurs="1"
            maxOccurs="1"/>
    </xs:sequence>
</xs:complexType>

<xs:simpleType name="type_extensionProcessingLevel">
        <xs:restriction base="xs:string">
             <xs:enumeration value="ignore"/>
             <xs:enumeration value="bestEffort"/>
             <xs:enumeration value="mustUnderstand"/>
        </xs:restriction>
 </xs:simpleType>
    
<xs:simpleType name="type_extensionVersion">
    <xs:restriction base="xs:token">
        <xs:minLength value="1"/>
    </xs:restriction>
</xs:simpleType>
~~~

The wildcard restricts the payload to a foreign namespace and deliberately uses `processContents="skip"`. This reserves payload validation for the separate validation stage described in Section 6. It does not authorize arbitrary content elsewhere in the core schema.

### 5.2 Placement

The container MUST be explicitly declared in each permitted message or section in the core schema:

~~~xml
<xs:element name="extensions" type="type_extensions" minOccurs="0"/>
~~~

Message-level example:

~~~text
ISO18626Message
 └─ request
    ├─ header
    ├─ bibliographicInfo
    ├─ serviceInfo
    └─ extensions (optional, last)
~~~

Section-level example:

~~~text
ISO18626Message
 └─ request
    ├─ header
    ├─ bibliographicInfo
    └─ serviceInfo
       ├─ serviceType
       └─ extensions (optional, last)
~~~

Diagrams omit unrelated optional elements. The XSD determines which sections support extensions; the framework does not permit insertion into a structure lacking the declaration.

## 6. Validation Model

The framework distinguishes three logically separate outcomes. Implementations may perform them within one component or with multiple validators, provided the outcomes remain distinguishable and the processing policy is enforced.

### 6.1 Core message structural validation

The core ISO 18626 XSD SHALL be applied independently of extension payload schemas. This includes placement, the required wrapper children, allowed processing levels, and the presence of exactly one foreign payload root. XML well-formedness is required for the entire message, including payloads.

The wildcard uses `processContents="skip"`, so the core schema does not validate the internal structure of the foreign payload, even if the validator has access to the extension schema. Invalid core structure SHALL fail core validation irrespective of any processing level. The core XSD SHALL reject missing, empty, or XML-whitespace-only extension version identifiers.

### 6.2 Extension payload validation

For extensions that a receiver interprets or acts upon, it SHALL validate the payload against the appropriate version of the extension contract. Where an extension publishes an XSD, validation SHALL use the applicable schema; any further required constraints SHALL also be checked. Implementations MAY obtain trusted extension schemas through configuration, a registry or local distribution, rather than resolving namespaces from incoming messages.

The result SHALL distinguish an unsupported extension or version from a supported extension with an invalid payload or a successfully validated payload. If an applicable schema or validator is unavailable, the receiver SHALL treat validation as unsuccessful, not as evidence of validity. Optional extensions may be skipped according to Section 4; mandatory extensions cannot be accepted without satisfying their validation requirements.

An extension's validation failure is not a core XSD validation failure. It is handled according to that extension instance's processing level. This logical separation permits strict payload validation without rejecting a structurally valid message solely because an optional extension is invalid or unknown.

### 6.3 Application-level extension processing

After successful validation, the application SHALL determine whether it can fulfill the extension's specified semantics, including any contextual or business constraints. Valid XML does not establish that a receiver supports those semantics or can execute them.

A processing failure follows the same processing-level rules as an extension validation failure. For `mustUnderstand`, failure prevents acceptance of the affected message or operation. For `ignore` or `bestEffort`, continue without relying on the failed extension where safe.

Specific error types, codes, and protocol reporting structures shall be reported via error reporting.

## 7. Example

The following extension illustrates environmental impact metadata for a physical resource-sharing shipment. The example uses `bestEffort`: a receiver that cannot validate or process the extension can continue core processing where safe, recording a warning. The payload conforms to the illustrative schema in Section 12 and is reproduced independently in Section 13.

Values are illustrative estimates, not measured emissions or a mandated calculation method.

~~~xml
<extensions xmlns="http://illtransactions.org/2027/iso18626">
  <extension>
    <processingLevel>bestEffort</processingLevel>
    <extensionVersion>1.0</extensionVersion>
    <ei:environmentalImpact xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact">
      <ei:transportMode>road</ei:transportMode>
      <ei:estimatedDistance>
        <ei:value>250</ei:value>
        <ei:unit>km</ei:unit>
      </ei:estimatedDistance>
      <ei:estimatedEmissions>
        <ei:value>2.4</ei:value>
        <ei:unit>kgCO2e</ei:unit>
      </ei:estimatedEmissions>
      <ei:reusablePackaging>true</ei:reusablePackaging>
      <ei:methodology>supplier-estimate</ei:methodology>
    </ei:environmentalImpact>
  </extension>
</extensions>
~~~

## 8. Extension Scope and Intermediaries

Extensions MAY occur at message level or within explicitly supported data structures.

| Scope | Example |
|---|---|
| Message level | Environmental impact information concerning the transaction as a whole. |
| Section level | Environmental impact information relating to a particular delivery or shipment, where permitted by the XSD. |

Extensions SHOULD be placed at the lowest level matching their functional scope. If a section repeats, each extension is scoped to its containing occurrence; the same extension name and version may appear at different locations. An extension specification SHALL define permitted scope, cardinality and any relationship between instances.

Brokers and other intermediaries forwarding ISO 18626 messages SHALL preserve extension data, including unknown extensions, their processing levels, declared versions, payloads and association with the original containing structures. Namespace prefix changes or equivalent XML serialization changes are permitted only when the information and semantics are preserved. An intermediary SHALL NOT discard an extension merely because it cannot interpret it, or downgrade its processing level.

A broker acting solely as a forwarding intermediary is not thereby obliged to implement the final receiver's application semantics. When it acts as a processing endpoint for an operation, the applicable processing requirements in Section 4 apply. It SHALL NOT claim successful processing of a mandatory extension it has not understood and processed. If forwarding cannot preserve extension data, it SHALL report the failure rather than silently remove that data.

## 9. Governance

Each extension specification SHOULD define:

- Responsible authority and documentation endpoint;
- Namespace URI and supported payload root names;
- Version identifier syntax and compatibility policy;
- XML payload schema and additional validation rules;
- Permitted message and section scope, occurrence constraints and semantics;
- Processing requirements, failure conditions and interoperability expectations.

Proposal: CILLT as extension registry, subject to working-group agreement.

## 10. Key Design Principles

- **Element-based metadata** — required processing level and explicit version without new wrapper attributes.
- **Loose coupling** — core structural validation is independent of payload validation.
- **Strict validation of supported payloads** — no unvalidated extension data is acted on.
- **Predictable degradation** — each processing level determines the treatment of extension-specific failures.
- **Expanded-name and version identity** — no dependence on local namespace prefixes.
- **Preservation across intermediaries** — extension data travels with its original context.
- **Explicit scope** — message-level and section-level extension points are defined in the core XSD.

## 11. Summary

The extension framework supports additional capabilities and independent innovation while preserving predictable core message processing and allowing mandatory extension semantics when required. Forward compatibility depends on the declared processing level, support for the extension contract and the receiver's core protocol version. This proposal does not guarantee that implementations using older, pre-extension schemas will accept extended messages.

## 12. Example XSD for Environmental Impact

The illustrative extension namespace is `https://illtransactions.org/iso18626/v4/extensions/environmental-impact`, consistently used in Sections 2, 3, 7 and 13. The payload root element is `environmentalImpact`. This schema is illustrative only: it does not define a normative environmental reporting service or require emissions calculations by ISO 18626 implementations.

The example supports transport mode, optional estimated distance in kilometers, estimated emissions in kilograms of carbon dioxide equivalent (kgCO2e), optional reusable packaging information, and a methodology identifier describing the basis of the estimate. The transport codes and units are illustrative; the schema does not prescribe how to calculate or aggregate emissions.

```xml
<?xml version="1.0" encoding="UTF-8"?>

<xs:schema
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    targetNamespace="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
    xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
    elementFormDefault="qualified"
    attributeFormDefault="unqualified">

    <xs:element name="environmentalImpact" type="ei:environmentalImpactType"/>

    <xs:complexType name="environmentalImpactType">
        <xs:sequence>
            <xs:element name="transportMode" type="ei:transportModeType"/>
            <xs:element name="estimatedDistance" type="ei:distanceType" minOccurs="0"/>
            <xs:element name="estimatedEmissions" type="ei:emissionsType"/>
            <xs:element name="reusablePackaging" type="xs:boolean" minOccurs="0"/>
            <xs:element name="methodology" type="ei:methodologyType"/>
        </xs:sequence>
    </xs:complexType>

    <xs:simpleType name="transportModeType">
        <xs:restriction base="xs:token">
            <xs:enumeration value="road"/>
            <xs:enumeration value="rail"/>
            <xs:enumeration value="air"/>
            <xs:enumeration value="sea"/>
            <xs:enumeration value="multimodal"/>
            <xs:enumeration value="other"/>
        </xs:restriction>
    </xs:simpleType>

    <xs:simpleType name="nonNegativeDecimalType">
        <xs:restriction base="xs:decimal">
            <xs:minInclusive value="0"/>
        </xs:restriction>
    </xs:simpleType>

    <xs:complexType name="distanceType">
        <xs:sequence>
            <xs:element name="value" type="ei:nonNegativeDecimalType"/>
            <xs:element name="unit" type="xs:token" fixed="km"/>
        </xs:sequence>
    </xs:complexType>

    <xs:complexType name="emissionsType">
        <xs:sequence>
            <xs:element name="value" type="ei:nonNegativeDecimalType"/>
            <xs:element name="unit" type="xs:token" fixed="kgCO2e"/>
        </xs:sequence>
    </xs:complexType>

    <xs:simpleType name="methodologyType">
        <xs:restriction base="xs:token">
            <xs:minLength value="1"/>
        </xs:restriction>
    </xs:simpleType>

</xs:schema>
```

## 13. Example XML

The following standalone environmental impact payload conforms to the example XSD in Section 12 and is identical to the payload embedded in the extension container in Section 7. All values are illustrative.

```xml
<ei:environmentalImpact xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact">
  <ei:transportMode>road</ei:transportMode>
  <ei:estimatedDistance>
    <ei:value>250</ei:value>
    <ei:unit>km</ei:unit>
  </ei:estimatedDistance>
  <ei:estimatedEmissions>
    <ei:value>2.4</ei:value>
    <ei:unit>kgCO2e</ei:unit>
  </ei:estimatedEmissions>
  <ei:reusablePackaging>true</ei:reusablePackaging>
  <ei:methodology>supplier-estimate</ei:methodology>
</ei:environmentalImpact>
```
