README.md
# 🧩 Agentic LLM (LangChain) — Skeleton

A minimal, production-style skeleton for **agentic LLM design** using **LangChain**.
It’s split by concern (config, prompts, tools, memory, utils) and runs with
plain file calls (no `python -m`).

---

## 📂 Structure

.
├─ README.md
├─ requirements.txt
├─ Makefile
├─ .env.example
├─ pytest.ini
├─ data/
│ └─ knowledge.md
└─ src/
├─ inference.py # simple LLM call
├─ agentic/
│ ├─ init.py
│ └─ agent.py # tiny agent loop (tools + memory)
├─ config/
│ ├─ init.py
│ └─ settings.py # env + model settings
├─ prompts/
│ ├─ init.py
│ └─ base.py # system prompt for the agent
├─ tools/
│ ├─ init.py
│ └─ basic_tools.py # calculator + local_search
├─ memory/
│ ├─ init.py
│ └─ buffer.py # rolling chat memory
└─ utils/
├─ init.py
└─ file_ops.py
└─ tests/
└─ test_inference_smoke.py

---

## ⚙️ Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```
#### .env.example:
```bash
OPENAI_API_KEY=sk-xxxxx
MODEL_NAME=gpt-4o-mini
TEMPERATURE=0.2
MAX_TOKENS=512
```
### 🚀 Usage

1) Quick inference

```python3 src/inference.py --prompt "Summarize Byblos in one paragraph."```

2) Agentic demo (tools + memory)

```python3 src/agentic/agent.py --question "Search onboarding info from our knowledge file, then list 3 bullets."```

### 🧪 Tests

Prepend PYTHONPATH=src so imports resolve in a src-layout.

```PYTHONPATH=src pytest -v```

🧩 Extend (ideas)
- Add a retrieval tool (FAISS/Chroma) for local RAG
- Add structured tool calls and a planner/critic loop
- Add tracing/observability and a simple eval harness
- Swap providers via LangChain integrations (OpenAI, Anthropic, etc.)

#### 📜 License
MIT