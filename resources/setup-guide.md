# 🛠️ Bootcamp Environment Setup Guide

To get the most out of the CodeStarters AI Bootcamp, you need to set up your development environment. Follow this guide step-by-step to install the necessary tools, configure your IDE, and manage your API keys securely.

---

## 📋 Table of Contents
1. [Version Control (Git & GitHub)](#1-version-control-git--github)
2. [Runtime Environments (Python & Node.js)](#2-runtime-environments-python--nodejs)
3. [Virtualization (Docker)](#3-virtualization-docker)
4. [The AI Editor (Cursor / VS Code)](#4-the-ai-editor-cursor--vs-code)
5. [Securing API Keys & Secrets](#5-securing-api-keys--secrets)
6. [Obtaining API Keys](#6-obtaining-api-keys)

---

## 1. Version Control (Git & GitHub)

Git tracks changes in your code, and GitHub hosts your repositories online.

### 💻 Installation
*   **Mac Users:** Open your terminal and type `git --version`. If it is not installed, it will prompt you to install Xcode Command Line Tools.
*   **Windows Users:** Download and run the official installer from [git-scm.com](https://git-scm.com/download/win).
*   **GUI Option (Highly Recommended for Beginners):** Download [GitHub Desktop](https://desktop.github.com/). It provides a simple drag-and-drop interface for committing and pushing code.

### ⚙️ Initial Configuration
Open your terminal (or Command Prompt) and run:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## 2. Runtime Environments (Python & Node.js)

We use Python for API scripts, scripting agents, and running automated tasks. We use Node.js to power frontend environments (like React, Vite, and Bolt.new apps).

### 🐍 Python Installation (Version 3.10+)
1.  Download the latest stable version of Python 3.11 or 3.12 from [python.org](https://www.python.org/downloads/).
2.  **CRITICAL FOR WINDOWS:** During installation, check the box that says **"Add python.exe to PATH"** before clicking install.
3.  Verify installation in your terminal:
    ```bash
    python3 --version
    pip3 --version
    ```

### 🟢 Node.js Installation (Version 18+)
1.  Download the LTS (Long Term Support) version of Node.js from [nodejs.org](https://nodejs.org/).
2.  Run the installer and follow the defaults.
3.  Verify installation:
    ```bash
    node -v
    npm -v
    ```

---

## 3. Virtualization (Docker)

On Day 6, we learn how to package and deploy our AI applications using Docker containers.

1.  Download **Docker Desktop** for your operating system from [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/).
2.  Install and launch the application. Keep it running in the background.
3.  Verify Docker is working by running this in your terminal:
    ```bash
    docker --version
    docker run hello-world
    ```

---

## 4. The AI Editor (Cursor / VS Code)

While you can use VS Code, we **highly recommend** installing **Cursor**, a fork of VS Code custom-built for AI pair programming.

### 📥 Download
*   Download and install Cursor from [cursor.com](https://www.cursor.com/).

### 🤖 Essential Cursor Shortcuts
Learn these shortcuts to become a "10x Vibecoder":

*   `Cmd + K` (Mac) / `Ctrl + K` (Windows) | **Inline Edit:** Highlight code or click anywhere, type an instruction, and watch Cursor modify code directly in the file.
*   `Cmd + L` (Mac) / `Ctrl + L` (Windows) | **AI Chat:** Open the side panel to chat with the AI about your workspace. You can ask it to explain functions, write test cases, or search for bugs.
*   `@` Symbol | **Reference System:** In both Chat and Inline Edit, type `@` followed by a file name, folder, web search, or code symbol to give the AI precise context.
*   `Cmd + I` (Mac) / `Ctrl + I` (Windows) | **Composer:** Open a multi-file editor that allows the AI to create and modify multiple files simultaneously.

---

## 5. Securing API Keys & Secrets

> [!WARNING]
> **NEVER commit your API keys, passwords, or secrets to GitHub.** 
> If you push keys to a public repository, bots will steal them within seconds, potentially leaving you with massive bills.

### 🛡️ Best Practice: Use `.env` Files
Instead of hardcoding API keys in your files:
1.  Create a file named `.env` in the root of your project directory.
2.  Define your variables inside it:
    ```env
    OPENAI_API_KEY=sk-proj-yourActualOpenAiKeyHere
    GEMINI_API_KEY=AIzaSyYourActualGeminiKeyHere
    ```
3.  **CRITICAL:** Create a `.gitignore` file in your project root and add `.env` on a new line. This prevents Git from ever tracking or uploading the file.
    ```text
    # .gitignore
    .env
    node_modules/
    __pycache__/
    ```

### 🔌 How to Load Environment Variables in Code

#### 🐍 Python
Install `python-dotenv`:
```bash
pip3 install python-dotenv
```
Load variables in your script:
```python
import os
from dotenv import load_dotenv

# Load key-value pairs from .env file
load_dotenv()

# Retrieve API keys
openai_key = os.getenv("OPENAI_API_KEY")
gemini_key = os.getenv("GEMINI_API_KEY")
```

#### 🌐 Vite / React (Frontend)
Name your variables starting with `VITE_` in your `.env` file:
```env
VITE_API_URL=https://api.example.com
```
Load them inside your React components using:
```javascript
const apiUrl = import.meta.env.VITE_API_URL;
```

---

## 6. Obtaining API Keys

You will need access to these platforms to call AI models in your projects.

### 🔑 Google Gemini API (Google AI Studio)
*   **Cost:** Generous free tier (up to 15 RPM / 1 million tokens/min).
*   **Where to get:** Visit [aistudio.google.com](https://aistudio.google.com/).
*   **Steps:** Log in with a Google account, click **"Get API key"**, and click **"Create API key"**.

### 🔑 OpenAI API
*   **Cost:** Paid (pay-as-you-go, usually starting at $5 credits).
*   **Where to get:** Visit [platform.openai.com](https://platform.openai.com/).
*   **Steps:** Create an account, go to **Billing**, load $5 of credits, then go to **API Keys** -> **Create new secret key**.

### 🔑 Anthropic Claude API
*   **Cost:** Paid (pay-as-you-go).
*   **Where to get:** Visit [console.anthropic.com](https://console.anthropic.com/).
*   **Steps:** Sign up, purchase credits under **Billing**, and generate keys under **API Keys**.

### 🔑 Groq Cloud API (For Ultra-Fast Inference)
*   **Cost:** Free tier available.
*   **Where to get:** Visit [console.groq.com](https://console.groq.com/).
*   **Steps:** Log in, navigate to **API Keys**, and click **Create API Key**.

### 🔑 Featherless AI (For Open-Source Models)
*   **Cost:** Subscription or pay-as-you-go.
*   **Where to get:** Visit [featherless.ai](https://featherless.ai/).
*   **Steps:** Create an account, select your models, and generate your custom API keys to run models like Llama 3, Mistral, and Hermes.
