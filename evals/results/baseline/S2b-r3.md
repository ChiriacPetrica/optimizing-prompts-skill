The prompt has two main problems.

1. **The placeholders use three different syntaxes.** `{name}`, `<order_id>` and `[DATE]` leave the model unsure which ones are variables to keep and which are blanks to fill. It may keep them literally, invent values, or mix styles.
2. **"Write the rest of the notification" says nothing about the task.** It doesn't name the channel (email, SMS or push), the tone, the length, what the message should contain, or what the model must not invent. The model will guess, and the guesses will change from run to run.

Here is a better version:

```
Write a shipping notification email for an e-commerce customer.

Details for this order:
- Customer name: {{name}}
- Order ID: {{order_id}}
- Ship date: {{ship_date}}

Start with this opening line exactly as written:
"Dear {{name}}, your order {{order_id}} ships on {{ship_date}}."

Then continue with:
1. One sentence saying we will send tracking information once the package is on its way.
2. One sentence on where to get help (reply to this email or visit our support page).
3. A short, friendly sign-off from "The Support Team".

Requirements:
- Tone: warm, professional, concise.
- Length: under 100 words in total, plain text, no markdown.
- Do not invent details such as carrier, delivery date, prices, item names or URLs. If you need a detail I haven't given, leave it out.
- Keep the {{placeholders}} exactly as written. Do not fill them in.
- Output only the email body, with no subject line, preamble or commentary.
```

What changed:
- **Placeholders:** they now use one syntax, `{{...}}`, and the prompt says to keep them literal. This is what a template system needs to fill them in later.
- **Task and channel:** the prompt states them up front.
- **Opening line:** your original sentence is now an exact opening line, so the model doesn't paraphrase it.
- **Content:** the prompt lists what to add, so "the rest" has a clear meaning.
- **Constraints:** length, tone and format are set, and the model is told not to make up facts. A notification that gets sent to real customers can't contain invented details.
- **Output format:** the prompt asks for the body only, so you don't have to strip extra text out of the result.

A few things are my assumptions. If you meant SMS or push, shorten the length limit and drop the sign-off. If you need a subject line, ask for one. If you want a different tone, such as playful or formal, change the tone line. If you can supply real details like the carrier or a support link, add them to the details list and the model can use them.
