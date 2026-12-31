---
name: medusa-providers
description: >-
  Build or review a custom Medusa v2 payment or fulfillment module provider: `AbstractPaymentProvider`,
  `AbstractFulfillmentProviderService`, provider registration and ids, payment session `data`,
  webhooks and signature checks, deferred authorization, refunds and idempotency, calculated
  shipping prices, labels. Use when integrating a payment gateway, PSP, carrier or shipping-rate API
  with Medusa, or when a provider is missing at checkout, `/hooks/payment/...` returns 400, an order
  is not created after payment, amounts are off by 100, or a shipping rate error blocks the cart.
  Not for configuring the official Stripe or Adyen providers.
---

# Medusa v2 payment and fulfillment providers

Verified 2026-12-31 against Medusa **v2.25.9** (documentation and `develop` source). Statements
marked *(source)* come from Medusa's code rather than its documentation.

A provider only talks to the third party. The Payment and Fulfillment modules own sessions,
payments, fulfillments and their records; a provider that writes those records itself fights them.

## Registration, common to both

| | Payment | Fulfillment |
|---|---|---|
| Base class, from `@medusajs/framework/utils` | `AbstractPaymentProvider<Options>` | `AbstractFulfillmentProviderService` |
| Constructor | `super(container, options)` | `super()` |
| Definition in `index.ts` | `ModuleProvider(Modules.PAYMENT, { services: [Service] })` | `ModuleProvider(Modules.FULFILLMENT, { services: [Service] })` |
| Parent in `medusa-config.ts` | `@medusajs/medusa/payment` | `@medusajs/medusa/fulfillment` |
| Stored id | `pp_{identifier}_{id}` | `fp_{identifier}_{id}` |
| Enable in Admin | on the **region** | on the **location**, then add a shipping option |

`identifier` is the class's `static identifier`; `id` is the value in `medusa-config.ts`. Both are
persisted in records, so treat them as permanent: renaming either creates a new provider and leaves
existing sessions and shipping options pointing at the old one.

```ts
// medusa-config.ts
modules: [
  {
    resolve: "@medusajs/medusa/payment",
    options: {
      providers: [{
        resolve: "./src/modules/my-payment", // plugin: "<plugin-name>/providers/my-payment"
        id: "my-payment",
        options: { apiKey: process.env.MY_PAYMENT_API_KEY },
      }],
    },
  },
]
```

- Declaring the fulfillment module yourself: keep the default provider in the list
  (`resolve: "@medusajs/medusa/fulfillment-manual"`, `id: "manual"`).
- Removing a provider from the config sets its record's `is_enabled` to `false`. It does not delete it.
- Implement `static validateOptions(options)` on payment providers and throw when a key is missing,
  so a misconfigured deployment fails at startup rather than at checkout.

## Payment provider

### Methods

Abstract, so all are required *(source)*: `initiatePayment`, `updatePayment`, `deletePayment`,
`authorizePayment`, `capturePayment`, `cancelPayment`, `refundPayment`, `retrievePayment`,
`getPaymentStatus`, `getWebhookActionAndData`.

Optional, for saved payment methods: `createAccountHolder`, `updateAccountHolder`,
`retrieveAccountHolder`, `deleteAccountHolder`, `listPaymentMethods`, `savePaymentMethod`,
`deletePaymentMethod` (v2.16.0+).

Each takes one input object and returns `{ data, ... }`. Throw on failure.

### `data` is the only state, and part of it is public

| Method | Receives | Its returned `data` becomes |
|---|---|---|
| `initiatePayment` | client input, plus `session_id` *(source)* | `PaymentSession.data` |
| `authorizePayment` | `PaymentSession.data` | `Payment.data` |
| `capturePayment`, `refundPayment`, `cancelPayment` | `Payment.data` | the new `Payment.data` |

- **Session `data` is readable by the storefront.** A client token belongs there. An API key, or a
  raw gateway response containing one, does not. The documentation's example returns the whole
  response; return chosen fields instead.
- **Always carry the external id forward.** A method that returns `data` without it leaves the next
  call with nothing to act on.
- **Input `data` combines client input with stored data.** Take amount, currency and customer from
  `amount`, `currency_code` and `context`, which the client does not supply directly. In
  `initiatePayment`, never reuse a client-supplied gateway id or spread `input.data` into the gateway
  request or the returned `data`; allowlist fields. Before returning `authorized` or `captured`,
  check that the gateway object's amount, currency and `session_id` metadata match this session.
  When a method's input lacks those values, compare against ones that `initiatePayment` and
  `updatePayment` saved in the returned `data`.

### Amounts

Medusa amounts are in the major unit: `49.99` means 49.99. Convert for a gateway that expects minor
units, in **both** directions, including the webhook. The conversion depends on the currency; a
fixed `* 100` is wrong for zero-decimal currencies. The official Stripe provider keeps a helper pair
for this (`getSmallestUnit`, `getAmountFromSmallestUnit`).

### Statuses

`authorizePayment` and `getPaymentStatus` return one of `authorized`, `captured`, `pending`,
`requires_more`, `error`, `canceled`, `pending_authorization`.

- **`captured`** from `authorizePayment`: Medusa creates the payment and records the capture without
  calling `capturePayment` *(source)*. Use it for auto-capture gateways.
- **`requires_more`**: the customer must act, for example 3-D Secure. Authorization throws and the
  cart is not completed.
- **`pending_authorization`** (v2.17.2+): for boleto, bank transfer, payment links. The order **is**
  created with an awaiting payment status and no `Payment` record. Authorization runs again on a
  webhook or a manual check in Admin, so the method must be safe to call repeatedly.

Return `authorized` only after asking the gateway. The session's `data` shows what was true earlier.

### Webhooks

Endpoint, built in: `POST /hooks/payment/{identifier}_{id}`. The `pp_`-prefixed form works only from
v2.21.2. Do not write your own route for this.

The route **does not verify the request**. It responds 200, emits an event, and a subscriber calls
your `getWebhookActionAndData` about 5 seconds later (`webhook_delay`), with up to 3 attempts
(`webhook_retries`; retries need an event module that supports them, such as Redis).

Therefore `getWebhookActionAndData({ data, rawData, headers })` must:

1. **Verify the signature first, over `rawData`.** `data` is the parsed body, and re-serializing it
   changes bytes. Anyone can post to this URL, so an unverified handler lets a stranger mark an
   order as paid. The reference page's example omits this step; the official Stripe provider does it.
2. **Throw on a bad signature.** Do not wrap verification in a `catch` that returns an action.
3. **Return `session_id` and `amount`** (major units). Put Medusa's session id into the gateway's
   metadata in `initiatePayment` (`input.data.session_id`), because this is how it comes back.
4. **Return `{ action: "not_supported" }`** for unknown events and events without your session id,
   such as those from another system on the same gateway account.

```ts
async getWebhookActionAndData(
  { rawData, headers }: ProviderWebhookPayload["payload"]
): Promise<WebhookActionResult> {
  const event = this.client.verifyWebhook(rawData, headers["x-signature"]) // throws if invalid
  const session_id = event.metadata?.session_id
  if (!session_id) {
    return { action: "not_supported" }
  }
  const data = { session_id, amount: fromMinorUnit(event.amount, event.currency) }
  switch (event.type) {
    case "payment.authorized": return { action: "authorized", data }
    case "payment.captured": return { action: "captured", data }
    default: return { action: "not_supported" }
  }
}
```

`client`, its event shape and `fromMinorUnit` are placeholders for the gateway SDK and your helper.

Only `authorized` and `captured` change anything. The built-in subscriber ignores `failed`,
`canceled`, `pending`, `requires_more` and `pending_authorization` *(source)*. To react to those,
add your own subscriber on `payment.webhook_received`, and verify the signature there as well.

Medusa completes the cart from the webhook when the customer never returned from the gateway, and it
handles duplicate deliveries. Failures emit `payment.webhook_failed` (v2.24.0+), once per attempt.
Subscribe to it: the gateway already received a 200 and will not retry.

### Idempotency and refunds

Forward `context.idempotency_key` to the gateway on every mutating call. Medusa supplies one for
session creation, authorization, capture and refund *(source)*.

- A payment can be refunded several times with different amounts. Use `input.amount`, not the total.
- A caller that may retry a refund passes its own `idempotency_key` to `refundPaymentWorkflow`
  (v2.22.0+). Without it, each attempt is a new refund and the customer can be paid twice.
- Treat "already captured", "already canceled" and "already refunded" gateway errors as success, as
  the Stripe provider does.

## Fulfillment provider

The base class is not abstract. A method you skip compiles and then throws
`<method> must be overridden by the child class` when first called *(source)*.

| Method | Called when | Return |
|---|---|---|
| `getFulfillmentOptions` | admin creates a shipping option | `[{ id, name, ... }]`; the chosen object becomes the option's `data` |
| `validateOption(data)` | documented as option creation, but no core workflow calls it *(source)* | boolean |
| `canCalculate(data)` | a `calculated` option is created | boolean; `false` blocks creation |
| `validateFulfillmentData(optionData, data, context)` | shipping method is added to the cart | the shipping method's `data` |
| `calculatePrice(optionData, data, context)` | see below | `{ calculated_amount, is_calculated_price_tax_inclusive }` |
| `createFulfillment(data, items, order, fulfillment, additionalData?)` | admin fulfills | `{ data, labels }` |
| `createReturnFulfillment(fulfillment)` | return is fulfilled | `{ data, labels }` |
| `cancelFulfillment(data)` | fulfillment is canceled | anything |

Do not rely on `validateOption` to stop a bad option: check the option's `data` again in
`validateFulfillmentData` and `createFulfillment`.

The document getters have defaults, except `retrieveDocuments`, which throws *(source)*.

**`calculatePrice` runs on the checkout path.** It is called when options are listed, when the method
is added, and on every cart refresh, which means most cart changes. If it throws or returns no
`calculated_amount`, that cart operation fails and the customer cannot check out. So:

- set a short timeout on the carrier call;
- cache by destination, items and service;
- decide the fallback with the business: a default rate keeps checkout open, a thrown error closes it.

The price is not recalculated at order completion. The last stored price is charged.

**Return `labels` as well as `data`.** `labels` entries are `{ tracking_number, tracking_url,
label_url }` and create the tracking records in Medusa. The reference example returns only `data`,
but the type requires both; use `labels: []` when there are none *(source)*.

**`createFulfillment` buys something.** Send the fulfillment's `id` as the carrier's external
reference or idempotency key, and store the carrier's shipment id in `data`, since
`cancelFulfillment` receives only that object.

To pass extra context such as a contract number to `calculatePrice`, consume the
`setCalculatedShippingPricingContext` hook (v2.20.0+). Several workflows expose it, and each needs
its own handler.

## Before calling it done

- [ ] Real sandbox run: pay, capture, partial refund, second partial refund, cancel before capture
- [ ] Webhook with a wrong signature leaves the order unchanged
- [ ] Same webhook delivered twice captures once
- [ ] Customer closes the tab after paying; the webhook still creates the order
- [ ] One zero-decimal currency, if the store sells in one
- [ ] Carrier API down: checkout behaves as the business decided
- [ ] No secret in `PaymentSession.data`: read it through the store API and look

Related: the third-party skills `building-with-medusa` (modules, workflows) and the library's
`webhook-ingestion-hardening` and `medusa-testing`.

## Sources

Opened 2026-12-31.

- https://docs.medusajs.com/resources/references/payment/provider
- https://docs.medusajs.com/resources/commerce-modules/payment/webhook-events
- https://docs.medusajs.com/resources/commerce-modules/payment/payment-provider
- https://docs.medusajs.com/resources/commerce-modules/payment/payment-flow
- https://docs.medusajs.com/resources/references/fulfillment/provider
- https://docs.medusajs.com/resources/commerce-modules/fulfillment/fulfillment-provider
- https://docs.medusajs.com/resources/commerce-modules/fulfillment/shipping-option
- https://github.com/medusajs/medusa at `15f04e74b171`:
  `packages/core/utils/src/payment/abstract-payment-provider.ts`, `packages/core/utils/src/fulfillment/provider.ts`,
  `packages/core/types/src/fulfillment/provider.ts`, `packages/modules/payment/src/services/payment-module.ts`,
  `packages/medusa/src/api/hooks/payment/`, `packages/medusa/src/subscribers/payment-webhook.ts`,
  `packages/modules/providers/payment-stripe/src/core/stripe-base.ts`
