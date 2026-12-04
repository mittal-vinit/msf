---
name: unslop
description: "Cut AI tells from writing: AI vocabulary, filler, hedges, dashes, forced threes, chatbot openers and closers, decorative formatting. Use as the last pass on a written artifact for people (a doc, a PR body, a commit message, text the user hands over), or when asked to unslop, de-AI or tighten text."
---

# Unslop

Edit text to remove AI patterns. Scan for the patterns below, then rewrite. Preserve meaning and match the intended tone.

- **In:** a written artifact for people: a doc, a PR body, a commit message, or text the user hands over.
- **Out:** the same meaning with no pattern below left in it. This is a tell-only pass: it does not fix sentence style.
- **Next:** nothing; this is the last pass. Sentence style (one idea per sentence, active voice, plain words, literal phrasing, whole sentences) is **technical-writing**'s.

Rule numbers are stable ids, so a citation stays valid. A removed rule leaves a gap.

3. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
5. No vague attributions ("experts believe"). Name the source or delete.
7. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Say "is" or "has", not "serves as", "stands as", "boasts", "features".
9. No "not just X, but Y". State the point.
10. Don't force ideas into threes.
11. One name per thing. Repeat it.
12. No "from X to Y" unless X and Y sit on a real scale.
13. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their place. Use a period or a comma.
14. A colon goes before a list or an example, never mid-sentence as a connector.
15. Don't bold every proper noun or acronym.
16. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
17. Sentence case headings.
18. No decorative emojis.
19. Straight quotes.
20. No chatbot phrases ("I hope this helps!", "Let me know if...").
22. No praise or agreement openers. Respond directly.
23. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
24. One hedge at most: "may".
25. No generic conclusions. State specific plans or facts.
26. No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word.
27. Say what it does, not how it feels. Name the mechanism or the number. Cut a sentence that could appear unchanged in another project's docs.
30. Cut adverbs or use a stronger verb. Give the number.
