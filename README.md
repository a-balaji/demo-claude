# Claude Question Answering Program

A simple Python program to interact with Claude AI and ask questions.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get your API key:**
   - Visit https://console.anthropic.com/
   - Create an account or sign in
   - Generate an API key

3. **Set your API key:**
   ```bash
   export ANTHROPIC_API_KEY='your-api-key-here'
   ```

   Or add it to your shell profile (~/.bashrc, ~/.zshrc) to make it permanent:
   ```bash
   echo "export ANTHROPIC_API_KEY='your-api-key-here'" >> ~/.zshrc
   ```

## Usage

Run the program:
```bash
python claude_chat.py
```

Then type your questions and press Enter. Type 'quit' or 'exit' to end the session.

## Example

```
Claude AI Question Answering
========================================
Type 'quit' or 'exit' to end the session

You: What is Python?

Claude: Python is a high-level, interpreted programming language...

You: quit
Goodbye!
```
