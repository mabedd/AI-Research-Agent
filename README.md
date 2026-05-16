# AI Research Assistant

An AI-powered research assistant built with:

- LangChain
- OpenAI
- DuckDuckGo Search
- Wikipedia
- Python
- Docker

The assistant can:

- Search the web
- Query Wikipedia
- Generate structured research responses
- Create Word (.docx) research reports with formatted tables
- Run inside Docker
- Be deployed to OpenShift/Kubernetes

---

# Features

- Structured AI outputs using Pydantic
- Tool-calling agent architecture
- Automatic Word document generation
- Real Word tables (not Markdown)
- Dockerized deployment
- OpenShift-ready architecture

---

# Project Structure

```bash
research-agent/
│
├── main.py
├── tools.py
├── requirements.txt
├── Dockerfile
├── .gitignore
├── README.md
└── .env
```

---

# Requirements

- Python 3.12+
- OpenAI API Key
- Docker (optional)

---

# Installation

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd research-agent
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create `.env`

```env
OPENAI_API_KEY=your_api_key_here
```

---

# Run Locally

```bash
python main.py
```

Example:

```text
Welcome to the AI Research Assistant!
Enter your research query:
```

---

# Docker

## Build Image

```bash
docker build -t research-agent .
```

---

## Run Container

```bash
docker run -it --env-file .env research-agent
```

---

# OpenShift Deployment

This project is designed to be containerized and deployed to:

- OpenShift
- Kubernetes
- Docker Swarm
- Cloud Run
- ECS

Recommended production architecture:

```text
Client
   ↓
FastAPI
   ↓
LangChain Agent
   ↓
Research Tools
```

---

# Current Tools

## Web Search

Uses DuckDuckGo search.

## Wikipedia

Queries factual information from Wikipedia.

## Word Export

Generates `.docx` reports with:

- headings
- summaries
- formatted tables
- sources

---

# Example Research Output

- Topic
- Summary
- Sources
- Tables
- Word document export

---

# Technologies

- LangChain
- LangGraph
- OpenAI
- Python-Docx
- Pydantic
- Docker

---

# Future Improvements

- FastAPI REST API
- Streaming responses
- Persistent storage
- PDF export
- OpenShift deployment manifests
- RAG integration
- Multi-agent workflows
- Vector database integration

---

# License

MIT
