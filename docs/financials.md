Presentation: 

[SME Survey Data]( https://docs.google.com/presentation/d/1w2ocyiBFnd2E0IBF4OGKBmZe683vZOEGzaMmlPG-s74/edit?slide=id.p#slide=id.p)

[Proposals for FinancialInfo Section of ISO18626 Message Body](https://docs.google.com/presentation/d/1hl8P9XHPa0s5TLCYvFdy1JuwzExlwmMA3j4hM0YNsNU/edit?slide=id.g3d3e4b6e28e_0_20#slide=id.g3d3e4b6e28e_0_20)

[Example Use Cases](https://docs.google.com/document/d/1hMZxdM14J4zsCJ4zKpYMVIkabpGZu5LiZ3C7YwkpkAE/edit?tab=t.0)

# FinancialInfo Extension (Draft)

This document builds on the committee's financial scenarios, including no-charge supply, fee-based supply, cancellations, consortial billing, invoicing, prepayment, post-fulfillment payment, multiple charges, taxes and currency differences. SHALL, SHOULD and MAY identify proposed normative requirements.

## 1. Purpose and scope

Financial information supports the exchange of assessed charges, invoices, payments, reductions and financial resolution information between resource-sharing agencies. Its purpose is to enable interoperability between resource-sharing systems, not to replace accounting systems, execute payments, or prescribe financial accounting practices.

Financial information is an optional capability defined within the core ISO 18626 protocol. Implementations are not required to support financial information to conduct ordinary resource-sharing transactions. Implementations supporting this capability SHALL conform to the applicable syntax and processing requirements. An implementation that does not support financial information SHALL NOT silently disregard financial information where doing so could result in an unauthorized financial obligation or an incorrect transaction outcome.

Networks using reciprocal lending, fixed agreements or entirely external billing MAY conduct transactions without transmitting financial information. The absence of `financialInfo` does not establish that the service is free of charge or that costs have been paid. 

## 2. Definitions and actors

| Term | Meaning |
|---|---|
| Financial responsibility | Responsibility for the financial obligation associated with a resource-sharing transaction. |
| Maximum cost | The requesting agency's initial authorization for the total cost of fulfillment. |
| Financial condition | A proposed economic term requiring agreement, as defined by the conditional negotiation framework. |
| Assessed charge | A monetary obligation communicated by the supplying agency in accordance with applicable authorization or established terms. |
| Line item | An individually identifiable assessed charge within a financial transaction. |
| Invoice | A billing record that may relate to one or more charges and one or more resource-sharing transactions. |
| Payment | Funds or an applicable means of settlement reported in relation to an obligation. |
| Adjustment | A supplier-originated reduction to a previously assessed charge. |
| Financial closure | The end of financial tracking within the ISO 18626 transaction. This does not necessarily indicate payment. |

The supplying agency is authoritative for its assessed charges, invoices, adjustments, and settlement verification. The requesting agency may communicate payment information and references. The responsible paying agency may be a different institution, such as a central resource-sharing office, vendor or consortium. Identifying such an agency does not itself establish its consent or financial authority.

A broker MAY relay financial information but SHALL NOT originate a financial obligation, acceptance, adjustment or settlement assertion on behalf of another agency. A broker acting in its own capacity is distinct from a broker acting as an intermediary.

## 3. Core Structure

```xml
<financialInfo>
    <financialStatus>settled</financialStatus>
    <paymentInfo>
        <paymentStatus>paid</paymentStatus>
        <paymentDate>2026-04-02</paymentDate>
        <proofOfPayment>
          <reference>IFM-987654</reference>
        </proofOfPayment>
    </paymentInfo>
</financialInfo>

```

---

## 4. Elements

### 4.1 amount

- Monetary value of the transaction  
- Uses decimal value with required currency attribute  

```xml
<fi:amount currency="USD">15.00</fi:amount>
```

---

### 4.2 paymentMethod

Closed code representing payment mechanism:

| Value | Description |
|------|-------------|
| IFM | OCLC Interlibrary Loan Fee Management |
| invoice | billed separately |
| creditCard | direct payment |
| waiver | fee waived |
| none | no payment required |

---

### 4.3 paymentStatus

Represents the state of payment:

| Value | Description |
|------|-------------|
| pending | payment expected but not completed |
| completed | payment settled |
| waived | fee waived |
| rejected | payment refused |
| notRequired | no payment needed |

---

## 5. Optional Elements (Recommended)

### 5.1 transactionId

```xml
<transactionId>IFM-123456</transactionId>
```

- Unique identifier for payment transaction  

---

### 5.2 billingReference

```xml
<billingReference>INV-2026-001</billingReference>
```

- Local invoice or billing identifier  

---

### 5.3 serviceLevel

```xml
<serviceLevel>rush</serviceLevel>
```

Closed code:

- standard  
- express  
- rush  

---

## 6. Example

```xml
<extensions>

  <extension
      namespace="https://www.illtransactions.org/iso18626/ext/financial-info"
      version="1.0"
      process="mustUnderstand">

    <fi:FinancialInfo xmlns:fi="https://illtransactions.org/iso18626/ext/financial-info">

      <fi:amount currency="USD">15.00</fi:amount>

      <fi:paymentMethod>IFM</fi:paymentMethod>

      <fi:paymentStatus>pending</fi:paymentStatus>

      <fi:transactionId>IFM-123456</fi:transactionId>

    </fi:FinancialInfo>

  </extension>

</extensions>
```

---

## 7. Placement

Financial info is its own section within the ISO18626:2027 message.  Multiple line items and service fees may be included in the <financialinfo> section; billingInfo should contain the total invoice amount.

Treat BillingInfo as a summary and payment preference
* totalAmount
* currencyCode
* maxCost
* preferredPaymentMethod
  
Treat a new optional section, FinancialInfo, as a line item category
* Enumerated serviceFee,copyrightFee, 
* Consortial Billing Rules
* Discount Logic
* ProofOfPayment


--put example here--

---

## 8. Processing Rules

- Systems MUST process this extension if `process="mustUnderstand"`  
- Systems MAY ignore if `process="ignore"`  
- Systems SHOULD validate currency and amount formats  

---

## 9. Design Notes

- Payment lifecycle is independent of request lifecycle  
- Supports both real-time and deferred billing  
- Compatible with many different payment and invoice tracking environments  
- Avoids embedding financial logic in core ISO 18626 schema  

---

## 10. Summary

The `financialInfo` extension provides a flexible, structured mechanism for:

- representing fees  
- coordinating payment workflows  
- supporting cross-network financial interoperability  

without modifying the core ISO 18626 standard.
