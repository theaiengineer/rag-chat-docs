import argparse
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage, AIMessage

from config.settings import load_settings
from prompts.base import AGENT_SYSTEM_PROMPT
from tools.basic_tools import TOOLS
from memory.buffer import ChatBufferMemory

def run_loop(llm: ChatOpenAI, question: str) -> str:
    mem = ChatBufferMemory(k=6)
    msgs = [SystemMessage(content=AGENT_SYSTEM_PROMPT), HumanMessage(content=question)]

    for step in range(4):
        resp = llm(msgs).content.strip()
        # naive tool call: "use <tool>: <input>"
        used_tool = None
        for tool in TOOLS:
            key = f"use {tool.name}"
            if key in resp.lower():
                tool_input = resp.split(":", 1)[1].strip() if ":" in resp else ""
                observation = tool.call(tool_input)
                msgs.append(AIMessage(content=f"[tool:{tool.name}] {tool_input}"))
                msgs.append(HumanMessage(content=f"[observation:{tool.name}] {observation}"))
                used_tool = tool.name
                break
        if not used_tool:
            mem.add(question, resp)
            return resp
    return "Stopped after max steps."

def main() -> int:
    ap = argparse.ArgumentParser(description="Agentic LangChain skeleton")
    ap.add_argument("--question", required=True)
    args = ap.parse_args()

    s = load_settings()
    llm = ChatOpenAI(model=s.model_name, temperature=s.temperature, max_tokens=s.max_tokens, api_key=s.api_key)

    print(run_loop(llm, args.question))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
