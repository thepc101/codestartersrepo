"""
tool_calling_demo.py

Demonstrates how Function/Tool Calling works in Google Gemini 1.5.
The agent decides to run python calculator functions to answer math questions.

Dependencies:
    pip install google-generativeai python-dotenv
"""

import os
import math
from dotenv import load_dotenv
import google.generativeai as genai

# Load API Key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment. Please define it in your .env file.")

# Configure Gemini
genai.configure(api_key=api_key)


# =====================================================================
# 1. Define the actual Python functions (the "Tools")
# =====================================================================

def calculate_square_root(number: float) -> dict:
    """Calculates the square root of a given floating point number."""
    print(f"🔧 [Local Tool Run] Executing calculate_square_root with number={number}")
    try:
        result = math.sqrt(number)
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "error": str(e)}


def calculate_power(base: float, exponent: float) -> dict:
    """Raises a base number to a specific exponent power."""
    print(f"🔧 [Local Tool Run] Executing calculate_power with base={base}, exponent={exponent}")
    try:
        result = math.pow(base, exponent)
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "error": str(e)}


# =====================================================================
# 2. Map function strings to actual functions for easy lookup
# =====================================================================
tool_map = {
    "calculate_square_root": calculate_square_root,
    "calculate_power": calculate_power
}


# =====================================================================
# 3. Main Agentic Execution Loop
# =====================================================================
def run_agent():
    print("=== CodeStarters Day 4: Tool Calling Agent ===")
    
    # Declare tools to Gemini. Gemini reads the signatures/docstrings automatically!
    tools_list = [calculate_square_root, calculate_power]
    
    # Initialize the model and attach the tools
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        tools=tools_list
    )
    
    # Start a chat session
    chat = model.start_chat(enable_automatic_function_calling=False)
    
    user_query = "Hey! I need to calculate the square root of 2304 and then raise the number 3 to the power of 5. Can you help me?"
    print(f"\n💬 User Query: '{user_query}'\n")
    
    # Send request to model
    response = chat.send_message(user_query)
    
    # Let's inspect the model response. Since the model has tools, it might choose
    # to request a function call rather than returning normal conversational text.
    while response.candidates[0].content.parts[0].function_call:
        function_call = response.candidates[0].content.parts[0].function_call
        name = function_call.name
        args = function_call.args
        
        print(f"🤖 Agent Brain: 'I need to run the tool [{name}] with arguments: {dict(args)}'")
        
        # 1. Lookup local function
        func = tool_map.get(name)
        if not func:
            raise ValueError(f"Agent requested tool '{name}' but it is not registered locally.")
            
        # 2. Execute local function (unpacking JSON args)
        tool_result = func(**args)
        
        print(f"📥 Observation: Tool result was {tool_result}")
        
        # 3. Send results back to the agent so it can plan its next move
        response = chat.send_message(
            genai.types.Part.from_function_response(
                name=name,
                response=tool_result
            )
        )
    
    # Once the loop terminates, the agent has all information and returns the final conversation
    print("\n🤖 Final Agent Answer:")
    print("-" * 50)
    print(response.text)
    print("-" * 50)


if __name__ == "__main__":
    run_agent()
