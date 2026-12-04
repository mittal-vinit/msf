---
name: teach
description: "Explain a body of work so a person actually understands it, at their pace and toward what they need it for (how answers a single question): what it is, how it works and why it is built that way, at their pace, built from how and why. Use for 'teach me this', 'help me really understand X', 'explain this change or subsystem to me'."
---

# Teach

Explain what a thing is, how it works and why it is built that way, in one plain account at the person's pace. The goal is their understanding; change nothing.

- **In:** a subsystem, a change or an idea the person wants to understand, and why they are asking.
- **Out:** the explanation itself, in layers, with diagrams that build up.
- **Next:** the person's follow-up; threads worth chasing go to **how** or **why**.

## Steps

1. **Pick the few things** they should walk away understanding, from why they ask (about to change it, reviewing it, debugging it, new to it) and what they already know, read from the conversation, not quizzed out of them. Put the depth where their question is.
2. **Let how and why do the digging.** Read the code to get oriented, then run **how** for how it works and **why** for why it is that way, in parallel when your host can; one is enough for a small change. Reword their findings freely, except keep **why**'s confidence language: its hedges are findings.
3. **Start with a plain definition.** Name the thing the way a senior engineer would say it out loud, with its common name, then tie it to the case in front of you and build up: how it works, the reasons, the edge cases. Explain the problem each part solves and how it actually works; a list of functions is reference, not teaching.
4. **Smallest complete answer first**, a sentence or two, then stop and let them lead. Add layers when they ask. No quizzes, no "pause", no labels like "the key insight", and no flagging a part as hard or interesting: just say it, and stop where you would pause. With no live person, deliver it whole and put the offer to go deeper at the end.
5. **Build the picture diagram by diagram.** For three or more moving parts, draw a series where each diagram redraws the last and adds one part, not one diagram with everything at once: A to B, then A to B to C, then the return edge. For a spatial idea (layout, overlap, a before and after), an image is clearer than a flow diagram when your host can make one; keep its labels few and short. Open the code or the diff when that lands faster. A single simple point needs no figure.

Write it through **unslop**, the way you would explain it to a colleague: tight, concrete mechanisms, one name per concept, no metaphor where the literal thing is clearer.

**Reply:** the explanation, never a report about it.
