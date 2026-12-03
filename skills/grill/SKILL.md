---
name: grill
description: "Interview the user until you share one understanding of a plan, idea or request: restate their goal, then ask every open decision in rounds, each with your recommended answer, recording settled terms and decisions as you go. Use when the user says 'grill me', 'stress-test this', 'are we sure?', 'interview me', 'in your own words', or wants a plan or design sharpened before a spec."
---

# Grill

Reach one shared understanding with the user before anything gets written down or built. Facts are yours to find. Decisions are the user's.

- **In:** a plan, idea or request, and a user in the session.
- **Out:** the user's confirmation that you share their understanding, a list of the decisions made, and new terms and hard-to-reverse decisions recorded by **domain-modeling**.
- **Next:** **spec**, or **tickets** directly when the work is already clear, or the map in **tickets** when it is too big for one session.

Grilling needs a person answering. When nobody is (an unattended run, a scheduled job), do not answer your own questions: write the open decisions down as blockers in your reply or the PR, with your recommended answer for each.

## 1. Restate

Say in your own words what the user wants and why, in two or three sentences, with how confident you are and what you are missing:

```
GOAL: <what they want, and the problem behind it>
CONFIDENCE: ~40%. Missing: who uses it, what success looks like.
```

Listen for the gap between what was asked and what is wanted. "A dashboard" may mean "a way to answer one question in standup". If the restatement is wrong, the user corrects it before any question round.

## 2. Map the decisions

Treat the work as a tree of decisions: each one opens the decisions that hang off it. The **frontier** is every decision whose prerequisites are settled, the questions you can ask now without guessing at answers you have not heard.

Before you ask, look up every fact you can (code, docs, the tracker, `.msf/project.md`). Never ask the user something you could find yourself. If a lookup is slow, start it and ask the questions that do not depend on it.

## 3. Ask in rounds

Ask the whole frontier in one round. Number each question, give your recommended answer, and word it so "yes" accepts the recommendation:

```
❓ **Q1** - **<title>**: <the question, with the options when there are several>

➡️ <your recommended answer, and why>

---

❓ **Q2** - ...
```

A question whose answer depends on another question in the same round belongs to a later round. Then wait.

After each round, settled decisions push the frontier out. Recompute it and ask the next round. Guess against your own expectation now and then: a polite user agreeing to be agreeable looks the same as real agreement.

## 4. Record as you go

When a term gets a settled meaning, or a decision would be hard to reverse, follow **domain-modeling**: it writes `GLOSSARY.md` and ADRs where `.msf/domain.md` says they live.

## 5. Finish

The grill is done when the frontier is empty: every branch visited and nothing left silently assumed. Give the decisions in one list and ask the user to confirm that it is the shared understanding. Do not act on it before they confirm. This is a human gate.
