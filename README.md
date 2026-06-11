# AgentLens

**Agentic AI for automated data quality assessment.**

AgentLens autonomously profiles datasets, identifies quality issues (missing values, schema drift, semantic anomalies), and suggests remediations. It exposes capabilities as [MCP](https://modelcontextprotocol.io/) tools for integration with AI assistants like Claude Desktop and Cursor.

## Why AgentLens?

Traditional data quality tools (Great Expectations, dbt tests) rely on manually configured rules. AgentLens combines statistical profiling with LLM-powered agents to discover issues that static rules miss — and optionally suggest fixes.

## Features (roadmap)

- **Profiler Agent** — distributions, nulls, cardinality, uniqueness
- **Schema Agent** — type inference, naming checks, schema drift
- **Anomaly Agent** — semantic anomaly detection via embeddings + LLM reasoning
- **Orchestrator Agent** — ReAct loop coordinating specialist agents
- **Remediation Agent** — fix suggestions with executable transformation code
- **MCP Server** — use AgentLens from any MCP-compatible assistant
- **CLI** — `agentlens assess <path>` for quick assessments

## Requirements

- Python 3.11+
- [UV](https://docs.astral.sh/uv/) (recommended) or pip
- [Ollama](https://ollama.com/) (local LLM) or AWS Bedrock credentials

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/agentlens.git
cd agentlens

# Using UV (recommended)
uv venv --python 3.12
source .venv/bin/activate
uv pip install -e ".[dev]"

# Or using pip
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Quick Start

### CLI assessment

```bash
agentlens assess examples/sample_data/employees.csv
agentlens assess examples/sample_data/employees.csv --report json
```

### Python API

```python
import pandas as pd
from agentlens.agents.orchestrator import OrchestratorAgent

df = pd.read_csv("examples/sample_data/employees.csv")
report = OrchestratorAgent().assess(df)
print(report.to_dict())
```

### Mini end-to-end prototype

```bash
python examples/mini_agent.py
python examples/mini_agent.py path/to/your/data.csv
```

### MCP server (Claude Desktop / Cursor)

Add to your MCP config:

```json
{
  "mcpServers": {
    "agentlens": {
      "command": "agentlens-mcp"
    }
  }
}
```

Available tools: `profile_dataset_tool`, `check_nulls`.

## LLM Configuration

Copy `.env.example` to `.env` and configure your provider:

```bash
# Local (Ollama)
AGENTLENS_LLM_MODEL=ollama/llama3.2

# AWS Bedrock
AGENTLENS_LLM_MODEL=bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0
AWS_REGION=us-east-1
```

## Development

```bash
# Run tests
pytest

# Lint
ruff check src tests examples

# Type check
mypy src
```

## Project Structure

```
agentlens/
├── src/agentlens/
│   ├── agents/          # Specialist + orchestrator agents
│   ├── tools/           # Agent-callable profiling tools
│   ├── profilers/       # Statistical profiling engine
│   ├── mcp/             # MCP server
│   ├── llm.py           # LiteLLM abstraction
│   └── cli.py           # Command-line interface
├── tests/
├── examples/
├── docs/
└── .github/workflows/
```

## License

MIT — see [LICENSE](LICENSE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
