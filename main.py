import argparse
import os
from dotenv import load_dotenv
from google import genai


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("No API found in .env file")

    parser = argparse.ArgumentParser(description="Chatbot")           #Using the argparse module to get input from the user with a command-line argument
    parser.add_argument("user_prompt", type=str, help="User prompt")   
    args = parser.parse_args()

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model='gemini-2.5-flash', contents=args.user_prompt)
    if not response.usage_metadata:
        raise RuntimeError("Failed API request, can't access the token value")

    print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}\nResponse:\n{response.text}")
  


if __name__ == "__main__": 
    main()
