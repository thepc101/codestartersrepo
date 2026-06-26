# 🤖 Day 5: Build Your Own Agent (Hermes & Featherless)

## 🎯 Learning Objectives
By the end of today, you will:
1.  Understand the architectural differences between **local model hosting** and **cloud-hosted AI API servers**.
2.  Learn about **Featherless AI**, a platform designed for running open-source models (like Hermes 3, Llama 3, Mistral) at scale.
3.  Configure and launch your own **Hermes Agent** using a structural workspace configuration.
4.  Write custom task scripts that instruct your Hermes Agent to automate files, data collection, and local workspace tasks.

---

## 📅 Schedule
1.  **Showcase (50m):** Live showcase of the Hermes 3 agent. We configure it to read our local file directory, search for code snippets, reformat files, and commit the changes using local terminal operations.
2.  **Guided Workshop (50m):** Connecting local workflows to open-source models. Setting up API routes using OpenAI-compatible formats (Featherless AI endpoint / local Ollama). Writing task definitions.
3.  **Build Session (70m):** Install Hermes configuration templates, define a workspace task, and execute the agent locally.
4.  **Share & Wrap (30m):** Showcase your custom agent tasks, troubleshoot workspace access permissions, and preview Day 6.

---

## 🛠️ Concepts & Tooling Reference

### Local vs. Hosted Architectures

*   **Hosted Models (Closed Source):** Models like Gemini and GPT-4 run on massive cloud datacenters owned by Google/OpenAI. You pay per token and have no control over the model weights.
*   **Hosted Open-Source (Featherless / Groq):** Provides APIs to access open weights models (like Llama-3-70B, Hermes-3) running on shared servers. Extremely cost-effective and flexible.
*   **Local Models (Ollama):** Running weights directly on your computer's CPU/GPU. 100% free and private, but limited by your hardware capabilities (requires high RAM/VRAM).

### The Hermes Agent Pattern
The Hermes Agent runs by reading a config file (`hermes_config.json`) defining:
1.  **Model endpoint:** Which server or local endpoint it should call.
2.  **Workspace Directory:** The files it has permission to modify.
3.  **Allowed Tools:** Shell command execution, file reads, or web access.

---

## 💻 Starter Templates

### ⚙️ 1. Workspace Configuration (`hermes_config.json`)
*   👉 File Location: [hermes_config.json](hermes_config.json)
*   **Purpose:** Boilerplate JSON file describing configuration parameters (API URL, keys, path restrictions, and system instructions) to run a workspace agent.

### 🐍 2. Custom Task Script (`hermes_custom_task.py`)
*   👉 File Location: [hermes_custom_task.py](hermes_custom_task.py)
*   **Purpose:** A Python script showing how to send task directives to an OpenAI-compatible agent endpoint (like Featherless or local Ollama) using structured JSON messages.
