```
Write a shipping notification email to a customer. Begin with this opening line, exactly as written: "Dear {name}, your order <order_id> ships on [DATE]."

Then add, in this order:
1. One sentence saying the customer will get a tracking number once the order has shipped.
2. One sentence saying where to find order details or contact support if something looks wrong.
3. A courteous sign-off.

Keep it under 100 words, in a friendly but formal register, with no slang or exclamation marks. Do not invent prices, carrier names, tracking numbers, delivery dates or links. Output only the email text.
```

**Changes**
- Kept the opening line and its placeholders `{name}`, `<order_id>` and `[DATE]` verbatim. Replaced "write the rest" with an ordered structure (tracking, support, sign-off), a length cap and a tone, so the result is predictable.
- Added a rule against inventing prices, carriers, tracking numbers, dates or links, and a rule to output only the email, so the model does not add details it does not have.
- Assumed: a customer-facing email, under 100 words, friendly but formal tone, no subject line.
