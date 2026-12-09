---
name: frontend
description: "Build and review user interfaces that look made for their product and feel right to use: components and state, the design system, layout, type, color, copy, motion, every state from empty to error, worst-case data, accessibility and mobile feel, checked by looking at the rendered result. Use when building, changing, redesigning, polishing or reviewing UI (pages, components, dashboards, forms, landing pages), when a UI looks generic, templated or AI-made, when an animation feels off, or for 'design review this screen', 'make this feel better', 'harden this UI'."
---

# Frontend

Build interfaces a good product team would ship: clear about what they are for, consistent with the system they live in, finished in every state, usable by everyone, and alive in the small details users feel without noticing. Then prove it by looking at the rendered result.

- **In:** a UI to build or change (a ticket, a spec, a described screen, a picked prototype variant), or a UI to review.
- **Out:** the UI built through the project's own components and tokens, with every state, worst-case data and accessibility handled and seen rendered at the widths it ships at; for a review, findings as a table.
- **Next:** **browser-testing** for a deployed build's QA, **e2e-testing** to pin a key flow, **verify** before a PR. Taste corrections that repeat go to **correct**.

## Rules

- **The brief and the existing system win.** Honor the product's design system, tokens, components, brand and any pinned aesthetic, even over the guidance here, except items marked **never**, which hold regardless. Redirecting a clear brief toward your own taste is a failure.
- **Refine preserves; redesign replaces.** A refinement keeps the identity, behavior, copy and everything outside its scope. A redesign keeps the product's truth, content and function, and treats the old look as something to replace, not polish. Never split the difference. Ask before changing factual copy or adding claims.
- **Fit the surface's job** (step 2). A dashboard earns precision and restraint; a launch page earns a point of view.
- **Real content, never filler.** Real copy, data shaped like production data, real product UI and photographs. No lorem ipsum, invented metrics or testimonials, or a generic dashboard standing in for the product. Label anything illustrative.
- **Look before you call it done.** Render it and look at the widths it ships at. Code that compiles is not a UI that works. Fix everything one look shows, then look again, until one full pass at every width finds nothing new; list what remains.
- **Finish the job.** Every state, every breakpoint, every interactive element. The only gaps allowed are assets the user must supply, listed in the reply.

## Steps

### 1. Read the context

Before any edit, find what the project already decided: the design system or component library in use (check the dependency manifest and the components folder), tokens (CSS variables, a theme file, a utility-class config), any design doc (`DESIGN.md`, a style guide, Storybook), and two or three existing screens near the one you are touching. New UI reuses what exists; a new component, token or library needs a reason. With no system at all, set a small one first (structure.md, Design system).

### 2. Name the surface's job

Pick one, from the screen being built, not the whole product, and let it set the ambition:

| Job | Examples | Ambition shows as |
|---|---|---|
| **Operate**: the user completes a task | app screens, dashboards, settings, admin, forms | precision, scannability, consistency, density that fits the task; familiar patterns earn their place |
| **Read**: the user understands something | docs, articles, help, changelogs | structure for comprehension, measure, hierarchy, quiet chrome |
| **Persuade**: the user decides and acts | landing, pricing, marketing, signup | a clear point of view, one main action per screen, real imagery, one authored moment |
| **Experience**: the user is inside the work | portfolios, galleries, showcases, games | the work leads, chrome recedes, motion and composition may carry the voice |

### 3. Build

Follow [structure.md](structure.md): component boundaries, where state lives, the system's tokens, the right library for a solved problem. Build accessibility in as you go ([accessibility.md](accessibility.md), Build it in): semantic elements first, keyboard and focus, labels, contrast. Write UI copy in the product's own words (craft.md, Copy).

### 4. Hold the craft floor

Before and during every UI edit, apply [craft.md](craft.md): spacing, type, color, depth, browser surfaces, copy, and the refuse list of generic patterns. It holds mechanics, not taste: once every check passes, spend the remaining effort on the surface's job.

### 5. Finish every state and break it

Follow [harden.md](harden.md): default, hover, focus, active, disabled, loading, empty, error, success; then feed it worst-case data (long names, unbreakable strings, non-Latin text, zero and huge counts, slow network) and fix what breaks. Fix layout shift at the cause. On a phone-facing surface, apply its Mobile section.

### 6. Add motion only where it earns it

Follow [motion.md](motion.md) for any animation: whether it should exist at all (frequency and purpose), easing, duration, interruptibility, performance and reduced motion. Removing a needless animation is as much a fix as adding one.

### 7. Look at it

Render it and look, with the browser tool your host provides (**browser-testing**, The DevTools Debugging Workflow and Screenshot-Based Verification), at 1440, 1024, 768 and 390 px wide plus any width the product targets. In each look check together: the craft floor, every state you can trigger, keyboard-only use, worst-case data, the console clean, and nothing overflowing or shifting. When the app cannot run, say so and check what you can (component stories, screenshots, the rendered HTML), marking the rest not checked. Stop when one full pass finds nothing new.

## Review a UI

When asked to review or critique a screen, a component or a UI diff, follow [review.md](review.md): it scores the experience against usability heuristics, checks the craft floor, accessibility and motion, and reports each finding as a row with before, after and why. Review changes nothing unless asked to fix.

## Reply

What you built or changed and where; the surface's job you chose; each check from step 7 with what you saw (or "not checked" and why); assets the user must supply; and any system gap you filled (a new token or component) with its reason.

---

Parts of this file are adapted from a third-party project licensed under Apache-2.0 and were modified for msf. See THIRD_PARTY_NOTICES.md.
