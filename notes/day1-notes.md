# 📓 Lecture Notes: Day 1 - AI & Large Language Models

## 1. What is Artificial Intelligence?
At its core, AI is the simulation of human intelligence processes by machines. In the context of **Generative AI**, we focus on models that can create new content (text, images, code, audio) after learning patterns from massive training datasets.

---

## 2. Large Language Models (LLMs)
LLMs are deep learning neural networks trained on vast amounts of textual data. They are designed to solve a single fundamental problem:
> **Given a sequence of words, predict the most likely next word.**

By repeating this prediction millions of times, the model is able to compose essays, write code, translate languages, and hold conversations.

---

## 3. Core Terminology

### 🪙 Tokens
LLMs do not read characters or full words. They break text down into chunks called **tokens**. 
*   Rule of thumb: **1 token ≈ 0.75 words** (or 4 characters).
*   Example: The word `"bootcamp"` might be broken down into `"boot"` and `"camp"`.
*   *Why it matters:* API usage is billed per token (both input/prompt tokens and output/completion tokens).

### 🪟 Context Window
The Context Window is the maximum number of tokens a model can read and write in a single conversation thread. 
*   If you exceed the context window, the model starts "forgetting" the beginning of the chat history.
*   Modern models have massive context windows:
    *   **GPT-4o:** 128,000 tokens (roughly 96,000 words).
    *   **Gemini 1.5 Pro:** 2,000,000 tokens (enough to parse several thick novels or a 100,000-line codebase).

### 🌡️ Temperature
Temperature is a configuration parameter that controls the randomness of model outputs:
*   **Low Temperature (0.0 – 0.3):** Highly deterministic. The model will select the absolute most probable tokens. Best for coding, math, and factual retrieval.
*   **High Temperature (0.7 – 1.2):** Creative and random. The model will choose less probable tokens, leading to creative storytelling and brainstorming.

---

## 4. The AI Landscape: Who is Who?

*   **Proprietary Models (Closed Weights):** Hosted on private servers. Accessed exclusively via paid APIs.
    *   *Google Gemini:* Strengths in large context window, multimodal capabilities (analyzing video/audio directly), and cost-effective speed.
    *   *OpenAI GPT:* Industry standard for general reasoning and coding.
    *   *Anthropic Claude:* Superior capabilities in complex logic, code writing, and nuanced writing tones.
*   **Openweights / Open-Source Models:** Models whose weights are public. Anyone can download, run, and modify them locally.
    *   *Meta LLaMA:* The gold standard of open-source. Runs efficiently on local machines.
    *   *Nous Hermes:* Specialized fine-tune of LLaMA, optimized for instruction following and agentic workflows.
