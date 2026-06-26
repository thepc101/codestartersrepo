# 📓 Lecture Notes: Day 2 - The Vibecoding Paradigm

## 1. What is "Vibecoding"?
**Vibecoding** is a developer workflow where the primary mode of program compilation is natural language prompt generation rather than manual syntax compilation. The programmer "vibes" with the AI: describing structures, reviewing results, and guiding the AI to refine the logic.

```text
Traditional Coding:
[Idea] --> [Syntax/Semantics] --> [Manual Code Writing] --> [Compilation/Debug]

Vibecoding:
[Idea] --> [Prompt Engineering] --> [AI Code Generation] --> [Verification/Guide]
```

---

## 2. The Shift in Developer Skillsets

As AI handles syntax generation (writing HTML, CSS, JavaScript, boilerplates), the core skills of a developer shift upwards:

| Old Skill (Syntactic Execution) | New Skill (Architectural Direction) |
| :--- | :--- |
| Writing clean `for` loops and brackets | **System Architecture:** How data flows between client, server, and APIs. |
| Memorizing library syntax and method calls | **Mental Models:** Knowing *what* is possible to build and what tools to select. |
| Spend hours debugging null pointer errors | **Code Verification:** Reading generated code, understanding its failures, and prompting corrections. |
| Writing basic raw CSS grids and media queries | **Product UX/UI Design:** Ensuring user experience, accessibility, and visual harmony. |

---

## 3. Iteration and AI Prototyping

Prototyping with AI requires a step-by-step approach to avoid "AI hallucination loops":

1.  **Start Minimal:** Generate a simple, working version of your application first (e.g., "Build a timer page with start/stop buttons").
2.  **Verify & Run:** Test the generated script locally or in the sandbox container. Confirm that it works before adding more features.
3.  **Add Complexity Incrementally:** Request adjustments one at a time (e.g., "Now add a sound notification when the timer hits zero," then "Now style it with glassmorphic cards").
4.  **Enforce System Instructions:** Use `.cursorrules` or system prompt templates to prevent the AI from defaulting to low-quality styling.
