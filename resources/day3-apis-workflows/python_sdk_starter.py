"""
python_sdk_starter.py

A clean, copy-pasteable guide to using the official Python SDKs for Google Gemini,
OpenAI, and Anthropic.

Make sure you install the required packages:
    pip install google-generativeai openai anthropic python-dotenv
"""

import os
from dotenv import load_dotenv

# Load key-value pairs from your local .env file
load_dotenv()


def call_gemini(prompt: str):
    """
    Calls the Google Gemini API using the official google-generativeai SDK.
    Free-tier key available at: https://aistudio.google.com/
    """
    try:
        import google.generativeai as genai
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("⚠️ GEMINI_API_KEY not found in environment. Skipping.")
            return
        
        # Configure client
        genai.configure(api_key=api_key)
        
        # Instantiate model (using the fast and cheap flash model)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        print("\n--- Calling Google Gemini 1.5 Flash ---")
        response = model.generate_content(prompt)
        print(response.text)
        
    except ImportError:
        print("⚠️ google-generativeai package not installed.")
    except Exception as e:
        print(f"❌ Gemini Error: {e}")


def call_openai(prompt: str):
    """
    Calls the OpenAI API using the official openai SDK (v1.0.0+).
    Requires a funded account at: https://platform.openai.com/
    """
    try:
        from openai import OpenAI
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("⚠️ OPENAI_API_KEY not found in environment. Skipping.")
            return
        
        # Initialize client (will automatically load OPENAI_API_KEY from environment)
        client = OpenAI(api_key=api_key)
        
        print("\n--- Calling OpenAI GPT-4o-Mini ---")
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful study tutor."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        print(response.choices[0].message.content)
        
    except ImportError:
        print("⚠️ openai package not installed.")
    except Exception as e:
        print(f"❌ OpenAI Error: {e}")


def call_anthropic(prompt: str):
    """
    Calls the Anthropic Claude API using the official anthropic SDK.
    Requires an account at: https://console.anthropic.com/
    """
    try:
        from anthropic import Anthropic
        
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            print("⚠️ ANTHROPIC_API_KEY not found in environment. Skipping.")
            return
        
        # Initialize client (will automatically load ANTHROPIC_API_KEY from environment)
        client = Anthropic(api_key=api_key)
        
        print("\n--- Calling Anthropic Claude 3.5 Sonnet ---")
        message = client.messages.create(
            model="claude-3-5-sonnet-20240620",
            max_tokens=1000,
            temperature=0.0,
            system="You are a precise data extractor.",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        print(message.content[0].text)
        
    except ImportError:
        print("⚠️ anthropic package not installed.")
    except Exception as e:
        print(f"❌ Anthropic Error: {e}")


if __name__ == "__main__":
    test_prompt = "Explain in one sentence what a computer network socket is."
    
    print("Testing SDK connections...")
    call_gemini(test_prompt)
    call_openai(test_prompt)
    call_anthropic(test_prompt)
