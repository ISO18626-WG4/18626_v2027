Presentation: 

[SME Survey Data]( https://docs.google.com/presentation/d/1w2ocyiBFnd2E0IBF4OGKBmZe683vZOEGzaMmlPG-s74/edit?slide=id.p#slide=id.p)

[Proposals for FinancialInfo Section of ISO18626 Message Body](https://docs.google.com/presentation/d/1hl8P9XHPa0s5TLCYvFdy1JuwzExlwmMA3j4hM0YNsNU/edit?slide=id.g3d3e4b6e28e_0_20#slide=id.g3d3e4b6e28e_0_20)

[Example Use Cases](https://docs.google.com/document/d/1hMZxdM14J4zsCJ4zKpYMVIkabpGZu5LiZ3C7YwkpkAE/edit?tab=t.0)

# FinancialInfo Extension (Draft)

This document defines a proposed `financialInfo` extension for ISO 18626 to support structured, interoperable handling of fees, billing, and payment workflows (e.g., IFM).

---

## 1. Purpose

The `financialInfo` extension enables systems to:

- Communicate charges and fees associated with a request  
- Indicate payment methods and expectations  
- Support Interlibrary Loan Fee Management (IFM) and other settlement models  
- Track payment status independently from request lifecycle  

---

## 2. Namespace

Part of ISO18626 Core Messages

<<to be filled in>>

---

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
