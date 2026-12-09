# Structure: components, state, system, libraries

Part of **frontend**. How to shape the code of a UI so it stays easy to change. The examples use React and TypeScript; the same rules hold in Vue, Svelte, Angular or plain HTML with their own syntax.

## Components

- **Follow the project's layout.** If components live in folders with their tests, stories and hooks beside them, do the same. If not, colocate anyway: a component's test, story, hook and types sit next to it, not in parallel trees.
- **One job per component.** A component that fetches, transforms, lays out and handles five interactions is four components. Split at the seam where a reader would stop to reorient.
- **Composition over configuration.** Prefer slots and children to a growing list of props:

  ```tsx
  // Composable: each part can change on its own
  <Card>
    <CardHeader><CardTitle>Tasks</CardTitle></CardHeader>
    <CardBody><TaskList tasks={tasks} /></CardBody>
  </Card>

  // Over-configured: every new need adds a prop
  <Card title="Tasks" headerVariant="large" bodyPadding="md" content={<TaskList tasks={tasks} />} />
  ```

- **Separate data from presentation.** A container owns fetching and the loading, error and empty branches; a presentational component renders what it is given and is trivial to test and preview:

  ```tsx
  export function TaskListContainer() {
    const { tasks, isLoading, error, refetch } = useTasks();
    if (isLoading) return <TaskListSkeleton />;
    if (error) return <ErrorState message="Couldn't load your tasks." retry={refetch} />;
    if (tasks.length === 0) return <EmptyState action={<NewTaskButton />} />;
    return <TaskList tasks={tasks} />;
  }
  ```

- **Props are a contract.** Name them for what they mean to the caller (`onArchive`, not `handleClick2`), keep boolean flags few (two booleans that cannot both be true are one enum), and type them.
- **No div soup.** A clickable thing is a `<button>` or `<a>`, a list is a list, a form is a form. Semantics are structure (accessibility.md).

## State

Put each piece of state at the lowest level that needs it, and in the right kind of store:

| State | Where it lives |
|---|---|
| Server data (lists, records, the current user) | a server-state cache (the project's data-fetching library), never copied into local state |
| What a URL should restore (filters, tab, page, selected item, search) | the URL |
| Form input | the form (a form library or uncontrolled inputs); validate at submit and on blur, not every keystroke |
| UI-only, one component (open, hovered, step) | local state |
| UI shared by distant components (theme, a sidebar, a draft) | context or a small store; lift only as far as needed |

- **Derive, don't sync.** A value computable from other state is computed during render, not stored and kept in step with an effect.
- **One source of truth.** The same fact in two stores will disagree. Pick one.
- **Every async call has three outcomes** handled in the UI: pending, failed, succeeded. Optimistic updates roll back visibly on failure.
- **The user's action changes state immediately**; an animation or request shows the change, it never decides it (motion.md, Interruptibility).

## Design system

- **Use the tokens.** Color, spacing, radius, shadow, type size, duration and easing come from the system's tokens or theme, never a raw hex, a magic pixel value or an inline duration. A value you need that is not a token is a system gap: add the token, or ask, and say so in the reply.
- **Use the system's components** before writing your own. Extend through the system's variant mechanism, not a one-off fork with copied styles.
- **No system yet?** Set a small one before building, in one place (CSS variables or the theme file): a spacing scale (4 or 8 px based), a type scale (step ratio 1.125 to 1.2 for product UI, larger for display-led pages), semantic color roles (background, surface, text, muted text, border, accent, success, warning, danger, focus) for light and dark if both ship, two or three radii, one or two shadows, and duration and easing tokens (motion.md). Record it in the design doc if the project keeps one.
- **Semantic names, not raw ones.** `--color-danger`, not `--red-500` at the call site. Theme switching then works by swapping one layer.

## Libraries

Reach for a maintained library when the problem is solved and the hand-rolled version is where bugs live. Check what the project already uses first; if it uses a reasonable option, use it, and if it uses a poor one, flag it rather than adding a second. Recommend one, say why in one sentence, and never add a dependency for a few lines (core rules).

| Need | Use | Hand-rolling gets wrong |
|---|---|---|
| Dialog, popover, menu, select, tabs, tooltip, combobox | an accessible headless primitives library | focus trapping and return, Escape and outside-click dismissal, ARIA states, positioning |
| Toasts | a toast library | stacking, pausing on hover, swipe to dismiss, announcing to screen readers |
| Drawer or bottom sheet | a drawer library built on the primitives | drag physics, snap points, scroll locking |
| Command menu | a command-menu library | filtering, keyboard navigation, grouping |
| Long lists (1,000+ rows) | a virtualization library | scroll position, variable heights, keyboard focus |
| Drag and drop | a drag-and-drop library with keyboard support | touch, auto-scroll, keyboard and screen-reader dragging |
| Animated numbers | a number-transition library | digit layout shift, locale formatting |
| Charts | a charting library | axes, responsiveness, accessible data |
| Class names by variant | a class-composition helper | nested conditionals that no one can read |

---

Parts of this file are adapted from a third-party project licensed under Apache-2.0 and were modified for msf. See THIRD_PARTY_NOTICES.md.
