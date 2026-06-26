# 📓 Lecture Notes: Day 4 - Theory of Autonomous Agents

## 1. What is an AI Agent?
An **AI Agent** is a system that uses a Large Language Model as its central planning engine. Unlike simple chatbots that respond to a query in a single turn, agents are designed to formulate plans, invoke external tools, evaluate the outputs, and loop until they achieve a high-level goal.

---

## 2. The ReAct (Reason + Act) Execution Pattern

The ReAct pattern is the fundamental design loops of modern AI agents. It guides the model to alternate between reasoning and acting:

```text
User Request: "Find the current weather in Tokyo and tell me if I should bring an umbrella."

1. Thought: I need to know the weather in Tokyo. I have a tool called 'get_weather(city)'.
2. Action: Call tool 'get_weather' with parameter 'Tokyo'.
3. Observation (Tool output): "Light rain, 18 degrees Celsius."
4. Thought: The tool indicates it is raining in Tokyo. Now I can formulate my answer.
5. Answer: "Yes, you should bring an umbrella. Tokyo is currently experiencing light rain."
```

By separating thinking (Thought) from executing (Action), models avoid jumping to false conclusions and generate accurate, factual responses.

---

## 3. The Core Modules of an Agent

An agent consists of four primary components:

1.  **Brain (The LLM):** The core planner and decision maker.
2.  **Tools (Functions / APIs):** Capabilities the agent can invoke (e.g., Google Search, database reader, local file modifier, calculators).
3.  **Memory:**
    *   *Short-term memory:* The current chat history containing the steps, thoughts, and observation results of the active loop.
    *   *Long-term memory:* Stored context (often in a Vector Database) that allows the agent to recall information from past sessions or documents.
4.  **Planning Engine:** Routines that break down a complex task into sequential sub-tasks (e.g., Goal -> Step 1 -> Step 2 -> Final Answer).

---

## 4. Understanding Tool / Function Calling

Tool calling is the bridge between LLM reasoning and code execution:

1.  **Schema Declaration:** The developer writes code showing the function description, name, parameters, and variable types (e.g. integer, string) in JSON format.
2.  **API Call:** The developer sends these schemas along with the user's prompt to the LLM API.
3.  **Decision:** The model reads the user's query. If it decides it needs a tool, it halts regular text generation and outputs a JSON object containing the function name and the parameters it wants to pass to it.
4.  **Local Run:** The client-side application parses the JSON, executes the actual code locally, captures the output, and sends it back to the model.
5.  **Final Response:** The model evaluates the result and concludes the loop.
