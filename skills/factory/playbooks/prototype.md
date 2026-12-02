---
id: prototype
use-when: a design or behavior decision is unclear and cheap to test by building a throwaway
not-for: shippable code; the real build follows in feature
needs: [run, drive?]
gates: []
methods: [prototype]
rules: []
proof: the decision, plus the throwaway artifact that supports it
---
# Prototype
**You own:** the decision, not the code. The prototype is a throwaway instrument. Speed beats polish here, and code quality does not matter.

## Steps
1. State the decision the prototype exists to make: which layout, interaction, behavior, timing, or approach. If there is no decision to make, do not prototype. Use feature.
2. If the design space is open, gather prior art first and let the human pick directions before you build.
3. Build in an isolated scratch directory, apart from production code, with the lightest stack that shows the idea. One command to run it.
4. When comparing alternatives, put them behind one switch, each labeled.
5. Observe, don't guess: look at each variant, drive the interaction, or log the timing and read it. For empirical questions, run the experiment.
6. Present the alternatives, the tradeoffs, and a recommendation based on what you observed. Leave product and preference calls that no experiment can settle to the human.
7. Hand the chosen direction to `feature`. Keep the prototype out of the main line, or keep it on a clearly marked throwaway branch as the record.

## Done when
There is a decision, backed by something you observed, and the throwaway is clearly separated from production code.

## Reply
The decision, the alternatives and tradeoffs, what you observed, and where the throwaway lives.
