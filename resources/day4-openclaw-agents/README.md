# 🤖 Day 4: Autonomous Agents & OpenClaw

## 🎯 Learning Objectives
By the end of today, you will:
1.  Understand the concept of **Autonomous Agents** and the **ReAct (Reason + Act)** execution pattern.
2.  Deconstruct how an LLM makes decisions using **Tool Calling (Function Calling)**.
3.  Configure and launch agent frameworks like **OpenClaw** to execute multi-step research tasks.
4.  Write a Python agent that can dynamically decide when to call custom external tools (like search APIs, databases, or local calculators) to answer user questions.

---

## 📅 Schedule
1.  **Showcase (50m):** Live demo of a research agent. You ask it to find the stock prices of three tech companies, calculate their average P/E ratio, and draft a PDF report. The agent executes this complex multi-step process autonomously.
2.  **Guided Workshop (50m):** Deconstructing Tool Calling. How LLMs read function signatures, return structural arguments, and handle execution feedback. Configuring OpenClaw.
3.  **Build Session (70m):** Run your own Research Agents, build a calculator/weather tool calling script, or brainstorm architectures in the **Dream Assistant Workshop**.
4.  **Share & Wrap (30m):** Share your tool execution logs, review error loops, and preview Day 5.

---

## 🛠️ Concepts Reference

An AI agent is a software program that uses an LLM as its central "brain" to process inputs, plan multi-step actions, call external tools to gather facts, and refine its answers iteratively.

```mermaid
graph TD
    User([User Request]) --> Agent[Agent Brain / LLM]
    Agent --> Plan{Analyze & Plan}
    Plan --> |Needs Info / Action| CallTool[Call Tool / Function]
    CallTool --> Execute[Execute Code/API]
    Execute --> ToolOutput[Tool Result / Observation]
    ToolOutput --> Agent
    Plan --> |Done| Respond([Final Answer to User])
```

### 🧰 What is Tool Calling?
Instead of generating free-form text, the LLM is given a list of Python function declarations (names, descriptions, and expected parameters). 
1.  The LLM decides which function to run and writes a JSON payload containing the arguments.
2.  Your Python code parses the JSON, executes the actual local function, and returns the result back to the LLM.
3.  The LLM reads the result and decides whether it needs to make *more* calls or formulate the final answer.

---

## 💻 Code Starters

We have provided a tool calling demo script to help you understand how agentic decision loops operate:

### ⚙️ Runnable Agent Script (`tool_calling_demo.py`)
*   👉 File Location: [tool_calling_demo.py](tool_calling_demo.py)
*   **Purpose:** A runnable Python script demonstrating tool calling. It defines local python calculator functions, registers them, sends the schemas to Gemini, parses Gemini's request, executes the code, and prints the result.
*   **How to run:**
    1.  Ensure you have your `.env` configured with `GEMINI_API_KEY`.
    2.  Execute in terminal:
        ```bash
        python3 resources/day4-openclaw-agents/tool_calling_demo.py
        ```
