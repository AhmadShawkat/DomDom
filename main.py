import os
import argparse
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import call_function, available_functions


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY")

    parser = argparse.ArgumentParser()
    parser.add_argument("user_prompt")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)]
        )
    ]

    for step in range(20):

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    tools=[available_functions],
                ),
            )

        except Exception as e:
            print(f"API error (step {step}):", e)

            if "429" in str(e) or "503" in str(e):
                wait_time = min(5 * (step + 1), 20)
                time.sleep(wait_time)
                continue
            return

        if not response:
            print("Empty response, stopping.")
            return

        if response.candidates:
            for c in response.candidates:
                messages.append(c.content)

        if response.function_calls:
            function_results = []

            for function_call in response.function_calls:
                result = call_function(function_call, verbose=args.verbose)

                print(f"-> {result.parts[0].function_response.response}")

                function_results.extend(result.parts)

            messages.append(
                types.Content(role="user", parts=function_results)
            )

            continue

        # FINAL ANSWER
        if response.text:
            print(response.text)

        return

    print("Error: agent did not finish within 20 steps")


if __name__ == "__main__":
    main()