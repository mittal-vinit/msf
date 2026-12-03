---
name: spec
description: "Turn what has been discussed into a spec and publish it to the project's tracker: problem, solution, user stories, implementation and testing decisions, threats and scope. No interview: it synthesizes the conversation and the code. Use after a grill, or when the user asks to write up a spec, PRD or feature description for the tracker."
---

# Spec

Write down what was decided so anyone, person or agent, can build it without the conversation. Do not interview the user: synthesize what you already know, and list what is still open.

- **In:** a shared understanding (usually from **grill**) and the code it touches.
- **Out:** one spec issue in the tracker, labelled `ready-for-agent`, with every decision, its test seams and its threats.
- **Next:** **tickets**.

The tracker and its labels are in `.msf/tracker.md` and `.msf/triage-labels.md`. If they are missing, run **setup** first.

## 1. Read the area

Read the code the feature touches. Use the words in `GLOSSARY.md` and respect the ADRs in that area (`.msf/domain.md` says where they live).

## 2. Choose the test seams

Pick where the feature will be tested. Prefer seams that already exist, and the highest one that works. Fewer is better; one is ideal. If a new seam is needed, put it as high as you can. Seams decided in a grill stand. Otherwise state them in the spec as a decision for the reviewer to check.

## 3. Find the threats

When the feature touches who can reach what, user input that something acts on, credentials, data leaving the system, or personal data, run the threat model in **security-and-hardening** (its "Threat Model First" step) and put each threat and its control in the spec. When it adds or changes a public interface (an endpoint, a module contract, a schema), apply **api-and-interface-design** and record the contract.

## 4. Write and publish

Write the spec from the template, publish it to the tracker, and label it `ready-for-agent`. It needs no triage. Give the link in your reply.

<spec-template>

## Problem

The problem from the user's point of view.

## Solution

The solution from the user's point of view.

## User stories

A long, numbered list that covers every part of the feature, each as:

1. As a <actor>, I want <feature>, so that <benefit>.

## Implementation decisions

- Modules built or changed, and their interfaces
- Architecture, schema and API contracts
- Specific interactions and clarifications from the developer

No file paths or code: they go stale. The one exception is a snippet from a prototype that states a decision better than prose (a state machine, a schema, a type shape). Inline only its decision-rich part and say it came from a prototype.

## Testing decisions

- The seams from step 2, and what a good test checks there (behaviour users observe, not implementation)
- Which modules get tests
- Similar tests already in the codebase to copy

## Threats

Each threat from step 3 and its control, or "none: <why the feature touches no sensitive surface>".

## Out of scope

What this spec does not cover.

## Open questions

Anything not settled, each with your recommended answer. Empty when the grill closed every branch.

</spec-template>
