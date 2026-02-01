#!/usr/bin/env python3
"""
Simple Claude AI Question Answering Program
"""

import os
from anthropic import Anthropic

def main():
    # Initialize the Anthropic client
    # API key should be set in environment variable ANTHROPIC_API_KEY
    api_key = os.environ.get("ANTHROPIC_API_KEY")

    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        print("Get your API key from: https://console.anthropic.com/")
        print("Then set it with: export ANTHROPIC_API_KEY='your-key-here'")
        return

    client = Anthropic(api_key=api_key)

    print("Claude AI Question Answering")
    print("=" * 40)
    print("Type 'quit' or 'exit' to end the session\n")

    # Interactive loop
    while True:
        question = input("You: ").strip()

        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            # Make API call to Claude
            message = client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": question}
                ]
            )

            # Extract and print the response
            response = message.content[0].text
            print(f"\nClaude: {response}\n")

        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()
