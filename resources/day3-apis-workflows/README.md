# 🔌 Day 3: APIs & Automated Workflows

## 🎯 Learning Objectives
By the end of today, you will:
1.  Understand what an API is, how HTTP requests and responses operate, and how data is transferred using JSON.
2.  Install and configure official Python SDK packages for Google Gemini, OpenAI, and Anthropic.
3.  Implement dotenv configurations to manage API credentials securely.
4.  Chain separate models and extraction functions together to build a fully automated data workflow.
5.  Build a **YouTube Summarizer** or **Research Helper** from scratch in Python.

---

## 📅 Schedule
1.  **Showcase (50m):** Live showcase of an automated email responder. It checks an inbox, runs an LLM to categorize the email, fetches research from a database, drafts a custom response, and sends the email. All automated.
2.  **Guided Workshop (50m):** Understanding Python requests, writing basic SDK calls to Google/OpenAI, managing environment variables, and loading JSON payloads.
3.  **Build Session (70m):** Build a script that retrieves content (e.g., transcripts or web pages) and feeds it to an LLM to generate structured summaries.
4.  **Share & Wrap (30m):** Showcase your summaries, troubleshoot script errors with mentors, and preview Day 4.

---

## 🛠️ Concepts & Setup

### What is an API?
An **Application Programming Interface** allows different software applications to talk to one another. Instead of using a web browser interface, your python code calls an API endpoint (a URL) to request information or send actions directly to the AI models.

### Secure Environment Setup
Before writing scripts, make sure you have installed the correct SDK packages. Run this command in your terminal:
```bash
pip3 install google-generativeai openai anthropic python-dotenv youtube-transcript-api
```

Make sure you have created your `.env` file in the root of your project directory:
```env
GEMINI_API_KEY=your-gemini-key
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-claud-key
```

---

## 💻 Code Starters

We have provided two scripts to jumpstart your build session:

### 1. SDK Starter Checklist (`python_sdk_starter.py`)
*   👉 File Location: [python_sdk_starter.py](python_sdk_starter.py)
*   **Purpose:** A template showing how to write simple generation queries for Google Gemini, OpenAI, and Anthropic Claude APIs using their official Python SDKs. Excellent for reference.

### 2. YouTube Summarizer Project (`youtube_summarizer.py`)
*   👉 File Location: [youtube_summarizer.py](youtube_summarizer.py)
*   **Purpose:** A functional script that uses `youtube-transcript-api` to fetch transcripts of any YouTube video, formats the text, calls an LLM, and prints a structured Markdown summary.
*   **Challenge:** Enhance the script to write the output directly to a `.md` file, or implement key extraction for multiple videos in a loop.
