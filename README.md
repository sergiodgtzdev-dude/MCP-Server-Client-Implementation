# MCP Server

A Python project that runs **MCP (Model Context Protocol)** servers and a LangChain/LangGraph client that connects to them.

## Overview

- **MCP servers**: Small stdio/SSE servers exposing tools (math, weather) via FastMCP.
- **Main client** (`main.py`): Connects to the math server over stdio, loads tools with `langchain-mcp-adapters`, and runs a ReAct agent (OpenAI) to answer questions using those tools.
- **LangChain client** (`langchain_client.py`): Boilerplate for a multi-server MCP client with LangGraph.

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Setup

1. Clone the repository and enter the project directory:
   ```bash
   cd MCP-Server
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   uv sync
   ```
   Or with pip:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   pip install -e .
   ```

3. Add a `.env` in the project root with your OpenAI API key:
   ```
   OPENAI_API_KEY=your-key-here
   ```

## Running the MCP servers

- **Math server** (stdio; used by `main.py`):
  ```bash
  uv run servers/math_server.py
  ```
  Exposes tools: `add`, `multiply`.

- **Weather server** (SSE):
  ```bash
  uv run servers/weather_server.py
  ```
  Exposes tool: `get_weather`.

## Running the client

- **Main client** (connects to math server and runs one ReAct query):
  ```bash
  uv run main.py
  ```
  This spawns the math server as a subprocess, loads its tools, and invokes the agent with a sample question (e.g. "What is 2 + 2?").

- **LangChain client** (multi-MCP boilerplate):
  ```bash
  uv run langchain_client.py
  ```

## Project structure

```
MCP-Server/
├── main.py              # Stdio client + LangGraph ReAct agent (math server)
├── langchain_client.py  # LangChain + multi-MCP client boilerplate
├── servers/
│   ├── math_server.py   # Math MCP server (add, multiply)
│   └── weather_server.py # Weather MCP server (get_weather)
├── pyproject.toml
└── README.md
```

## License

Use and modify as needed for your course or projects.
