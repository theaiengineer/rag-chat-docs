from dataclasses import dataclass
from pathlib import Path
from typing import Callable

@dataclass
class Tool:
    name: str
    description: str
    call: Callable[[str], str]

def calculator(expr: str) -> str:
    try:
        if not all(c in "0123456789+-*/(). " for c in expr):
            return "Error: invalid expression"
        return str(eval(expr, {"__builtins__": {}}))
    except Exception as e:
        return f"Calc error: {e}"

def local_search(query: str) -> str:
    p = Path("data/knowledge.md")
    if not p.exists():
        return "No local knowledge found."
    lines = p.read_text(encoding="utf-8").splitlines()
    q = query.lower()
    hits = [ln for ln in lines if q in ln.lower()]
    return "\n".join(hits[:8]) if hits else "No matches."

TOOLS = [
    Tool("calculator", "Evaluate simple arithmetic", calculator),
    Tool("local_search", "Keyword search in knowledge.md", local_search),
]
