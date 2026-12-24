import argparse
import os
from collections.abc import Iterable

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import (
    ChatCompletion,
    ChatCompletionMessageParam,
    ChatCompletionMessageToolCallUnion,
    ChatCompletionToolUnionParam,
)

from call_functions import available_tools, call_function
from prompts import system_prompt


def main():
    could_load_env = load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not could_load_env or api_key is None:
        raise Exception("could not load openrouter api key")

    parser = argparse.ArgumentParser(description="ChatGippity")

    _ = parser.add_argument("user_prompt", type=str, help="User prompt")
    _ = parser.add_argument(
        "--verbose", action="store_true", help="Enable verbose output"
    )

    args = parser.parse_args()

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages: Iterable[ChatCompletionMessageParam] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},  # pyright: ignore[reportAny]
    ]

    response = generate_content(client, messages, available_tools)
    call_tools(response.choices[0].message.tool_calls, args.verbose)  # pyright: ignore[reportAny]
    print_response(args.user_prompt, response, args.verbose)  # pyright: ignore[reportAny]


def generate_content(
    client: OpenAI,
    messages: Iterable[ChatCompletionMessageParam],
    available_tools: Iterable[ChatCompletionToolUnionParam],
) -> ChatCompletion:
    response = client.chat.completions.create(
        model="openrouter/free", messages=messages, tools=available_tools
    )

    if response.usage is None:
        raise RuntimeError("could not retrieve api token usage")

    return response


def call_tools(
    tool_calls: list[ChatCompletionMessageToolCallUnion] | None, is_verbose: bool
) -> None:
    if tool_calls is None or len(tool_calls) <= 0:
        return

    for tool_call in tool_calls:
        tool_result = call_function(tool_call, is_verbose)
        if len(tool_result) <= 0:
            raise Exception("Tool result should have non-empty content string")

        if is_verbose:
            print(f"-> {tool_result['content']}")


def print_response(
    user_prompt: str, response: ChatCompletion, is_verbose: bool
) -> None:
    assert response.usage is not None

    if is_verbose:
        print("User prompt: " + user_prompt)
        print("Prompt tokens: " + str(response.usage.prompt_tokens))
        print("Response tokens: " + str(response.usage.completion_tokens))

    print("Response:")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
