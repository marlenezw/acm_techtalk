# ACM Tech Talk - Simple Copilot Agent

A simple AI agent built with the Copilot client SDK, demonstrated at the ACM Tech Talk.

## Overview

This project showcases how to build a lightweight AI agent using the `CopilotClient` library. It creates a session with a GPT-4.1 model and sends a prompt, demonstrating the basics of interacting with GitHub Copilot programmatically.

## Project Structure

```
simple_agent.py          # Main agent script
.github/
  copilot-instructions.md  # Custom instructions for Copilot
  skills/                  # Copilot skill definitions
    email/                 # Email skill
    designing/             # Designing skill
.vscode/
  mcp.json               # MCP server configuration
```

## Getting Started

### Prerequisites

- Python 3.10+
- Access to the `copilot` Python package

### Usage

Run the agent:

```bash
python simple_agent.py
```

This will start a Copilot client session, send a "Hello, Copilot!" prompt, and print the response.

## License

This project is for educational/demo purposes as part of an ACM Tech Talk.
