# 2-Month AI Engineering Roadmap (8 Weeks / 60 Days)

A structured, project-driven plan synthesizing the three **AI with Thiru** videos into a single 8-week execution path — tailored to your current progress in `week-01/`.

> **Source videos combined:**
> 1. **Python for AI Engineering 2027** (`bxFVXmwwyhQ`) — 25-day Python track: Basics → Core → Advanced Core & AI libraries (and what to skip).
> 2. **Learn Python This Way A to Z** (`NA-BGJIpA1o`) — Modern AI-assisted learning, APIs, FastAPI, `pytest`, debugging, RAG Document Assistant project, and interview readiness.
> 3. **2027 AI Plan** (`0Cckg5LrXNg`) — AI/ML fundamentals, GenAI & LLMs, Prompt Engineering, RAG & Vector DBs, Agents & Agentic Workflows, MCP & A2A, AI Coding Agents, Product Building, Security & Evaluation.

*(Note: Plan built from the videos' titles, descriptions, and topic breakdowns. If there are specific timestamps or extra points from the videos you want added, drop them in and we will adjust.)*

---

## Where You Already Stand (Assessment of `week-01/`)

From your completed files (`task1.py`–`task6.py`), **you already passed the "Basics (First 5 Days)" stage**:
- Clean type hints (`tuple[bool, list[str]]`, `list[dict]`, `dict[str, float]`)
- List comprehensions and generator expressions (`any(...)`, `sum(1 for ...)`)
- `*args`, keyword-only defaults, `**kwargs`
- Multi-key `lambda` sorting and dictionary aggregation with `.get()`
- Edge-case guarding (`if not transactions:`)

**Small polish items to carry forward:**
- `week-01/task1.py`: Using `error[timestamp] = message` overwrites if two `ERROR` logs share the same timestamp (store a `list[tuple[str, str]]` instead), and remove the extra triple quotes in `print(f"""=== Log Summary ===""")`.
- `week-01/task6.py`: Minor typo `"BEst Rating"`.
- `week-01/task7.py`: Empty — your immediate launchpad into Python Core Part 2.

---

## Target Pace & Daily 4-Hour Deep-Learning Block (~28 hrs/week · ~224 hrs total)

With **4 hours/day**, you can go **genuinely deep** while building both **interview readiness** and **shippable products**:

| Block | Time | Activity | Rule |
| :--- | :--- | :--- | :--- |
| **1. First Principles** | 45 min | Learn the core concept, mental model, and math/architecture trade-offs | Explain it back in 3–5 bullet notes inside the week's `NOTES.md` |
| **2. Build From Scratch** | 120 min | Write code and project features by hand first | No blind AI copy-paste — struggle for 15 min before asking for hints |
| **3. Break, Test & Review** | 45 min | Edge cases, debugging, `pytest` / eval checks, AI code review & refactor | Commit cleanly to `git` every day |
| **4. Interview & Product Drill** | 30 min | 1 live-coding problem *without AI* (or system design prompt) + 3 verbal Q&As | Track weak spots and re-test every Sunday |

> **Week 8 product rule:** Every project ends with a short `README.md` (problem, architecture diagram, trade-offs, how to run, metrics) — recruiters and clients read READMEs before code.

---

## Week-by-Week Curriculum & Projects

| Week | Folder | Theme | Key Concepts | Deliverable / Project |
| :--- | :--- | :--- | :--- | :--- |
| **1** (Finish) | `week-01/` | Python Core Part 2 | Exceptions (`try/except/else/finally`), custom exceptions, `pathlib`, file I/O, JSON/CSV, modules & imports, `logging`, `dataclasses`, virtual envs & `pyproject.toml` | Hardened CLI log & expense analyzer reading/writing real files (`task7.py`+) |
| **2** | `week-02/` | Advanced Python, APIs & FastAPI | OOP (composition vs inheritance, `__repr__`, Protocols), iterators/generators, context managers, decorators, `asyncio` (`gather`, timeouts, semaphores), HTTP & `httpx`, **Pydantic v2**, **FastAPI**, **`pytest`** + mocking | **Project 1:** Async FastAPI service (CRUD + validation + external API wrapper + `pytest` suite + structured logs) |
| **3** | `week-03/` | AI Fundamentals & Practical ML | Linear algebra/calculus intuition (dot product, cosine similarity, gradients), `numpy` vectorization, `pandas` EDA, supervised vs unsupervised learning, train/val/test split, data leakage, regularization, precision/recall/F1/ROC-AUC, decision trees & gradient boosting intuition | **Project 2:** ML Lab — linear/logistic regression from scratch in NumPy *plus* a `scikit-learn` pipeline with proper cross-validation & error analysis |
| **4** | `week-04/` | Generative AI, LLMs & Prompt Engineering | Transformer intuition (tokenization, embeddings, attention, context window, KV cache, temperature/top-p), structured outputs, function/tool calling, prompt engineering patterns (few-shot, XML/delimited instructions, chain-of-thought vs verification, system/user separation), retries/rate limits, streaming (SSE), cost & latency budgeting | **Project 3:** Structured LLM Microservice in FastAPI with Pydantic schemas, prompt versioning, SSE streaming, token/cost logging, and retry/backoff |
| **5** | `week-05/` | RAG & Vector Databases | Chunking trade-offs (fixed, recursive, semantic, metadata), embedding models, cosine vs dot vs L2, ANN/HNSW intuition, vector DB (Chroma or Qdrant local), hybrid search (BM25 + dense + RRF), reranking, query rewriting, citations/grounding, failure modes (retrieval miss vs generation hallucination) | **Project 4:** Full **Hybrid RAG Document Assistant** (PDF/MD ingestion → search → rerank → cited streaming answers) + automated retrieval & faithfulness eval script |
| **6** | `week-06/` | AI Agents, Workflows & MCP | Agent vs workflow (when *not* to use an agent), ReAct / tool-calling loop **from scratch**, tool schemas & error recovery, short/long-term memory, stateful graph orchestration (e.g., LangGraph), human-in-the-loop interrupts, idempotency, **MCP (Model Context Protocol)** server & client | **Project 5 (Part 1):** Research/Ops Agent built first from scratch, then refactored into a stateful workflow connected to a custom MCP tool server |
| **7** | `week-07/` | Multi-Agent, A2A & AI Coding Agents | Multi-agent patterns (supervisor, handoff, parallel fan-out/reduce), **A2A (Agent-to-Agent)** protocol & agent cards/task contracts, automation pipelines & webhooks/queues, **AI Coding Agents** mastery (clear specs, repo instruction files, test-first loops, diff review, avoiding slop) | **Project 5 (Part 2):** Two-agent system communicating over an A2A contract + documented AI-assisted coding workflow with high test coverage |
| **8** | `week-08/` | Product Building, AI Security, Eval & Launch | **AI Security:** prompt injection (direct & indirect), jailbreaks, tool least-privilege, secret/PII redaction, output validation, rate limiting. **Evaluation:** golden datasets, deterministic assertions, LLM-as-a-judge biases, regression CI. **Ops/Product:** tracing/observability, Docker, simple UI, deployment, interview prep | **Project 5 (Final Capstone):** Hardened, evaluated, containerized AI product deployed + architecture README + 3 mock technical interviews (coding without AI + system design) |

---

## Topic Coverage Matrix (3 Videos → 8 Weeks)

- **Python for AI Engineering 2027:** Basics *(done)* · Core *(W1)* · OOP, Libraries, Async *(W2–W3)* · AI/ML/DL/GenAI readiness *(W3–W4)*
- **Learn Python This Way A to Z:** AI-assisted learning loop *(Daily)* · APIs & FastAPI *(W2, W4)* · `pytest` & debugging *(W2, W5, W7–W8)* · Document Assistant / RAG *(W5)* · Interview prep *(W8 + weekly verbal checks)*
- **2027 AI Plan:** AI Fundamentals & ML *(W3)* · GenAI & LLMs *(W4)* · Prompt Engineering *(W4)* · RAG & Vector DBs *(W5)* · AI Agents & Workflows *(W6–W7)* · MCP & A2A *(W6–W7)* · AI Coding Agents *(W7)* · Product Building *(W8)* · AI Security & Evaluation *(W5, W8)*

---

## What to Intentionally Skip (to Hit 2 Months Deeply)

- GUI toolkits (`tkinter`, `pygame`, `pyqt`) and full-stack template frameworks (`Django` templates)
- Advanced Python trivia (metaclasses, descriptor dark magic, custom C extensions)
- Training deep neural networks / LLMs from scratch (understand the *math & mechanics*, use APIs/open-weights for production)
- Collecting 10 overlapping agent frameworks — learn **raw Python first**, then **one** orchestration framework deeply
- Copying prompts/code without running, breaking, and explaining them

---

## Weekly Mastery Checkpoints (No Passing Without This)

At the end of every week, confirm you can do these **without AI**:
1. **Explain** the core architecture on a whiteboard/paper in 3 minutes.
2. **Code** a small core piece from scratch (e.g., W2: Pydantic model + FastAPI endpoint; W3: cosine similarity + gradient step; W5: chunker + retrieval scorer; W6: 40-line tool-calling loop).
3. **Debug** one failure case and write at least 3 meaningful tests / eval cases.
4. **Ship** a clean `git` commit history and short `README.md` inside that week's folder.

---

## Recommended Core Stack (Tailored to Gemini Free Tier + Production Skills)

> **Important note on Gemini Student Plan vs. Gemini API:** The 12-month Gemini Student consumer plan does **not** include paid API credits. Instead, use **Google AI Studio's Free Tier** (separate, free for everyone with a Google account) via the official **`google-genai`** SDK.
> - Expect strict project-level rate limits (e.g., ~5–15 RPM on Flash/Flash-Lite models + daily caps; `429 ResourceExhausted` if exceeded). This is actually great training: build **exponential backoff**, **concurrency semaphores**, **disk response caching**, and a **clean provider interface** (optional local `ollama` backup if you hit daily caps).
> - **Privacy rule:** Prompts on the free tier may be reviewed to improve Google products — never send personal secrets, passwords, or private PII.

- **Runtime:** Python 3.13 (already configured in `.venv`) — consider `uv` if you want faster installs
- **Week 1–2:** `pytest`, `pydantic`, `fastapi`, `uvicorn`, `httpx`, `python-dotenv`
- **Week 3:** `numpy`, `pandas`, `scikit-learn`, `matplotlib`
- **Week 4:** `google-genai` (Gemini Flash / Flash-Lite via AI Studio Free Tier) behind a swappable `LLMClient` adapter (+ optional local `ollama` fallback)
- **Week 5:** `pypdf` (or `pymupdf`), `rank-bm25`, `chromadb` or `qdrant-client`, Gemini embeddings or local `sentence-transformers`
- **Week 6–7:** Official `mcp` Python SDK, `langgraph` (after building the raw agent loop first)
- **Week 8:** `docker`, eval harness (`pytest` + golden-set runner), GitHub Actions CI, lightweight UI (Streamlit/Gradio or simple HTML/JS frontend), free-tier deploy (e.g., Render / Hugging Face Spaces / Railway)

---

## Dual-Track Outcomes (Interviews + Products)

- **Interview Readiness:**
  - Weekly Python live-coding drills without AI (strings, dicts, heaps, sliding window, sorting, parsing, async, OOP)
  - ML/AI fundamentals explanation (bias-variance, leakage, precision/recall, attention, embeddings, HNSW, RAG failure modes, agent reliability)
  - System design practice (rate-limited LLM gateway, RAG at 100k docs, safe tool-calling agent, eval pipeline)
- **Product Portfolio (5 Shippable Repos/Modules):**
  - Clean `git` history, architecture diagram, automated tests, cost/latency numbers, security checklist, and 1 live deployed capstone demo.

---

## Progress Tracker

- [x] Python Basics (`week-01/task1.py`–`task6.py`)
- [ ] Week 1 — Python Core Part 2 (`week-01/task7.py`+)
- [ ] Week 2 — OOP, Async, Pydantic, FastAPI, `pytest` (Project 1)
- [ ] Week 3 — Math Intuition, NumPy, Pandas, ML Lab (Project 2)
- [ ] Week 4 — LLMs, Transformers Intuition, Prompt Engineering (Project 3)
- [ ] Week 5 — Hybrid RAG, Vector DBs & RAG Eval (Project 4)
- [ ] Week 6 — Raw Agent Loop, Workflows & MCP (Project 5.1)
- [ ] Week 7 — Multi-Agent, A2A & AI Coding Agents (Project 5.2)
- [ ] Week 8 — Security, Evaluation, Docker & Interview Prep (Capstone)
