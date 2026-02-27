import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    verbose = args.verbose
    prompt = args.user_prompt


    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    

    for i in range(20):
        main_response, results = generate_content(client, messages, verbose, prompt)
        if main_response.candidates:
            for candidate in main_response.candidates:
                messages.append(candidate.content)
        if results:
            messages.append(types.Content(role="user", parts=results))
        else:
            print(main_response.text)
            break
    else:
        print("Max iterations reached without a final response")
        exit(1)

def generate_content(client, messages, verbose, prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
    )
    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")

    if verbose:
        print("User prompt:", prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")
    if response.function_calls:
        function_results_list = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=verbose)
            if not function_call_result.parts:
                raise Exception("missing .parts")
            if function_call_result.parts[0].function_response is None:
                raise Exception("no function_response")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("no function_response.response")
            function_results_list.append(function_call_result.parts[0])

            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        return response, function_results_list
    else:
        return response, None
    

if __name__ == "__main__":
    main()