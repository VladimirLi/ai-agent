import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    if api_key is None:
        raise RuntimeError("The gemini api key is not set")

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )

        usage_metadata = response.usage_metadata
        if usage_metadata is None:
            raise RuntimeError("usage metadata is None")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
            print(f"Response tokens: {usage_metadata.candidates_token_count}")

        for candidate in response.candidates:
            messages.append(candidate.content)

        function_results = []
        if response.function_calls is not None:
            for func_call in response.function_calls:
                function_call_result = call_function(func_call, args.verbose)
                func_response = function_call_result.parts[0].function_response
                if func_response is None or func_response.response is None:
                    raise Exception
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )
        else:
            print(response.text)
            return

        messages.append(types.Content(role="user", parts=function_results))

    exit(1)


if __name__ == "__main__":
    main()
