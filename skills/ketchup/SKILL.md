---
name: ketchup
description: "Catch the user up on what changed in this session since their last message, in plain words and small pictures, and list every decision waiting on them with your pick, so they can decide from the reply alone. Use for 'ketchup', 'catch me up', 'what did I miss', or when the user returns after unattended work."
---

# Ketchup

Catch the user up on what changed since the last message they wrote, so they understand each change, then lay out every call waiting on them so they can make it from the reply alone.

- **In:** this session since the user's last message: your work, worker results, messages from others in it.
- **Out:** one reply: what waits on the user, what happened (pictures first), and each action item with your pick.
- **Next:** the user's calls; then the work they unblock.

This turn is read-only: change no code, start no job, post nothing. Check the current state of each PR, CI run or worker it mentions, and each number against its source; say when you correct one. Notifications and worker results are not messages from the user: "since their last message" means since the last thing they typed, and assume they remember that and nothing after it. The msf core's reply rules still hold: label what was measured, inferred or guessed, and say what you did not verify.

## What counts

An **action item** is a call only the user can make: a product choice, an approval, anything on the msf core's ask-first list (merge, deploy, a message to people), access you lack. Include any still waiting, even one raised before their last message. Work you can still do yourself is not an action item; never invent one. For each, gather its link, what it changes for users, the evidence behind your pick, its risk and your pick. Write "unknown" for a fact you lack.

## The reply

Plain words, short sentences, the way one person catches another up. Say what changed for the user, not how: "the tests pass", not "CI is green". Leave out hashes, paths, commands and counts unless the user needs them for a call, and name each PR or worker in words the user knows. Run it through **unslop**.

1. **One sentence** naming what waits on the user, or that nothing does. If nothing happened and nothing waits, say so and stop.
2. **What happened**, under 100 words not counting pictures. Pictures first: screenshots or videos the work produced, then a diagram that explains a change. Then one bullet per thing the user asked for: what came of it, and done, running, failed or not checked. Each line stays true read alone, and nothing waiting on the user is marked done. Then at most three lines that change what the user knows or must do, and one line of work left that you can do yourself.
3. **Action items**, about 30 words each, riskiest first. Ask the call (merge, approve, pick) and give your pick, including anything that must happen first or cannot be undone. One item: the call, your pick, what it changes for users, the evidence, the risk. Several items under one call: the call and pick once, then a bullet per item. A choice between options: each option with what it gets and what it costs. Give the risk even when low. Never cut an item or shrink it to a count or a link to save words.

## Pictures

A picture is a screenshot, a video, a diagram or a chart; a Markdown table is not. Draw one when something is easier to see than to read: how a system works, a PR stack with each state, a before and after, options side by side. Never draw a status list or boxes with nothing connecting them, and never give a fact twice. At most six boxes with at most eight words each. Never invent a number or draw a screen you did not capture; mark a visible change with no screenshot "No screenshot yet".
