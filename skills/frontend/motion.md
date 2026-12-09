# Motion

Part of **frontend**. Decide in this order, because each answer can end the question: should it animate, why, how it eases, how fast, whether it survives interruption, and whether it holds its frame rate.

## 1. Should it animate at all?

| How often the user sees it | Decision |
|---|---|
| Hundreds of times a day (keyboard shortcuts, command menu toggle, typing) | Never animate |
| Tens of times a day (hover, list navigation, tab switches) | Remove, or make it very short and subtle |
| Occasionally (modals, drawers, toasts, menus) | A standard, quick animation |
| Rarely or once (onboarding, a success celebration, a launch page's hero) | Room for an authored moment |

**Never animate keyboard shortcuts or repeated key-driven navigation** (arrowing through a list, toggling a panel by shortcut). It makes a fast tool feel slow. A dialog opened by pressing Enter on its button animates like one opened by a click.

## 2. What is it for?

Every animation answers "why does this move?" with one of: **feedback** (the press registered), **state** (something changed: loading became done), **continuity** (where an element came from and went, so a layout change is followable), **spatial consistency** (a toast leaves the way it came, so swiping it away feels natural), or **explanation** (showing how a feature works). "It looks nice" is enough only for rare surfaces. Data a user reads to make decisions (a banking chart, a metric) does not bounce or count up.

## 3. Easing

| Motion | Easing |
|---|---|
| Entering or exiting | ease-out: starts fast, so the response feels immediate |
| Moving or morphing on screen | ease-in-out |
| Hover and color changes | ease |
| Constant motion (marquee, indeterminate progress) | linear |

Never use ease-in for interface motion: it delays the very moment the user is watching. The built-in curves are weak; define strong ones as tokens:

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
}
```

## 4. Duration

| Element | Duration |
|---|---|
| Press feedback | 100 to 160 ms |
| Tooltips, small popovers | 125 to 200 ms |
| Dropdowns, selects, menus | 150 to 250 ms |
| Modals, drawers, sheets | 200 to 500 ms |
| An authored entrance on a marketing page | 500 to 800 ms |

Interface motion stays under 300 ms except modals, drawers, sheets, toasts and an authored marketing entrance. Exits run faster than entrances (enter 250 ms, exit 200 ms). Faster feels more responsive: a 180 ms dropdown beats a 400 ms one, and a fast spinner makes the same wait feel shorter.

## 5. Physical rules

- **Nothing appears from nothing.** Enter from `scale(0.95)` plus `opacity: 0`, never `scale(0)`.
- **Popovers grow from their trigger.** Set `transform-origin` to the trigger side (primitives libraries expose it as a CSS variable). Modals stay centered.
- **Pressable things respond.** `transform: scale(0.97)` on `:active` with a 160 ms ease-out transition, on every button and pressable card (0.95 to 0.98, never more).
- **Tooltips:** delay the first one; once one is open, adjacent ones open instantly with no animation.
- **Hover only where hover exists:** wrap hover effects in `@media (hover: hover) and (pointer: fine)` so they do not stick after a tap.
- **Stagger groups** 30 to 80 ms apart, slightly uneven, so a list arrives as one motion rather than all at once; animate what changed and keep the rest still.
- **Masking a rough crossfade:** a brief `filter: blur(2px)` during the swap blends the two states into one; keep blur under 20 px.

## 6. Interruptibility

- **Animate from where the element is now,** never from where the last animation would have ended. CSS transitions retarget mid-flight; keyframe animations restart from zero, so use transitions for anything the user can trigger repeatedly (toasts, toggles, accordions).
- **Never make the user wait for an animation.** No disabling the button until it finishes, no queued clicks. The state changes on the click; the animation only shows it.
- **Springs keep their velocity when interrupted,** which makes them right for drags, gestures and anything the user may reverse mid-motion. Keep bounce subtle (0.1 to 0.3) and only where something physical is implied, like drag-to-dismiss.
- Test it: trigger each animation, interrupt it halfway (click again, press Escape, navigate away), and fix any jump, restart or ignored input at the cause.

## 7. Gestures and drag

- Track the finger one to one; capture the pointer once a drag starts so it continues outside the element.
- Dismiss on velocity, not only distance: a flick (roughly 0.1 px per ms or more) is enough.
- Past a natural edge, resist increasingly rather than stopping dead.
- Ignore extra touch points after a drag begins.
- Test drags on a real phone; emulation does not reproduce them.

## 8. Performance

- Animate `transform` and `opacity`; they skip layout and paint. `clip-path` is fine for reveals. Animating `width`, `height`, `top`, `left`, `margin` or `padding` relayouts every frame; animate a transform instead, or a measured height only for an accordion.
- Never `transition: all`; list the exact properties.
- Set `transform` on the element itself, not through a CSS variable on a parent (which restyles every child).
- Predetermined motion runs in CSS, which keeps running while the main thread is busy; JavaScript-driven motion (or the Web Animations API) is for dynamic, interruptible or gesture-driven motion.
- `will-change` only on an element about to animate something expensive, removed after.
- Watch for dropped frames with the browser's performance tools when the page is busy; heavy blur and large shadows are the usual cost, especially in Safari.

## 9. Reduced motion and accessibility

- Honor `prefers-reduced-motion: reduce` with an intentional alternative: replace movement with an opacity change or an instant state change that still shows what happened. A global `animation-duration: 0.01ms` hack can break state changes that rely on transition events; test it.
- Nothing flashes more than three times a second. Autoplaying motion longer than five seconds has a pause control.
- Motion never carries meaning alone: the end state must be clear without having watched the animation.

## Debugging feel

When it feels off and the numbers look right: slow it down two to five times (or use the browser's animation inspector) and check that colors crossfade cleanly, the easing does not stop abruptly, the origin is right, and coordinated properties stay in sync. Then look again with fresh eyes later.

---

Parts of this file are adapted from a third-party project licensed under Apache-2.0 and were modified for msf. See THIRD_PARTY_NOTICES.md.
