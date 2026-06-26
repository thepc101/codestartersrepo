"""
hermes_custom_task.py

Demonstrates how to run automated workspace tasks using an OpenAI-compatible API
endpoint pointing to a hosted open-source model (like Nous Hermes 3 on Featherless AI)
or a local model (running via Ollama).

Dependencies:
    pip install openai python-dotenv
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Load credentials
load_dotenv()


def execute_agent_task(task_instructions: str):
    """
    Sends a structured task to an OpenAI-compatible endpoint running Nous Hermes 3.
    """
    # 1. Fetch Featherless configurations (or default to local Ollama server)
    api_key = os.getenv("FEATHERLESS_API_KEY", "ollama-dummy-key")
    api_base = os.getenv("FEATHERLESS_API_BASE", "https://api.featherless.ai/v1")
    model_name = os.getenv("HERMES_MODEL_NAME", "nous-hermes-3-llama-3-8b")

    # If calling a local Ollama server, default endpoint is usually http://localhost:11434/v1
    if "localhost" in api_base or "127.0.0.1" in api_base:
        print("🤖 [Mode] Running local agent model via Ollama...")
    else:
        print("🌐 [Mode] Running cloud-hosted open-source model via Featherless AI...")

    # 2. Instantiate OpenAI client matching the agent's target endpoint
    client = OpenAI(
        api_key=api_key,
        base_url=api_base
    )

    # 3. Formulate the system instruction setting up the workspace agent
    system_instruction = (
        "You are the Hermes 3 Workspace Agent. You are specialized in parsing code, "
        "generating files, and structuring directories. Your responses must contain "
        "strictly: \n"
        "1. Current plan of action.\n"
        "2. Completed steps.\n"
        "3. Output code contents/structure.\n"
        "Do not include wordy conversational introductions."
    )

    print(f"Task sent to model: '{task_instructions[:50]}...'")

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": task_instructions}
            ],
            temperature=0.2,
            max_tokens=1500
        )
        
        # Output agent's reply
        print("\n📥 AGENT RESPONSE:")
        print("="*60)
        print(response.choices[0].message.content)
        print("="*60)

    except Exception as e:
        print(f"\n❌ Execution failed: {e}")
        print("💡 Hint: Ensure your FEATHERLESS_API_KEY is configured in your .env, "
              "or verify your local Ollama server is running if using localhost.")


if __name__ == "__main__":
    # Define a task for the agent: Generate a project folder layout & boilerplate
    sample_task = (
        "Generate a structured file catalog for a Python Flask application that uses "
        "sqlite. Output the standard folder structure using a tree diagram, and write "
        "the boilerplate contents of the main 'app.py' file."
    )
    
    execute_agent_task(sample_task)
