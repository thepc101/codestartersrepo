# 🧠 Day 1: Prompt Engineering & AI Foundations

## 🎯 Learning Objectives
By the end of today, you will:
1.  Demystify Artificial Intelligence and understand how Large Language Models (LLMs) work under the hood.
2.  Master the fundamentals of **Prompt Engineering** (Role prompting, Chain-of-Thought, System Instructions).
3.  Build your first direct AI interaction application using HTML/JS and the Gemini or OpenAI API.
4.  Realize: *"AI is not magic — it's an engineering tool that I can control."*

---

## 📅 Schedule
1.  **Showcase (50m):** Live demonstrations of what modern LLMs, image generation, and code generation can do.
2.  **Guided Workshop (50m):** Introduction to prompts, tokens, context windows, and how models generate text. Step-by-step assembly of a simple web-based AI assistant.
3.  **Build Session (70m):** Complete the Prompt Engineering Challenge and develop your own customized Study Helper, Flashcard Generator, or Homework Assistant.
4.  **Share & Wrap (30m):** Showcase your custom study helper and preview Day 2.

---

## 🛠️ Concepts & Reference

### How LLMs Work
Large Language Models are essentially **advanced next-word predictors**. They read your prompt, convert it into mathematical representations (called tokens), and generate the most statistically probable next tokens based on the massive datasets they were trained on.

### The Pillars of Prompt Engineering
To get consistent, high-quality results from LLMs, structure your prompts using these key frameworks:

1.  **Role/Persona:** Tell the model *who* it is (e.g., *"Act as a world-class chemistry teacher specializing in organic compounds."*).
2.  **Context & Background:** Explain the problem constraints and target audience (e.g., *"You are explaining photosynthesis to an 8-year-old child."*).
3.  **Clear Instructions:** Use action verbs and explicit formatting rules (e.g., *"Provide exactly three bullet points. Summarize the text in under 100 words."*).
4.  **Few-Shot Examples:** Give the model one or two examples of input-to-output mapping to establish pattern recognition:
    ```text
    Input: happy -> Output: 😄
    Input: sad -> Output: 😢
    Input: excited -> Output:
    ```
5.  **Chain-of-Thought (CoT):** Force the model to think step-by-step before outputting the final answer (e.g., *"Think step-by-step about the logical steps required to solve this calculus problem before writing down the final formula."*).

---

## 💻 Build Challenge

### 🥇 Challenge 1: The Prompt Engineering Arena
Complete the prompt engineering exercises in [prompt_templates.md](prompt_templates.md) to solve logic riddles and extract clean data formatting using Claude, Gemini, or ChatGPT.

### 🥈 Challenge 2: Shaking Hands with APIs
We will assemble a basic web application that lets students interact directly with Gemini or OpenAI. 

*   📄 Starter Template: [study_helper_basic.html](study_helper_basic.html)
*   **Goal:** Open the starter file in Cursor, configure it with your API key, and adapt the system prompt to build one of the following:
    *   **Study Helper:** A patient AI tutor that never gives direct answers but leads you to the solution by asking clarifying questions.
    *   **Flashcard Generator:** Takes a block of notes and generates a clean Q&A markdown list.
    *   **Homework Assistant:** Converts messy math problems into step-by-step explanations.
