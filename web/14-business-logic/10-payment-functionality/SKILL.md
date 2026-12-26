---
name: payment-functionality
description: "Test payment flows: quantity, price and currency tampering on the application and at the gateway, encrypted transaction detail and secure hash validation, time and race conditions, and gateway integration method. Always against test instruments — never real money."
---

# Payment Functionality

> **[14 Business Logic](../SKILL.md)** · [Methodology](../../../references/methodology.md) · [Rules of engagement](../../../CLAUDE.md)

## Objective

- Determine whether the business logic for the e-commerce functionality is robust.
- Understand how the payment functionality works.
- Determine whether the payment functionality is secure.
- Determine whether concurrent requests can bypass limits, reuse single-use values or reach states the workflow should not allow.

## References

- **WSTG (latest):** WSTG-BUSL-10 — https://wstg.owasp.org/latest/14-Business_Logic/10-Payment_Functionality/
- **WSTG 4.2:** No direct equivalent — introduced after WSTG 4.2.

## Technical Background

Many applications implement payment functionality, including e-commerce sites, subscriptions, charities, donation sites and currency exchanges. The security of this functionality is critical, as vulnerabilities could allow attackers to steal from the organization, make fraudulent purchases, or even to steal payment card details from other users. These issue could result in not only reputational damage to the organization, but also significant financial losses, both from direct losses and fines from industry regulators.

## Attack Surface

- Price, quantity, currency, discount, shipping and tax fields in the cart, the order and the gateway request.
- The integration boundary with the payment gateway: redirect and callback URLs, secure hashes, and server-to-server confirmation.
- Order state transitions — pending, paid, shipped, refunded — and the handlers that move between them.
- Loyalty points, vouchers, gift cards and stored instruments, and any race between reserving and charging.

## Manual Testing

### Payment Gateway Integration Methods

There are several different ways that applications can integrate payment functionality, and the testing approach will vary depending on which one is used. The most common methods are:

- Redirecting the user to a third-party payment gateway.
- Loading a third-party payment gateway in an IFRAME on the application.
- Having an HTML form that makes a cross-domain POST request to a third-party payment gateway.
- Accepting the card details directly, and then making a POST from the application back end to the payment gateway's API.

### PCI DSS

The Payment Card Industry Data Security Standard (PCI DSS) is a standard that organizations are required to follow in order process debit and card payments (although it's important to note that it is not a law). A full discussion of this standard is outside of the scope of this guide (and of most penetration tests) - but it's useful for testers to understand a few key points.

The most common misconception about PCI DSS is that it only applies to systems that store cardholder data (i.e, debit or credit card details). This is incorrect: it applies to any system that "stores, processes or transmits" this information. Exactly which requirements need to be followed depends on how which of the payment gateway integration methods are used. The [Visa Processing E-Commerce Payments guidance](https://web.archive.org/web/2023/https://www.visa.co.uk/dam/VCOM/regional/ve/unitedkingdom/PDF/risk/processing-e-commerce-payments-guide-73-17337.pdf) provides further details on this, but as a brief summary:

| Integration Method | Self Assessment Questionnaire (SAQ) |
|--------------------|-------------------------------------|
| Redirect | SAQ A |
| IFRAME | SAQ A |
| Cross-domain POST | SAQ A-EP |
| Back-end API | SAQ D |

The current versions of these questionnaires are available from the [PCI SSC Document Library](https://www.pcisecuritystandards.org/document_library/?category=saqs).

In addition to the differences in the attack surface and risk profile of each approach, there is also a significant difference in the number of requirements between SAQ A and SAQ D that the organization needs to meet. As such, it's worth highlighting applications that are not using an redirect or IFRAME, as they represent increased technical and compliance risks.

PCI DSS v4.0.1, published in June 2024, is the current version of the standard at the time of writing, and v4.0 was retired on 31 December 2024. The requirements that v4.x introduced as future-dated, including the payment page script requirements 6.4.3 and 11.6.1, have applied since 31 March 2025 (see the [PCI SSC announcement of v4.0.1](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1) and the [e-commerce guidance post](https://blog.pcisecuritystandards.org/new-guidance-coming-for-e-commerce-security-requirements-in-pci-dss-v-4-x)). For SAQ A, the PCI SSC [FAQ 1588](https://www.pcisecuritystandards.org/faqs/1588) explains that e-commerce merchants whose pages embed a third-party payment page or form (such as an IFRAME) must confirm that their site is not susceptible to attacks from scripts that could affect the merchant's e-commerce system. This can be met by implementing the PCI DSS payment page script management and change and tamper detection requirements (6.4.3 and 11.6.1), or by obtaining confirmation from the compliant third-party service provider. The criterion does not apply to pure redirects or fully outsourced payment pages. The PCI SSC information supplement [Payment Page Security and Preventing E-Skimming](https://blog.pcisecuritystandards.org/new-information-supplement-payment-page-security-and-preventing-e-skimming) explains how 6.4.3 and 11.6.1 can be met.

When testing a checkout page that embeds a payment form:

- List every script loaded on the page (including those loaded by tag managers, analytics and chat widgets), and check that each one is expected and loaded from a trusted origin.
- Check whether the page uses a restrictive Content Security Policy (see [Content Security Policy](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/10-Content_Security_Policy/)) and [Subresource Integrity](https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity) for third-party scripts.

### Quantity Tampering

Most e-commerce sites allow users to add items to a basket before they start the checkout process. This basket should keep track of which items that have been added, and the quantity of each item. The quantity should normally be a positive integer, but if the site does not properly validate this then it may be possible to specify a decimal quantity of an item (such as `0.1`), or a negative quantity (such as `-1`). Depending on the back-end processing, adding negative quantities of an item may result in a negative value, reducing the overall cost of the basket.

There are usually multiple ways to modify the contents of the basket that should be tested, such as:

- Adding a negative quantity of an item.
- Repeatedly removing items until the quantity is negative.
- Updating the quantity to a negative value.

Some sites may also provide a drop-down menu of valid quantities (such as items that must be bought in packs of 10), and it may be possible to tamper these requests to add other quantities of items.

If the full basket details are passed to the payment gateway (rather than simply passing a total value), it may also be possible to tamper the values at that stage.

Finally, if the application is vulnerable to [HTTP parameter pollution](https://wstg.owasp.org/latest/11-Injection/18-HTTP_Parameter_Pollution/) then it may be possible to cause unexpected behavior by passing a parameter multiple times, such as:

```http
POST /api/basket/add
Host: example.org

item_id=1&quantity=5&quantity=4
```

### Price Tampering

#### On the Application

When adding an item to the basket, the application should only include the item and a quantity, such as the example request below:

```http
POST /api/basket/add HTTP/1.1
Host: example.org

item_id=1&quantity=5
```

However, in some cases the application may also include the price, meaning that it may be possible to tamper it:

```http
POST /api/basket/add HTTP/1.1
Host: example.org

item_id=1&quantity=5&price=2.00
```

Different types of items may have different validation rules, so each type needs to be separately tested. Some applications also allow users to add an optional donation to charity as part of their purchase, and this donation can usually be an arbitrary amount. If this amount is not validated, it may be possible to add a negative donation amount, which would then reduce the total value of the basket.

#### On the Payment Gateway

If the checkout process is performed on a third-party payment gateway, then it may be possible to tamper with the prices between the application and the gateway.

The transfer to the gateway may be performed using a cross-domain POST to the gateway, as shown in the HTML example below.

> Note: The card details are not included in this request - the user will be prompted for them on the payment gateway:

```html
<form action="https://example.org/process_payment" method="POST">
    <input type="hidden" id="merchant_id" value="123" />
    <input type="hidden" id="basket_id" value="456" />
    <input type="hidden" id="item_id" value="1" />
    <input type="hidden" id="item_quantity" value="5" />
    <input type="hidden" id="item_total" value="20.00" />
    <input type="hidden" id="shipping_total" value="2.00" />
    <input type="hidden" id="basket_total" value="22.00" />
    <input type="hidden" id="currency" value="GBP" />
    <input type="submit" id="submit" value="submit" />
</form>
```

By modifying the HTML form or intercepting the POST request, it may be possible to modify the prices of items, and to effectively purchase them for less. Consider many payment gateways will reject a transaction with a value of zero, so a total of 0.01 is more likely to succeed. However, some payment gateways may accept negative values (used to process refunds). Where there are multiple values (such as item prices, a shipping cost, and the total basket cost), all of these should be tested.

If the payment gateway uses an IFRAME instead, it may be possible to perform a similar type of attack by modifying the IFRAME URL:

```html
<iframe src="https://example.org/payment_iframe?merchant_id=123&basket_total=22.00" />
```

> Note: Payment gateways are usually run by a third-parties, and as such may not be included in the scope of testing. This means that while price tampering may be acceptable, other types of attacks (such as SQL injection) should not be performed without explicit written approval.

#### Encrypted Transaction Details

In order to prevent the transaction being tampered with, some older payment gateway integrations encrypt the details of the request that is made to them, for example the legacy [PayPal Encrypted Website Payments](https://developer.paypal.com/archive/paypal-payments-standard/integration-guide/encryptedwebpayments#using-ewp-to-protect-manually-created-payment-buttons) buttons, which use public key cryptography. Most current gateways avoid the problem by having the application create the payment or checkout session with a server-to-server API call, so the amount is sent to the gateway by the application rather than directly from the browser. In that case, test whether any amount, currency or item value sent from the browser to the application is used when it creates the session.

The first thing to try is making an unencrypted request, as some payment gateways allow insecure transactions unless they have been specifically configured to reject them.

If this doesn't work, then you need to find the public key that is used to encrypt the transaction details, which could be exposed in a backup of the application, or if you can find a directory traversal vulnerability.

Alternatively, it's possible that the application re-uses the same public/private key pair for the payment gateway and its digital certificate. You can obtain the public key from the server with the following command:

```bash
echo -e '\0' | openssl s_client -connect example.org:443 2>/dev/null | openssl x509 -pubkey -noout
```

Once you have this key, you can then try and create an encrypted request (based on the payment gateway's documentation), and submit it to the gateway to see if it's accepted.

#### Secure Hashes

Other payment gateways use a secure hash (or a HMAC) of the transaction details to prevent tampering. The exact details of how this is done will vary between providers (for example, [Peach Payments](https://developer.peachpayments.com/docs/checkout-authentication) uses HMAC-SHA256), but it will normally include the details of the transaction and a secret value. For example, a hash may be calculated as:

```php
$secure_hash = hash_hmac('sha256', json_encode([$merchant_id, $transaction_id, $items, $total_value]), $secret);
```

Older integrations may instead use a plain hash with the secret appended, such as `md5($merchant_id . $transaction_id . $items . $total_value . $secret)`, which is weaker and easier to brute-force.

This value is then added to the POST request that is sent to the payment gateway, and verified to ensure that the transaction hasn't been tampered with.

The fields need an unambiguous encoding, such as a structured serialization or length-prefixed values. If they're simply concatenated, different values can produce the same input (for example, `merchant_id=12` and `transaction_id=3` versus `merchant_id=1` and `transaction_id=23`), so check whether the gateway lets you move characters between fields without invalidating the hash.

The first thing to try is removing the secure hash, as some payment gateways allow insecure transactions unless a specific configuration option has been set.

The POST request should contain all of the values required to calculate this hash, other than the secret key. This means that if you know how the hash is calculated (which should be included in the payment gateway's documentation), then you can attempt to brute-force the secret. Alternatively, if the site is running an off-the-shelf application, there may be a default secret in the configuration files or source code. Finally, if you can find a backup of the site, or otherwise gain access to the configuration files, you may be able to find the secret there.

If you can obtain this secret, you can then tamper the transaction details, and then generate your own secure hash which will be accepted by the payment gateway.

Webhook signatures are a separate mechanism that works in the other direction: the payment gateway signs the notification it sends back to the application, such as a "payment succeeded" event. For example, [Stripe](https://docs.stripe.com/webhooks) signs the timestamp and the raw JSON payload with HMAC-SHA256. Check that the application verifies this signature and rejects old timestamps, otherwise you may be able to forge or replay a notification and have an unpaid order marked as paid.

#### Currency Tampering

If it's not possible to tamper with the actual prices, it may be possible to change the currency that is used, especially where applications support multiple currencies. For example, the application may validate that the price is 10, but if you can change the currency so that you pay 10 USD rather than 10 GBP, this would allow you to purchase items more cheaply.

#### Time Delayed Requests

If the value of items on the site changes over time (for example on a currency exchange), then it may be possible to buy or sell at an old price by intercepting requests using a local proxy and delaying them. In order for this to be exploitable, the price would need to either be included in the request, or linked to something in the request (such as session or transaction ID). The example below shows how this could potentially be exploited on an application that allows users to buy and sell gold:

- View the current price of gold on the site.
- Initiate a buy request for 1oz of gold.
- Intercept and freeze the request.
- Wait one minute to check the price of gold again:
    - If it increases, allow the transaction to complete, and buy the gold for less than its current value.
    - If it decreases, drop the request.

Applications that show a locked price or quote should tie it to a server-side quote ID with a short expiry, and reject the order once that quote has expired. Test whether an expired quote ID, or an old price sent in the request, is still accepted.

If the site allows the user to make payments using cryptocurrencies (which are usually far more volatile), it may be possible to exploit this by obtaining a fixed price in that cryptocurrency, and then waiting to see if the value rises or falls compared to the main currency used by the site.

The following techniques are covered in detail in [Payment Functionality — Attack Techniques](references/payment-attack-techniques.md):

- 3-D Secure and Strong Customer Authentication
- Digital Wallets
- Discount Codes
- Breaking Payment Flows
- Exploiting Transaction Processing Fees
- Refunds and Partial Captures
- Test Payment Cards
- Logistics
- Race Conditions

## Automated Testing

- [Burp Suite Repeater](https://portswigger.net/burp/documentation/desktop/tools/repeater/send-group), which can send a group of requests in parallel
- [Turbo Intruder](https://github.com/PortSwigger/turbo-intruder), which supports gates and the single-packet attack
- [h2spacex](https://github.com/nxenon/h2spacex), a Python library for HTTP/2 single-packet attacks

Supporting tools for this area: Mostly manual; Burp (Repeater, Turbo Intruder for race/timing) supports the testing.

## Remediation

- Avoid storing, transmitting or processing card details wherever possible.
    - Use a redirect or IFRAME for the payment gateway.
- Review payment gateway documentation and use all available security features (such as encryption and secure hashes).
- Handle all pricing related information on server-side:
    - The only things included in client-side requests should be item IDs and quantities.
- Implement appropriate input validation and business logic constraints (such as checking for negative item numbers or values).
- Ensure that application payment flow is robust and that steps can't be performed out of sequence.
- Confirm the payment status with the payment provider server-to-server before fulfilling an order, and do not rely on browser redirects or client-side events.
- Bind any 3-D Secure or wallet authentication result to the order, amount and currency it was issued for, and reject reuse.
- Decide on the server whether to request an SCA exemption, and ignore any exemption values sent by the client.
- Only send Apple Pay merchant validation requests to the domains published by Apple, using a strict allow list.
- Verify the signature and timestamp of all payment provider webhooks, and process each event idempotently.
- Where an embedded payment form is used, maintain an inventory of scripts on the payment page and protect them with a restrictive Content Security Policy and Subresource Integrity.
- Prevent race conditions by making each check and the update that depends on it a single atomic operation:
    - Use a conditional update, such as `UPDATE coupons SET used = true WHERE code = ? AND used = false`, and check the number of affected rows.
    - Use database transactions with row-level locking (`SELECT ... FOR UPDATE`) or optimistic locking with version columns.
    - Enforce uniqueness with database constraints rather than only checking for an existing record in application code.
    - Require idempotency keys for state-changing requests and payment callbacks, and store them with a unique constraint.
    - Consume single-use tokens in the same statement that reads them, for example `DELETE FROM tokens WHERE token = ? RETURNING *`.
    - Create objects with all security-relevant fields set in one step, and never treat an empty or null token as valid.

## Reporting

- **Suggested title:** Payment Functionality in `<endpoint / parameter>`
- **Severity:** Depends on business impact; fraud/financial logic flaws are often High-Critical.
- **Mappings:** WSTG-BUSL-10; add CWE and OWASP Top 10 where applicable.

## Further Reading

- WSTG page: https://wstg.owasp.org/latest/14-Business_Logic/10-Payment_Functionality/
- [Payment Card Industry Data Security Standard (PCI DSS)](https://www.pcisecuritystandards.org/document_library/)
- [PCI SSC FAQ 1588: SAQ A script requirements](https://www.pcisecuritystandards.org/faqs/1588)
- [Google Pay API for the web: Overview](https://developers.google.com/pay/api/web/overview)
- [Apple Pay on the Web: Requesting an Apple Pay payment session](https://developer.apple.com/documentation/applepayontheweb/requesting-an-apple-pay-payment-session)
- [Apple Pay on the Web: Setting up your server](https://developer.apple.com/documentation/applepayontheweb/setting-up-your-server)
- [Commission Delegated Regulation (EU) 2018/389 on strong customer authentication](https://eur-lex.europa.eu/eli/reg_del/2018/389/oj/eng)
- [Adyen: 3D Secure 2 API reference](https://docs.adyen.com/online-payments/3d-secure/api-reference)
- [EMVCo: EMV 3-D Secure](https://www.emvco.com/emv-technologies/3-d-secure/)
- [PCI SSC: Payment Page Security and Preventing E-Skimming](https://blog.pcisecuritystandards.org/new-information-supplement-payment-page-security-and-preventing-e-skimming)
- [Stripe: Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks)
- [Visa Processing E-Commerce Payments guidance](https://web.archive.org/web/2023/https://www.visa.co.uk/dam/VCOM/regional/ve/unitedkingdom/PDF/risk/processing-e-commerce-payments-guide-73-17337.pdf)
- [PortSwigger Research: Smashing the state machine: the true potential of web race conditions](https://portswigger.net/research/smashing-the-state-machine)
- [PortSwigger Web Security Academy: Race conditions](https://portswigger.net/web-security/race-conditions)
- [CWE-362: Concurrent Execution using Shared Resource with Improper Synchronization](https://cwe.mitre.org/data/definitions/362.html)
- [CWE-367: Time-of-check Time-of-use (TOCTOU) Race Condition](https://cwe.mitre.org/data/definitions/367.html)

**Related test cases:**

- [HTTP Parameter Pollution](https://wstg.owasp.org/latest/11-Injection/18-HTTP_Parameter_Pollution/)
- [SQL Injection](https://wstg.owasp.org/latest/11-Injection/01-SQL_Injection/)
- [Circumvention of Work Flows](https://wstg.owasp.org/latest/14-Business_Logic/06-Circumvention_of_Work_Flows/)
- [Server-Side Request Forgery](https://wstg.owasp.org/latest/11-Injection/23-Server-Side_Request_Forgery/)
- [Content Security Policy](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/10-Content_Security_Policy/)
- [Race Conditions](#race-conditions) (earlier in this document)
