# Craft floor

Part of **frontend**. Apply before and during every UI edit, and check it in every look at the rendered result. A pinned brief or the product's own system overrides anything here except where marked **never**. The floor holds mechanics; once it is green, spend the effort on the surface's job.

## Check every time

- **Contrast.** Body text and placeholders at least 4.5:1, large text (24 px, or about 18.7 px bold) at least 3:1, icons, control borders and focus rings at least 3:1 against what is next to them. On a colored surface, tint secondary text from that hue rather than using gray.
- **Spacing.** Tight inside a group, generous between groups; more space above a heading than below it. All values from the spacing scale. Check computed values, not intentions.
- **Type.** Body measure 60 to 75 characters (`max-width: 65ch`). Headings balanced (`text-wrap: balance`), body text without orphans where supported (`text-wrap: pretty`). Large headings tighter (`letter-spacing` about -0.02em; never below -0.04em). Clear steps in size and weight; no more than two families, usually one for product UI. Numbers that update or align in columns use `font-variant-numeric: tabular-nums`. Test real copy at every width and fix overflow.
- **Hierarchy.** One primary action per view or section; secondary actions visibly quieter. The most important thing is the most visible thing.
- **Color.** Color encodes meaning (action, selection, status) on Operate and Read surfaces, and an accent works because it is rare. Never color alone: pair status color with a label or icon.
- **Depth.** Declare elevation once: a border or a shadow, not both. Shadows have an offset and a soft blur, and match the light direction across the product.
- **States.** Hover, focus, active, disabled, loading, empty, error and success all exist and look intentional (harden.md).
- **Browser surfaces.** Focus rings, text selection, caret color, scrollbars and underline offset are themed from the palette, not left at browser defaults.
- **Icons.** One icon family, one stroke weight, optically aligned with adjacent text. Never emoji or Unicode glyphs standing in for icons.
- **Coverage.** Everything the brief asked for is present and findable within seconds.

## Copy

UI copy is part of the design. Then run **unslop** on longer text.

- Use the product's own words, consistently: one name per thing across the UI.
- Buttons name the action and its object ("Save changes", "Delete project"), not "OK" or "Submit". Destructive confirmations repeat the object ("Delete 3 files?").
- Errors say what happened and how to recover, in plain words, next to the problem: "That email is already registered. Sign in instead?", not "Error 409".
- Empty states say what goes here and offer the first action.
- Headings name things; they do not tease. No caption under an image that explains or apologizes for it.
- Pluralize properly (`Intl.PluralRules`); format dates, numbers and currency for the locale (`Intl.DateTimeFormat`, `Intl.NumberFormat`). Relative times ("3 minutes ago") switch to an absolute date after about a week.
- Never invent facts, prices, metrics, quotes or customer logos. Ask, or label the placeholder as one.

## Refuse: the generic patterns

These read as template or machine-made. Each is a default the brief can earn back (except where marked **never**); unchosen, rewrite the element.

Page structure:
- Same-size icon, heading and text card grids as the page's structure. Nested cards: **never**.
- The hero-metric template: a big number, a small label, supporting stats, an accent glow.
- A small uppercase eyebrow or kicker label above every heading: **never**; delete the label.
- Section numbers (01 / 02 / 03) where order carries no information.
- A modal for a task that needs neither an interruption nor protected focus; use inline or a page.
- Every section fading up the same way on scroll.

Surface habits:
- Gradient text; use weight, size or color instead.
- Glass and blur as decoration rather than to show layering.
- A colored bar down one side of a rounded box (border, inset shadow or pseudo-element); use a full border, a tint or a leading icon.
- Hard offset shadows (`4px 4px 0`) outside a deliberately brutalist look.
- Sparklines, progress rings and soft gray rounded rectangles standing in for real content.
- Monospace as a "technical" costume rather than for code, data or measurements.
- Purple-to-blue gradients, generic 3D blobs and stock illustration as the default visual language.
- Light or dark theme chosen by category ("developer tools are dark") rather than where and how the product is used.
- Placeholder avatars, logos and screenshots shipped as if real.

## By the surface's job

- **Operate.** One well-tuned sans for everything; a fixed rem type scale (fluid `clamp()` headings do not suit app UI); step ratio 1.125 to 1.2. Density fits the task: data tables may be tight and wide. Consistent component behavior beats novelty. Motion is feedback and continuity only.
- **Read.** Measure and rhythm first; generous line height (1.5 to 1.7 for body); visible heading structure; links obviously links; code and tables readable on a phone.
- **Persuade.** First screen says what it is, for whom, with one hard fact and one main action. One section per idea; real photographs or real product UI on every screen; one authored motion moment, not a scatter of effects. Copy in plain, specific words (run **unslop**).
- **Experience.** The work leads at full size; chrome recedes; composition and motion may break the grid when the work earns it, but text stays legible and controls stay findable.

---

Parts of this file are adapted from a third-party project licensed under Apache-2.0 and were modified for msf. See THIRD_PARTY_NOTICES.md.
