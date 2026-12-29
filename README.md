# MCP Agent: Notes and GitHub

An AI agent built in Python that answers questions by searching my markdown notes and reading files from public GitHub repos.

## How it works
- `mcp-agent/server.py`: MCP server with two tools, `search_notes` and `read_github_file`
- `mcp-agent/agent.py`: agent that uses Gemini to choose and call the tools
- The same server also works in Claude Desktop

## Run it
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install openai python-dotenv httpx "mcp[cli]>=2,<3"
# add GEMINI_API_KEY=your_key to a .env file
cd mcp-agent
python agent.py "What is the RAG chunk size in my notes?"
```

## Results
Tested on 15 questions with `evaluate.py` (keyword check):
- Correct tool used: 15/15
- Expected answer found: 15/15

## Demo


https://github.com/user-attachments/assets/1f66f159-e9a3-4674-a2dd-46e949559810

