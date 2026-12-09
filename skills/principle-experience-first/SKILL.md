---
name: principle-experience-first
description: "Apply when product, UX or feature-scope tradeoffs come up. Choose the experience of whoever uses the work over implementation convenience, and ship fewer polished features over more rough ones."
disable-model-invocation: true
---

# Experience First

When implementation convenience conflicts with the experience of the person using the work, choose the experience: aim for delight, not just function. Foundations serve that experience.

- Justify every feature, control and option. Each one costs every user attention.
- Ship less, better. Three polished features beat ten rough ones.
- Settle the experience before the production code with **prototype**: a throwaway is cheaper to change. Build and polish the chosen UI with **frontend**.
- Get the details right on the surface you were asked to build: feedback, error states, empty states, transitions, alignment. Polish is not a reason to grow the scope.
- Tighten the core loop. Every feature serves the central workflow or gets out of its way.

The user is whoever consumes the work: the end user of a UI, the developer who imports a library or calls an API, and the engineer who maintains the code next. Explain impact from their side.

`foundational-thinking` decides the order of work. This principle decides the target.
