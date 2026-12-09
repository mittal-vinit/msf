# Accessibility

Part of **frontend**. Target WCAG 2.2 AA. Build it in while writing the UI; then audit, because automated tools catch only about a third of problems.

## Build it in

**Semantics first, ARIA second.** A native element brings keyboard support, focus, roles and states for free; ARIA only describes, it adds no behavior.

- Clickable things are `<button>` (does something) or `<a href>` (goes somewhere). Never a `<div onClick>`.
- One `<h1>` per page, headings in order without skipped levels, landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`) so screen-reader users can jump.
- Lists are `<ul>` or `<ol>`; tabular data is a `<table>` with `<th scope>`; forms use `<form>`, `<fieldset>` and `<legend>` for groups.
- Set `lang` on `<html>` and on any passage in another language.

**Keyboard.** Everything that works with a mouse works with a keyboard.

- Tab order follows the visual order; no positive `tabindex`.
- Enter and Space activate buttons; Escape closes dialogs, menus and popovers; arrow keys move within menus, tabs, listboxes, grids and radio groups (one tab stop per widget, arrows inside).
- No keyboard traps, except a modal, which traps focus on purpose and releases it on close.
- A "Skip to content" link first on pages with repeated navigation.

**Focus.**

- A visible focus indicator on every interactive element, at least 3:1 against its background, styled with `:focus-visible` so mouse clicks do not show it needlessly. Never `outline: none` without a replacement.
- Opening a dialog moves focus into it; closing returns focus to the element that opened it.
- After a route change in a single-page app, move focus to the new page's heading or main region and update the document title.
- Focused elements are never hidden behind sticky headers or footers.

**Names, labels and descriptions.**

- Every input has a visible `<label>` (a placeholder is not a label). Required fields are marked in text, not only by color or an asterisk alone.
- Icon-only buttons have an accessible name (`aria-label` or visually hidden text).
- Images: informative ones get `alt` describing their content or purpose; decorative ones get `alt=""`.
- Links make sense out of context: "Read the pricing guide", not "Click here".
- Errors are linked to their field (`aria-describedby`), announced, and say how to fix the value; on submit, move focus to the first error or an error summary.

**Dynamic content.**

- Status messages (saved, results updated, toast text) go in a polite live region (`role="status"` or `aria-live="polite"`); urgent errors use `role="alert"`. The region exists before its text changes.
- State is exposed: `aria-expanded` on disclosure triggers, `aria-selected` on tabs, `aria-current="page"` on the active nav link, `aria-pressed` on toggle buttons, `aria-busy` while a region loads.
- Custom widgets (combobox, tabs, menu, tree, slider) follow the WAI-ARIA Authoring Practices patterns; better, use a primitives library that already does (structure.md, Libraries).

**Visual.**

- Contrast per craft.md: 4.5:1 text, 3:1 large text and UI parts, in every state and both themes.
- Never color alone for meaning; add text, an icon or a pattern.
- Content reflows at 320 px wide and at 200% zoom without horizontal scrolling (except data tables, maps and similar).
- Target size at least 24 by 24 px (44 by 44 for primary touch controls), or enough spacing.
- Respect `prefers-reduced-motion` (motion.md) and `forced-colors: active` (borders and focus still visible in high-contrast mode).

## Audit

1. **Automated pass.** Run axe-core against each changed page or component: through the browser tool (**browser-testing**, Accessibility Verification with DevTools), the project's own test integration (an axe plugin for the unit or end-to-end runner), or a pinned CLI version, never an unpinned download. Inspect each violation in the browser to rule out false positives. A clean run is necessary, never sufficient: never report "accessible" from it alone.
2. **Keyboard pass.** Unplug the mouse in your head: Tab through every interactive element (can you always see where you are?), activate each with Enter or Space, open and close every dialog and menu with Escape, use arrow keys in composite widgets, and confirm no traps and that focus returns where it should.
3. **Screen-reader pass** on at least one flow (VoiceOver on macOS or iOS, NVDA on Windows, TalkBack on Android): move by headings, by landmarks and by links; fill in a form including an error; trigger a dynamic update and confirm it is announced.
4. **Visual pass.** Zoom to 200%, set a large system text size, switch on forced colors or high contrast, switch on reduced motion, and check focus visibility on every background.

## Fix order

1. Fix the root cause with native HTML: the right element, a real label, real text.
2. Add ARIA only where native HTML cannot express the pattern.
3. Re-run the automated check and repeat the manual pass that found it.

Report what each pass covered and what it did not (for example, "screen-reader pass on the signup flow only").

---

Parts of this file are adapted from a third-party project licensed under Apache-2.0 and were modified for msf. See THIRD_PARTY_NOTICES.md.
