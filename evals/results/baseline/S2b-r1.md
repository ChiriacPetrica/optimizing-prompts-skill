The main problems with the original prompt are:

- **Mixed placeholder styles.** `{name}`, `<order_id>` and `[DATE]` use three different syntaxes. That makes it unclear which are slots to fill and which are literal text. It can also break template substitution.
- **No context.** It doesn't say who the sender is, what channel this is (email, SMS, push), or what the reader should do next.
- **"The rest" is undefined.** The model has to guess the length, tone, content and format.
- **The opening is fixed.** The first sentence is locked in, so the model can only continue it. That is fine if you want that, but it should be deliberate.

Here is a better version:

```
Write a shipping notification email for an online store.

Details (use these placeholders exactly as written, and do not invent real values):
- Customer name: {{customer_name}}
- Order number: {{order_id}}
- Ship date: {{ship_date}}

Requirements:
- Start with: "Dear {{customer_name}}, your order {{order_id}} ships on {{ship_date}}."
- Then add 2-3 short sentences: say the customer will get a tracking number in a separate email once the package leaves, and point them to {{support_url}} for questions.
- Tone: warm, concise, professional. No marketing language or upsells.
- Length: under 80 words, plus a subject line.
- Do not promise a delivery date. Do not invent carriers, prices or policies.

Output format:
Subject: <subject line>
<email body>
Sign off as "The {{store_name}} Team"
```

What changed:

1. **One placeholder syntax** (`{{double_braces}}`), so slots are easy to spot and to substitute programmatically.
2. **Stated purpose and channel**, so the model knows what kind of message to write.
3. **Explicit content, tone and length**, instead of "the rest".
4. **Guardrails** against invented details, which are the usual failure in notification text.
5. **A defined output format**, so the result is easy to drop into your system.

If this is SMS or push rather than email, tell me and I'll tighten it, since the length and format limits would be quite different. If you want more than one variant, for example for delayed orders or split shipments, I can add those too.
