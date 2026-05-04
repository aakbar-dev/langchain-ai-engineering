# 🤖 LangChain AI Engineering Portfolio

> **End-to-end GenAI engineering portfolio** covering multi-provider LLM integration,
> agent tool-calling, chain routing, persistent RAG with reranking, and a real-world
> AI-powered job search pipeline — built with production-grade patterns.

---

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Repository Structure](#repository-structure)
- [Modules](#modules)
- [Key Engineering Patterns](#key-engineering-patterns)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Related Projects](#related-projects)

---

## Project Overview

This portfolio demonstrates hands-on GenAI engineering across five progressive modules,
from foundational prompt engineering to a production-style AI pipeline applied to a
real financial services use case.

**Core design principle:** Every module uses a shared `llm_factory` that abstracts
provider selection behind a single number — swap between 5 LLM providers without
changing any application code.

```python
from shared.llm_factory import get_llm

llm = get_llm(2)   # 2 = Groq / Llama 3.3 — change to 1,3,4,5 for other providers
```

| # | Provider | Model |
|---|----------|-------|
| 1 | OpenAI | gpt-4o-mini |
| 2 | Groq | llama-3.3-70b-versatile |
| 3 | Google | gemini-2.5-flash |
| 4 | DeepSeek | deepseek-chat |
| 5 | Cohere | command-r-plus-08-2024 |

---

## Repository Structure

```
langchain-ai-engineering/
│
├── shared/
│   ├── llm_factory.py              # Multi-provider LLM factory (core shared module)
│   └── __init__.py
│
├── 01_prompts_and_parsers/
│   └── 01_prompts_templates_parsers.ipynb
│
├── 02_chains/
│   └── 02_router_chain.ipynb
│
├── 03_agents_and_tools/
│   └── 03_agents_and_tools.ipynb
│
├── 04_persistent_rag/
│   └── 04_persistent_rag_system.ipynb
│
├── 05_job_search_pipeline/
│   └── 05_job_search_pipeline.ipynb
│
├── docs/
│   └── images/                     # Architecture diagrams and screenshots
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Modules

### Module 01 — Prompts, Templates & Output Parsers
**File:** `01_prompts_and_parsers/01_prompts_templates_parsers.ipynb`

Covers the foundational LangChain prompt engineering stack:

- **`ChatPromptTemplate`** — reusable, parameterized prompts across all providers
- **Style transformation** — rewrite text into any target tone using LLM
- **`StructuredOutputParser`** — extract typed fields (gift, delivery_days, price_value) from free-form LLM output
- **Conversation memory** — `ConversationBufferMemory` (full history) vs `WindowMemory(k=n)` (token-efficient)

```python
# Extract structured data from unstructured text
output_dict = output_parser.parse(response.content)
print(output_dict.get('delivery_days'))   # → "2"
print(output_dict.get('gift'))            # → "True"
```

---

### Module 02 — Router Chain
**File:** `02_chains/02_router_chain.ipynb`

A **Router Chain** that dynamically routes user queries to specialist sub-chains based on topic classification.

```
User Query → Router LLM (classifies) → Physics / Math / History / CS / Default
```

The router outputs structured JSON for deterministic routing decisions — the same
pattern used in enterprise AI agent tool selection and multi-agent orchestration.

```python
# Router classifies "What is black body radiation?" → physics chain
result = chain.invoke({"input": "What is black body radiation?"})
# → Routed to: [physics]
```

---

### Module 03 — Agents & Tool Calling
**File:** `03_agents_and_tools/03_agents_and_tools.ipynb`

AI agents that autonomously decide which tools to call using the **ReAct** (Reason + Act) loop.

```
User Input → Agent (Think → Act → Observe → Think...) → Final Answer
```

**Tools demonstrated:**

| Tool | Type | Purpose |
|------|------|---------|
| `llm-math` | Built-in | Mathematical calculations |
| `wikipedia` | Built-in | Real-world knowledge lookup |
| `PythonREPLTool` | Built-in | Execute Python code dynamically |
| `grade_answer` | **Custom @tool** | Domain-specific answer grading |
| `get_today` | **Custom @tool** | Inject real-world date context |

```python
# Define a custom tool in 6 lines
from langchain_core.tools import tool

@tool
def grade_answer(student_answer: str, expected_answer: str) -> str:
    """Grades a student's answer and gives feedback."""
    ...
```

---

### Module 04 — Persistent RAG System
**File:** `04_persistent_rag/04_persistent_rag_system.ipynb`

Production-oriented RAG system with persistent storage, dual embedding comparison, and cross-encoder reranking.

**Architecture:**
```
INGESTION (run once)
PDF Files → PyPDFLoader → Chunking (1000 chars / 150 overlap)
    → HuggingFace Embeddings → ChromaDB (persisted to disk)

QUERY (every request)
Question → Embed → ChromaDB similarity search (top-20)
    → CrossEncoder rerank (top-4) → LLM synthesis → Answer + Sources
```

**Three retrieval approaches compared:**

| Approach | Model | Reranking | Use case |
|----------|-------|-----------|---------|
| Baseline | MiniLM-L6-v2 | ❌ | Fast, lightweight |
| Better recall | BGE-base-en | ❌ | Higher accuracy |
| **Best** | BGE-base-en | ✅ CrossEncoder | Production quality |

```python
# Persistent — reload without re-embedding on next session
vectorstore = Chroma(persist_directory="rag_project/vector_db/chroma_bge", ...)

# Grounded answers with source citation
answer, sources = ask_with_sources("What does the policy say about X?")
# Sources: ['policy.pdf, page 3', 'policy.pdf, page 7']
```

---

### Module 05 — AI-Powered Job Search Pipeline
**File:** `05_job_search_pipeline/05_job_search_pipeline.ipynb`

End-to-end pipeline applied to a **real financial services use case**: automatically
evaluate job-resume fit across multiple job postings using an LLM scoring chain.

```
Resume (.docx) ──┐
                 ├──► LLM Scoring Chain ──► fit_score + fit_label + gaps
Job URLs ────────┘                               │
  → requests + BeautifulSoup (scrape)            ▼
  → Title, location, job text           Ranked Shortlist (.csv)
  → Location scoring (Irving priority)
```

**LLM output per job:**
```json
{
  "fit_score": 87,
  "fit_label": "strong_fit",
  "reason_short": "10+ years production support with Oracle and Python aligns directly.",
  "matching_points": ["Oracle DBA experience", "Python automation", "Financial services domain"],
  "gaps": ["No C# experience mentioned"],
  "should_keep": true
}
```

This scoring pattern — LLM-as-judge with structured output — mirrors enterprise
AI pipelines for document classification, compliance screening, and risk scoring.

---

## Key Engineering Patterns

| Pattern | Where | Enterprise Relevance |
|---------|-------|---------------------|
| **Provider abstraction** | `shared/llm_factory.py` | Swap models without changing application code |
| **Structured JSON output** | Module 02, 05 | Deterministic, parseable LLM responses |
| **Custom @tool decorator** | Module 03 | Define domain tools agents can call autonomously |
| **ReAct agent loop** | Module 03 | Think → Act → Observe cycle powering AI agents |
| **Persistent vector store** | Module 04 | Index once, query forever — production deployment |
| **Reranking pipeline** | Module 04 | CrossEncoder for precision over embedding similarity |
| **LLM-as-judge scoring** | Module 05 | AI evaluation pattern used in enterprise systems |
| **Source citation** | Module 04 | Every answer traceable to source document + page |

---

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| **LLM Providers** | OpenAI, Groq, Google Gemini, DeepSeek, Cohere |
| **Orchestration** | LangChain, LangChain-Core, LangChain-Community |
| **Vector Store** | ChromaDB (persistent) |
| **Embeddings** | HuggingFace sentence-transformers (MiniLM, BGE) |
| **Reranking** | BAAI/bge-reranker-base (CrossEncoder) |
| **Agent Framework** | LangChain ReAct Agents, Tool Calling |
| **Web Scraping** | requests, BeautifulSoup |
| **Data** | pandas, python-docx |
| **Language** | Python 3.12 |
| **Environment** | Jupyter Notebooks, python-dotenv |

---

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/aakbar-dev/langchain-ai-engineering.git
cd langchain-ai-engineering
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up API keys
```bash
cp .env.example .env
# Edit .env and add your API keys
```

At minimum, get a **free Groq API key** at [console.groq.com](https://console.groq.com) —
all notebooks default to Groq so you can run everything without a paid OpenAI account.

### 5. Run notebooks
```bash
jupyter notebook
```

Open any module notebook and run cells sequentially.
Change `get_llm(n)` to switch providers.

---

## Related Projects

- **[rag-desktop-app](https://github.com/aakbar-dev/rag-desktop-app)** — Production-grade
  multi-modal RAG system with PDF, audio, video, and image ingestion. Includes a
  50-query validation framework that achieved 100% pass rate, full audit trail,
  and performance baselines — built with enterprise deployment standards.

---

## About

**Mohammed Akbar** — Senior Production Engineer & AI Practitioner  
Irving, TX | [GitHub](https://github.com/aakbar-dev)

> These projects represent self-directed AI engineering development,
> built alongside 10+ years of enterprise production engineering experience
> in regulated financial services environments (DTCC, Verizon, Raymond James).
