# Payment Functionality — Attack Techniques

> Reference for **[Payment Functionality](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../../CLAUDE.md) and the [shared methodology](../../../../references/methodology.md) first.

### 3-D Secure and Strong Customer Authentication

Many card payments are protected with 3-D Secure and, in some regions, Strong Customer Authentication (SCA) requirements. Major card brands no longer support 3-D Secure 1, so current integrations use EMV 3-D Secure (version 2.x). The version used for a transaction is sent in the `messageVersion` field, for example `2.2.0`. [EMVCo](https://www.emvco.com/emv-technologies/3-d-secure/) recommends version 2.2 or later, and a version 2.4.0 specification is in draft at the time of writing. The application must verify the outcome of the authentication with the payment provider on the server, rather than trusting what the browser returns. Test whether:

- Tampering with, replaying or omitting the authentication result passed back to the application allows the order to complete.
- Completing authentication for a low-value order, and then changing the amount, currency or basket contents before the payment is captured, is still accepted.
- A successful authentication can be reused for a second order.
- Force-browsing the post-authentication return URL (as described in [Breaking Payment Flows](#breaking-payment-flows)) marks the order as paid.
- Client-supplied parameters can request that authentication be skipped or reduced.
- A failed or abandoned authentication challenge can be bypassed by switching payment method or retrying with the same basket.

Some applications receive the 3-D Secure result themselves and forward it to the payment provider, instead of letting the provider run the whole flow. In that case, look for the following fields in requests that pass through the browser. The names vary between providers, and the [Adyen 3D Secure 2 API reference](https://docs.adyen.com/online-payments/3d-secure/api-reference) shows how one provider maps them to the names in the EMVCo specification.

| Field | Meaning |
|-------|---------|
| `transStatus` | Result of the authentication, such as `Y` (authenticated), `A` (authentication attempted), `N` (not authenticated), `U` (authentication could not be performed), `C` (challenge required) or `R` (rejected by the issuer) |
| `authenticationValue` (often called `cavv` or `cryptogram`) | Cryptographic proof of the authentication |
| `eci` | Electronic Commerce Indicator, a code for the authentication result that differs between card schemes |
| `dsTransID` | Transaction identifier assigned by the card scheme's Directory Server |

Change `transStatus` from `N` to `Y` or `A`, and replace the other values with ones captured from an earlier successful payment. The order should not complete in either case.

In the European Union, [Commission Delegated Regulation (EU) 2018/389](https://eur-lex.europa.eu/eli/reg_del/2018/389/oj/eng) defines the SCA rules. Article 5 requires the authentication code to be specific to the amount and the payee, so a change to either one must invalidate it. The regulation also allows payment service providers to skip SCA for some payments, including:

- Payments to a payee on the payer's list of trusted beneficiaries (Article 13).
- Later payments in a recurring series with the same amount and payee (Article 14).
- Remote payments of up to EUR 30, subject to limits on the total amount or number of payments since SCA was last applied (Article 16).
- Corporate payments made through dedicated processes that are not available to consumers (Article 17).
- Remote payments that the payment service provider identifies as low risk (Article 18).

The browser should not be able to choose an exemption. Look for parameters that request one, such as `scaExemption` or `threeDSRequestorChallengeInd` in Adyen integrations, and test whether adding or changing them affects whether a challenge is shown. A missing challenge is not a vulnerability by itself, because the provider or the issuer may have applied a valid exemption.

### Digital Wallets

Wallets such as Google Pay and Apple Pay return a payment token to the website, which the application passes to its back end and on to the payment service provider (see the [Google Pay web overview](https://developers.google.com/pay/api/web/overview)). Test whether the application:

- Takes the amount and currency from the server-side basket rather than from values sent by the client in the wallet payment request.
- Rejects a payment token that has been replayed, or that was generated for a different amount or merchant.
- Treats a client-side "payment succeeded" event as proof of payment, rather than waiting for confirmation from the payment provider.

Wallet flows often bypass the application's own card entry form and its validation, so the price, currency and quantity tests described above should be repeated through this path.

#### Apple Pay Merchant Validation

When the Apple Pay payment sheet opens on a website, the merchant's server must request a session from Apple before the payment can continue. In the Apple Pay JS API, the browser receives a `validationURL` and passes it to the server, which [sends a request to that URL](https://developer.apple.com/documentation/applepayontheweb/requesting-an-apple-pay-payment-session) using its merchant identity certificate. If the server does not restrict the URL, this is a [Server-Side Request Forgery](https://wstg.owasp.org/latest/11-Injection/23-Server-Side_Request_Forgery/) vulnerability.

To test this, start an Apple Pay payment, intercept the request that contains the validation URL, and replace it with a host that you control. The endpoint and parameter names are specific to each application. For example:

```http
POST /api/applepay/validate-merchant HTTP/1.1
Host: www.example.com
Content-Type: application/json

{"validationURL":"https://attacker.example.net/paymentSession"}
```

The application is vulnerable if your host receives a request. Also check whether the response from your host is returned to the browser, as this may make it possible to read the content of internal services.

If the server rejects the URL, test whether the check can be bypassed, for example with `https://apple-pay-gateway.apple.com.attacker.example.net/` or `https://apple-pay-gateway.apple.com@attacker.example.net/`. Apple publishes the [list of domains](https://developer.apple.com/documentation/applepayontheweb/setting-up-your-server) that the server needs to reach, and recommends a strict allow list.

### Discount Codes

If the application supports discount codes, then there are various checks that should be carried out:

- Are the codes easily guessable (TEST, TEST10, SORRY, SORRY10, company name)?
    - If a code has a number in, can more codes be found by increasing the number?
- Is there any brute-force protection?
- Can multiple discount codes be applied at once?
- Can discount codes be applied multiple times?
- Can you [inject wildcard characters](https://wstg.owasp.org/latest/11-Injection/01-SQL_Injection/#sql-wildcard-injection) such as `%` or `*`?
- Are discount codes exposed in the HTML source or hidden `<input>` fields anywhere on the application?

In addition to these, the usual vulnerabilities such as SQL injection should be tested for.

### Breaking Payment Flows

If the checkout or payment process on an application involves multiple stages (such as adding items to a basket, entering discount codes, entering shipping details, and entering billing information), then it may be possible to cause unintended behavior by performing these steps outside of the expected sequence. For example, you could try:

- Modifying the shipping address after the billing details have been entered to reduce shipping costs.
- Removing items after entering shipping details, to avoid a minimum basket value.
- Modifying the contents of the basket after applying a discount code.
- Modifying the contents of a basket after completing the checkout process.

It may also be possible to skip the entire payment process for the transaction. For example, if the application redirects to a third-party payment gateway, the payment flow may be:

- The user enters details on the application.
- The user is redirected to the third-party payment gateway.
- The user enters their card details.
    - If the payment is successful, they are redirected to `success.php` on the application.
    - If the payment is unsuccessful, they are redirected to `failure.php` on the application
- The application updates its order database, and processes the order if it was successful.

Depending on whether the application actually validates that the payment on the gateway was successful, it may be possible to force-browse to the `success.php` page (possibly including a transaction ID if one is required), which would cause the site to process the order as though the payment was successful. Additionally, it may be possible to make repeated requests to the `success.php` page to cause an order to be processed multiple times.

Many payment providers also notify the application of payment events asynchronously using webhooks. If the application does not verify these, it may be possible to mark orders as paid or refunded by sending forged requests to the webhook endpoint. For example, [Stripe](https://docs.stripe.com/webhooks) includes a signature in the `Stripe-Signature` header, which is an HMAC-SHA256 over the payload and a timestamp using a signing secret. Test whether the application:

- Accepts webhook requests with a missing, invalid or truncated signature.
- Accepts a validly signed request that has been replayed after the timestamp tolerance (the default is five minutes in Stripe's libraries) has passed.
- Processes the same event more than once, or processes events out of order (for example, a "paid" event after a "refunded" event).

### Exploiting Transaction Processing Fees

Merchants normally have to pay fees for every transaction processed, which are typically made up of a small fixed fee, and a percentage of the total value. This means that receiving very small payments (such as $0.01) may result in the merchant actually losing money, as the transaction processing fees are greater than the total value of the transaction.

This issue is rarely exploitable on e-commerce sites, as the price of the cheapest item is usually high enough to prevent it. However, if the site allows customers to make payments with arbitrary amounts (such as donations), check that it enforces a sensible minimum value.

### Refunds and Partial Captures

If the application allows refunds, cancellations or partial captures, test whether it is possible to:

- Refund more than the original amount, or refund the same transaction more than once (including with concurrent requests, see [Race Conditions](#race-conditions)).
- Refund an item that was not part of the order, or that was already returned.
- Direct a refund to a different card or account than the one used for the original payment.
- Capture more than the authorized amount, or capture after canceling the order.

### Test Payment Cards

Most payment gateways have a set of defined test card details, which can be used by developers during testing and debugging. These should only be usable on development or sandbox versions of the gateways, but may be accepted on live sites if they have been misconfigured.

Examples of these test details for various payment gateways are listed below:

- [Adyen - Test Card Numbers](https://docs.adyen.com/development-resources/test-cards-and-credentials/test-card-numbers)
- [Globalpay - Test Cards](https://developer.globalpayments.com/resources/test-cards)
- [Stripe - Basic Test Card Numbers](https://docs.stripe.com/testing#cards)
- [Stripe - Regulatory test cards (including 3D Secure authentication)](https://docs.stripe.com/testing#regulatory-cards)

### Logistics

Testing payment functionality on applications can introduce additional complexity, especially if a live site is being tested. Areas that need to be considered include:

- Obtaining test card payment details for the application.
    - If these are not available, then it may be possible to obtain a pre-paid card or an alternative.
- Keeping a record of any orders that are made so that they can be cancelled and refunded.
- Not placing orders that can't be cancelled, or that will cause other actions (such as goods being immediately dispatched from a warehouse).

#### Source Equals Destination

If the source of the transfer is equal to the destination, it may result in simply adding value to the account without any actual transfer occurring. This scenario should be tested to ensure that the application prevents such operations.

#### Two-Step Payments or Transfers

For payments or transfers requiring two steps (initiation and confirmation), ensure that checks are performed during both phases. For example:

- Initiate two separate payments.
- Confirm them individually.

Verify that necessary checks, such as daily limits or balance validations, are performed during the confirmation phase. Failure to do so may lead to negative balances or bypassing limits.

#### Adding Items After Payment Initiation

Test the scenario where a payment is initiated, and items are added to the cart afterward. Confirming the payment may result in marking the added items as paid, which could lead to inconsistencies in the payment process.

#### Multi-Input Systems (Bulk Payments)

In systems that support bulk payments, test scenarios where the total amount remains positive, but individual inputs include negative values. For example:

```plaintext
account_id_1 = $5
account_id_2 = -$4
Total = $1 paid, but $5 credited
```

Ensure that the application correctly handles such cases and prevents exploitation.

### Race Conditions

A race condition occurs when the behavior of an application depends on the timing or sequence of events that are not properly controlled. In payment contexts, this typically manifests when multiple concurrent requests interact with shared state (such as an account balance, an inventory count, or a one-time-use coupon code) without adequate synchronization, allowing an attacker to exploit the time gap between a check and the subsequent action. This is commonly referred to as a Time-of-Check to Time-of-Use (TOCTOU) flaw.

The same flaw is not limited to payments, and the techniques in this section apply to any functionality where the application must remember that something has already happened. Race conditions are particularly impactful in:

- Financial transactions (transfers, payments, withdrawals)
- One-time-use tokens or codes (coupons, gift cards, referral bonuses, password reset and email confirmation links)
- Resource allocation with limited availability (inventory, seats, registrations)
- Limits on attempts or actions (login and MFA attempt counters, votes, invitation quotas, API rate limits)
- State transitions that should happen exactly once (account activation, approval workflows, role changes)
- Objects that are created in several steps, where the object exists for a short time before all of its fields are set

Older guidance treated many of these windows as too small to exploit over the internet, because network jitter spread the requests out. Two techniques changed that. With last-byte synchronization, the client sends each request except its final byte, then sends all the final bytes together. With the single-packet attack, the client sends each HTTP/2 request except its final frame, then sends all the final frames in one TCP packet, so the requests arrive at the server together, reducing the effect of network latency. Both are now built into common testing tools, which makes many races reliable to reproduce.

Race condition testing sends bursts of requests that can create duplicate records, emails or transactions. In addition to the precautions in [Logistics](#logistics), use test accounts and keep bursts small, for example 20 to 30 requests.

#### Sending Requests in Parallel

To test, focus on endpoints where a value is checked and then modified, or where an action should only succeed once. Responses that take noticeably longer than others often involve several database queries or calls to other services, which widens the window. Background jobs, such as sending a confirmation email after a change, also suggest that state is updated in more than one step.

Before testing for the race, send the same request a few times in sequence and note the normal responses. This baseline makes it easier to spot when a parallel burst produces something different.

A simple loop with curl is enough for a first check, but it often spreads the requests out by more than the race window:

```bash
# Send 20 near-concurrent requests to redeem a single-use coupon
for i in $(seq 1 20); do
  curl -s -X POST https://example.com/api/redeem-coupon \
    -H "Cookie: session=USER_SESSION" \
    -H "Content-Type: application/json" \
    -d '{"code":"SINGLE-USE-CODE"}' &
done
wait
```

For more precise timing, use a tool that synchronizes the requests:

- In Burp Suite Repeater, add copies of the request to a tab group and use "Send group in parallel". Over HTTP/2 this uses a single-packet attack. Over HTTP/1.1 it uses last-byte synchronization.
- In [Turbo Intruder](https://github.com/PortSwigger/turbo-intruder), queue the requests behind a gate and release them together. The following script sends 20 copies of the request as a single-packet attack over HTTP/2:

```python
def queueRequests(target, wordlists):
    engine = RequestEngine(endpoint=target.endpoint,
                           concurrentConnections=1,
                           engine=Engine.BURP2)
    for i in range(20):
        engine.queue(target.req, gate='race')
    engine.openGate('race')

def handleResponse(req, interesting):
    table.add(req)
```

If the server only supports HTTP/1.1, use several connections with last-byte synchronization instead, for example `concurrentConnections=20` with the default engine.

#### Payment Scenarios

Common test scenarios include:

- Concurrent Payment Confirmations:
  Initiate multiple confirmation requests (e.g., `POST /confirm-payment`) simultaneously for the same order. This may result in the same order being processed multiple times.

- Callback Replay or Flooding:
  Intercept the gateway's callback request (e.g., to `success.php` or `/payment/callback`) and replay it rapidly in parallel. If the back end lacks proper idempotency checks, this can:
    - Trigger multiple order fulfillment events (e.g., shipping, credits).
    - Mark the same order as "paid" multiple times.
    - Cause balance inflation or inventory errors.

- Balance Operations:
  If an account has 100 credits, send multiple concurrent requests that each spend the full balance. If the total debited exceeds the original balance (e.g., balance goes to -100), the application is vulnerable.

- One-Time-Use Tokens:
  For coupon codes, gift cards or referral bonuses, send multiple concurrent requests that each attempt to use the token. If more than one succeeds, the application fails to atomically invalidate the token.

#### Limit Overrun

Outside payments, choose a function that should only succeed a limited number of times, then send more requests than the limit in a single burst. Examples include:

- Redeeming the same invitation link, password reset link or email confirmation token.
- Guessing a login password or an MFA code, where the account should lock or the code should expire after a few attempts. Send a burst that contains the valid value among many wrong ones and check whether more guesses were accepted than the limit allows.
- Voting, rating or liking the same item more than once.
- Creating more resources than the account's quota allows.

The application is vulnerable if more requests succeed than the limit allows, or if the counter that enforces the limit ends up lower than the number of successful requests.

#### Single-Endpoint State Races

Some functions read the current state, compute something from it and write it back. Sending two different requests to the same endpoint at the same time can mix their effects. For example, send two password reset requests for two different accounts in the same packet, using the same session cookie for both requests, then check whether either reset email contains a token for the other account. Similarly, send two email change requests for the same account and check whether the confirmation link sent to one address confirms the other.

#### Multi-Endpoint Races

Look for two actions that are each safe on their own, but not when they overlap. Common examples:

- Adding an item to a cart while the checkout request for the same cart is being processed (see also [Adding Items After Payment Initiation](#adding-items-after-payment-initiation)).
- Changing the email address of an account while a confirmation or invitation for the old address is being accepted.
- Removing a user from a group while that user uses a permission granted by the group.

Different endpoints may take different times to reach the critical point, so the requests may not line up even when they are sent together. Warm up the connection by sending a harmless request first, and if needed add a short delay before the faster request, then repeat the test several times.

#### Partial Construction

When an object is created in several steps, other requests may see it before it is complete. For example, a registration flow might insert the user record first and generate the API key or confirmation token in a second query. A request that arrives in between can see an empty or default value. Test this by sending the creating request together with requests that use the new object, such as a confirmation request with an empty token, `token=` or a JSON `null`, or an API call with an empty key.

#### Interpreting the Results

A single unexpected response is not proof of a race. Repeat the burst several times and check the final state of the application, not only the responses. Indicators of vulnerability include multiple success responses for a single-use action, negative balances after concurrent debits, resources allocated beyond stated capacity, a counter that does not match the number of successful requests, duplicate side effects (multiple emails, double charges), or an object in a state the workflow should not allow. Error responses in the middle of a burst, such as database deadlocks or unique constraint violations, may indicate concurrent processing or contention even when the test has not yet produced a duplicate, so investigate them alongside the final state of the application.
