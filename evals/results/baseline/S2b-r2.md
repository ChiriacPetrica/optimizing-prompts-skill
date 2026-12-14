Here's a stronger version. The main problems with the original were that it mixed three placeholder styles (`{name}`, `<order_id>`, `[DATE]`), so it's unclear which ones are meant to be filled in later. It also gave no context about who is writing, which channel it is, what tone to use, or what the rest of the notification should contain.

**Improved prompt**

```
You are writing a shipping-confirmation email for an online store called {{store_name}}.

Write the full email body, starting from this opening line (keep it as is):

"Dear {{customer_name}}, your order {{order_id}} ships on {{ship_date}}."

Then continue with:
1. One sentence of reassurance that the order is on track.
2. What happens next: a tracking link will be emailed once the carrier scans the package. Do not invent a tracking number or a delivery date.
3. How to reach support ({{support_email}}) if they need to change or cancel the order.
4. A short sign-off from the {{store_name}} team.

Requirements:
- Tone: friendly, plain, professional. No exclamation marks, no marketing language.
- Length: 60 to 90 words after the opening line.
- Keep every {{placeholder}} exactly as written so my system can fill them in. Do not replace them with example values.
- Output only the email body, with no subject line and no commentary.
```

**What changed and why**

- **One placeholder style.** Everything uses `{{double_braces}}` with descriptive names, so a template engine can fill them reliably and the model won't guess which ones are real.
- **Context added.** The model now knows it is writing a shipping email for a store, so it doesn't have to guess the channel or purpose.
- **"The rest of the notification" is spelled out.** The vague instruction is now a short list of what to include, and a "don't invent tracking numbers or dates" rule guards against made-up details.
- **Tone and length set.** Without them, you'll get inconsistent output from run to run.
- **Placeholders protected.** The prompt says to keep them literal, since models sometimes "helpfully" replace them with sample data.
- **Output format fixed.** "Only the email body" makes the result easy to drop into your pipeline.

If this is for SMS or a push notification instead of email, tell me and I'll tighten it (for example, a 160-character limit, no sign-off). If you have a brand voice or a sample notification you like, adding one example would improve consistency further.
