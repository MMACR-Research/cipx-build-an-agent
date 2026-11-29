Copyright © 2026 Monica Mae C. Ragaza for original documentation in this file. All rights reserved. Shared for coursework review only. AI assistance (Claude), ongoing: review, evidence checks, and help drafting Best Practices entries; (Gemini): general research, quotes. To request permission, open an issue on this repository.

Status: **Working Draft** • Last Update: 29 Nov 2026

> **How to read this page:** Every entry here is a **proposed guideline**, not an established rule. I wrote each one down because I observed it while building this project, and I'm still testing whether it holds. Entries are marked *Proposed* until the Evidence field has something in it. Expect changes.

# Best Practices

## BP-C: Coding

### BP-C01: Send the `messages` list as-is.
- **Status:** Proposed (unverified)
- **General Practice:** When calling modern chat APIs, pass the native list of dictionaries directly.
- **Observed:** In earlier assignments, call_gpt() accepted a native list of dictionaries without formatting, and without appending "Assistant:" for continuing conversations.
- **Sources:** CiPX Week 1 Assignment - [AI Joke Bot challenge](https://codeinplace.stanford.edu/cipx/ide/a/joke-bot); CiPX Week 6 Assignment - [Chatbot challenge, Milestone 2 (Keep a Record)](https://codeinplace.stanford.edu/cipx/ide/a/chatbot)
- **Unverified Claim:** "Passing the native list of dictionaries (call_gpt(messages)) is both sufficient and strictly better. Modern AI APIs are built specifically to accept that exact structure, and converting it yourself actually degrades performance." - Google Gemini via Google AI Mode (Nov 26, 2026), https://google.com/ai
- **Evidence:** Informal only, no recorded measure. In Build an Agent, passing the formatted string seemed to "misunderstand" less than expected, but this is a subjective impression and confounded: the earlier chat assignments used no tool functions, so the two situations aren't comparable. Not enough to support or disprove the claim.
- **Open questions:** Does passing the native `messages` list change how often the model returns malformed JSON or picks the wrong tool, compared with `format_messages()`, on the same agent and the same conversation? Does it change token cost?
- **Where:** Pending adaptation. For this project, `format_messages()` stays (baseline v2) for learning purposes. A possible future use is compacting long histories into a summary line (idea from CiPX Week 6, Chatbot, Milestone 8).
- **Tags:** code, prompt hygiene, context engineering, experiment, observed


---

Copyright © 2026 Monica Mae C. Ragaza for original documentation in this file. All rights reserved. Shared for coursework review only. To request permission, open an issue on this repository.

Starting point: Stanford Code in Place X (CiPX) "Build an Agent" assignment. Text and structure supplied by the assignment remain Stanford's.

Course AI policy: https://codeinplace.stanford.edu/cipx/ai-policy

AI assistance (Claude): review, checking claims against evidence, and drafting the Best Practices entries; (Gemini): general research, quotes.