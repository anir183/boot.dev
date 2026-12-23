import argparse
import os
from collections.abc import Iterable

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam


def main():
    could_load_env = load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not could_load_env or api_key is None:
        raise Exception("could not load openrouter api key")

    parser = argparse.ArgumentParser(description="ChatGippity")
    _ = parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages: Iterable[ChatCompletionMessageParam] = [
        {
            "role": "user",
            "content": args.user_prompt,  # pyright: ignore[reportAny]
        }
    ]

    generate_content(client, messages)


def generate_content(
    client: OpenAI, messages: Iterable[ChatCompletionMessageParam]
) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )

    if response.usage is None:
        raise RuntimeError("could not retrieve api token usage")

    print("Prompt tokens: " + str(response.usage.prompt_tokens))
    print("Response tokens: " + str(response.usage.completion_tokens))

    print("Response:")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
