# Gemini AI Agent

A lightweight conversational AI agent built with Google Gemini (gemini-2.0-flash-lite) that supports tool/function calling in a loop until a final answer is reached.

## Features

- Agentic loop with tool-calling support
- Configurable max iterations to prevent infinite loops
- Clean separation of agent logic, tools, and entry point

## Setup

1. Clone the repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your Google API key:
   ```bash
   cp .env.example .env
   ```
4. Run:
   ```bash
   python main.py
   ```

## Project Structure

```
├── main.py          # Entry point, REPL loop
├── agent.py         # Agent class with Gemini integration
├── tools.py         # Tool definitions and execution
├── requirements.txt
├── .env.example     # Template for environment variables
```

## Requirements

- Python 3.8+
- Google Gemini API key
