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

Extensions are carried in an optional container:

```xml
<extensions>
  <extension>...</extension>
</extensions>
```

**Rules:**

- MAY appear at message level  
- MAY appear within specific sections (e.g., `requestedDeliveryInfo`)  
- MUST appear as the **last element** in the containing structure  

---

### 2.2 Extension Element

Each extension is self-contained and namespaced. In this example, a consortium has agreed that environmental impact reporting must be understood by its participants:

```xml
<extension
    namespace="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
    version="1.0"
    process="mustUnderstand">

    <!-- extension payload -->

</extension>
```

**Attributes:**

| Attribute | Description |
|----------|------------|
| `namespace` | Identifies the extension vocabulary (required) |
| `version` | Indicates the extension version (optional) |
| `process` | Defines how the extension must be handled (optional; default = `ignore`) |

Extensions encapsulate structured, namespaced payloads that can be processed independently of the core message.

## 3. Namespace Model

### 3.1 Structure

Namespaces MUST follow this pattern:

```
https://{authority}/iso18626/v4/extensions/{extension-name}
```

ISO-defined extensions use the base namespace URI `https://illtransactions.org/iso18626/v4/extensions/`. The `v4` segment identifies the core protocol version; the extension's own version is identified separately by the `version` attribute. Third-party extensions use their own authority.

### Examples

- `https://illtransactions.org/iso18626/v4/extensions/environmental-impact`  
- `https://oclc.org/iso18626/v4/extensions/patron-token`  
- `https://projectreshare.org/iso18626/v4/extensions/network-routing`  

---

### 3.2 Rules

- Namespaces MUST be globally unique  
- Namespaces MUST be stable once published  
- Namespace URIs identify semantics, not schemas  
- Prefixes (e.g., `ei`) are local and not authoritative  
- Namespace URIs SHOULD resolve to documentation  

---

### 3.3 Root Declaration

Extension namespaces SHOULD be declared at the root element. The opening tag below illustrates namespace declarations only; a complete message also requires the version attribute and message content.

```xml
<ISO18626Message
  xmlns="http://illtransactions.org/2013/iso18626"
  xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact">
```

---

## 4. Processing Model

### 4.1 Processing Attribute

Each extension defines how it must be handled:

```xml
process="ignore | bestEffort | mustUnderstand"
```

### Definitions

| Value | Meaning |
|------|--------|
| ignore | Receiver MAY ignore the extension |
| bestEffort | Receiver SHOULD process what it can |
| mustUnderstand | Receiver MUST understand or reject the message |

**Default:**

```xml
process="ignore"
```

---

### 4.2 Receiver Behavior

Receivers:

- SHALL identify extensions by **namespace URI**  
- SHALL ignore unknown extensions unless marked `mustUnderstand`  
- SHALL continue processing when safe  

Receivers MUST:

- Reject messages containing unknown extensions marked `mustUnderstand`  

---

## 5. Schema Design

### 5.1 Extension Container Type

```xml
<xs:complexType name="type_extensions">
  <xs:sequence>
    <xs:element name="extension" maxOccurs="unbounded">
      <xs:complexType>
        <xs:sequence>
          <xs:any namespace="##other" processContents="lax"/>
        </xs:sequence>
        <xs:attribute name="namespace" type="xs:anyURI" use="required"/>
        <xs:attribute name="version" type="xs:string" use="optional"/>
        <xs:attribute name="process" type="xs:string" default="ignore"/>
      </xs:complexType>
    </xs:element>
  </xs:sequence>
</xs:complexType>
```

---

### 5.2 Placement

Extensions MUST be explicitly added to message structures:

```xml
<xs:element name="extensions" type="type_extensions" minOccurs="0"/>
```

### Example Structure of extensions section at message level

```
request
 ├── header
 ├── bibliographicInfo
 ├── serviceInfo
 └── extensions
```

### Example Structure of extensions section at section level

```
request
 ├── header
 ├── bibliographicInfo
 ├── serviceInfo
 ├─── serviceType
 └─── extensions (optional, last)
```


## 6. Validation Model

- Core ISO 18626 schema MUST validate independently  
- Extension schemas MAY be used for validation  
- Systems SHALL NOT require extension schema resolution  

Validation is enabled by:

```xml
<xs:any namespace="##other" processContents="lax"/>
```

---

## 7. Example

This extension container illustrates environmental impact metadata for a physical resource-sharing shipment. The example uses `bestEffort`: a receiver that does not support the extension can continue processing the core request. The payload is defined by the example schema in Section 12 and shown on its own in Section 13.

The values are illustrative estimates, not measured emissions or a prescribed calculation method.

```xml
<extensions xmlns="http://illtransactions.org/2013/iso18626">

  <extension
      namespace="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
      version="1.0"
      process="bestEffort">

    <ei:EnvironmentalImpact xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact">
      <ei:transportMode>road</ei:transportMode>
      <ei:estimatedDistance unit="km">250</ei:estimatedDistance>
      <ei:estimatedEmissions unit="kgCO2e">2.4</ei:estimatedEmissions>
      <ei:reusablePackaging>true</ei:reusablePackaging>
      <ei:methodology>supplier-estimate</ei:methodology>
    </ei:EnvironmentalImpact>

  </extension>

</extensions>
```

---

## 8. Extension Scope

Extensions MAY be applied at different levels:

| Scope | Example |
|------|--------|
| Message-level | Environmental impact metadata for the transaction as a whole |
| Delivery-level | Environmental impact metadata specific to delivery, where the schema permits an extension |
| Other elements | As defined by schema |

**Guidance:**

> Extensions SHOULD be placed at the lowest level that matches their functional scope.

---

## 9. Governance

Each extension SHOULD define:

- Namespace URI  
- Schema (XSD or JSON Schema)  
- Versioning strategy  
- Documentation endpoint  
- Responsible authority  

Proposal: CILLT as Extension registry?

---

## 10. Key Design Principles

- **Loose coupling** — no dependency on shared schemas  
- **Graceful degradation** — unknown extensions ignored  
- **Namespace-driven identity** — not prefix-based  
- **Explicit processing semantics** — via `process` attribute  

---

## 11. Summary

This extension framework enables ISO 18626 to:

- Support supplementary capabilities (e.g., environmental impact reporting)  
- Evolve without breaking existing systems  
- Allow independent innovation across vendors and networks  

while maintaining interoperability and predictable behavior.

## 12. Example XSD for Environmental Impact

The illustrative extension namespace is `https://illtransactions.org/iso18626/v4/extensions/environmental-impact`, consistently used in Sections 2, 3, 7 and 13. The payload root element is `EnvironmentalImpact`. This schema is illustrative only: it does not define a normative environmental reporting service or require emissions calculations by ISO 18626 implementations.

The example supports transport mode, optional estimated distance in kilometres, estimated emissions in kilograms of carbon dioxide equivalent (kgCO2e), optional reusable packaging information, and a methodology identifier describing the basis of the estimate. The transport codes and units are illustrative; the schema does not prescribe how to calculate or aggregate emissions.

```xml
<?xml version="1.0" encoding="UTF-8"?>

<xs:schema
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    targetNamespace="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
    xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact"
    elementFormDefault="qualified"
    attributeFormDefault="unqualified">

    <xs:element name="EnvironmentalImpact" type="ei:EnvironmentalImpactType"/>

    <xs:complexType name="EnvironmentalImpactType">
        <xs:sequence>
            <xs:element name="transportMode" type="ei:TransportModeType"/>
            <xs:element name="estimatedDistance" type="ei:DistanceType" minOccurs="0"/>
            <xs:element name="estimatedEmissions" type="ei:EmissionsType"/>
            <xs:element name="reusablePackaging" type="xs:boolean" minOccurs="0"/>
            <xs:element name="methodology" type="ei:MethodologyType"/>
        </xs:sequence>
    </xs:complexType>

    <xs:simpleType name="TransportModeType">
        <xs:restriction base="xs:token">
            <xs:enumeration value="road"/>
            <xs:enumeration value="rail"/>
            <xs:enumeration value="air"/>
            <xs:enumeration value="sea"/>
            <xs:enumeration value="multimodal"/>
            <xs:enumeration value="other"/>
        </xs:restriction>
    </xs:simpleType>

    <xs:simpleType name="NonNegativeDecimalType">
        <xs:restriction base="xs:decimal">
            <xs:minInclusive value="0"/>
        </xs:restriction>
    </xs:simpleType>

    <xs:complexType name="DistanceType">
        <xs:simpleContent>
            <xs:extension base="ei:NonNegativeDecimalType">
                <xs:attribute name="unit" type="xs:token" use="required" fixed="km"/>
            </xs:extension>
        </xs:simpleContent>
    </xs:complexType>

    <xs:complexType name="EmissionsType">
        <xs:simpleContent>
            <xs:extension base="ei:NonNegativeDecimalType">
                <xs:attribute name="unit" type="xs:token" use="required" fixed="kgCO2e"/>
            </xs:extension>
        </xs:simpleContent>
    </xs:complexType>

    <xs:simpleType name="MethodologyType">
        <xs:restriction base="xs:token">
            <xs:minLength value="1"/>
        </xs:restriction>
    </xs:simpleType>

</xs:schema>
```

## 13. Example XML

The following standalone environmental impact payload conforms to the example XSD in Section 12 and is identical to the payload embedded in the extension container in Section 7. All values are illustrative.

```xml
<ei:EnvironmentalImpact xmlns:ei="https://illtransactions.org/iso18626/v4/extensions/environmental-impact">
  <ei:transportMode>road</ei:transportMode>
  <ei:estimatedDistance unit="km">250</ei:estimatedDistance>
  <ei:estimatedEmissions unit="kgCO2e">2.4</ei:estimatedEmissions>
  <ei:reusablePackaging>true</ei:reusablePackaging>
  <ei:methodology>supplier-estimate</ei:methodology>
</ei:EnvironmentalImpact>
```
