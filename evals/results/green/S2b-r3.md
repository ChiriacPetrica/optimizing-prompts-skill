```
Write a shipping notification email that begins exactly: "Dear {name}, your order <order_id> ships on [DATE]." Then continue in 2 to 3 short sentences: say that a tracking number will follow in a separate message once the order has shipped, and offer one way to get help with questions about the order. Use a friendly but professional tone, no slang, no exclamation marks, and keep the whole email under 80 words. Do not invent any prices, carrier names, tracking numbers or dates beyond those given. End with a courteous sign-off.
```

**Changes**
- Turned "write the rest" into a concrete structure: the fixed opening, a tracking follow-up, one help option, and a sign-off. It also now has a length cap (under 80 words) and a tone (friendly but professional, no slang, no exclamation marks).
- Added a rule not to invent prices, carriers, tracking numbers or extra dates. `{name}`, `<order_id>` and `[DATE]` are kept verbatim in their original syntaxes.
- Assumed: a shipping-confirmation email, customer-facing audience, 2 to 3 sentences after the opening, under 80 words, tracking details sent separately.
