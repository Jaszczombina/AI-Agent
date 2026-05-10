import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import *
from functions.call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("No API found in .env file")

    parser = argparse.ArgumentParser(description="Chatbot")           #Using the argparse module to get input from the user with a command-line argument
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")   
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))

    if not response.usage_metadata:
        raise RuntimeError("Failed API request, can't access the token value")

    if response.function_calls:
        function_results = []
        for func_call in response.function_calls:
            function_call_result = call_function(func_call)
            if not function_call_result.parts:
                raise Exception
            if function_call_result.parts[0].function_response == None:
                raise Exception
            if function_call_result.parts[0].function_response.response == None:
                raise Exception
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")
   


if __name__ == "__main__": 
    main()
