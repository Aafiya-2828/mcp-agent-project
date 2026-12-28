import pathlib

import httpx
from mcp.server import MCPServer

mcp = MCPServer("notes-and-github")
NOTES = pathlib.Path(__file__).resolve().parent / "notes"


@mcp.tool()
def search_notes(query: str) -> str:
    """Search my markdown notes. Use one short keyword, such as 'chunk'."""
    hits = []
    for file in NOTES.glob("*.md"):
        for line in file.read_text(encoding="utf-8").splitlines():
            if query.lower() in line.lower():
                hits.append(f"{file.name}: {line.strip()}")
    return "\n".join(hits[:15]) or "No matches."


@mcp.tool()
def read_github_file(repo: str, path: str = "README.md") -> str:
    """Read a file from a public GitHub repo. repo looks like 'owner/name'."""
    url = f"https://raw.githubusercontent.com/{repo}/HEAD/{path}"
    response = httpx.get(url, timeout=15)
    if response.status_code != 200:
        return f"Could not read it (HTTP {response.status_code})."
    return response.text[:6000]


if __name__ == "__main__":
    mcp.run(transport="stdio")