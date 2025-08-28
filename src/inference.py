import argparse
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

def main() -> int:
    ap = argparse.ArgumentParser(description="Minimal LLM inference")
    ap.add_argument("--prompt", required=True)
    args = ap.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("Missing OPENAI_API_KEY (set it in .env).")

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, max_tokens=256, api_key=api_key)
    resp = llm([SystemMessage(content="You are helpful."), HumanMessage(content=args.prompt)])
    print(resp.content.strip())
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
