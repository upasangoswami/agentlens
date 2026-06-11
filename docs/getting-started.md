# Getting Started

## Install

```bash
git clone https://github.com/YOUR_USERNAME/agentlens.git
cd agentlens
uv venv --python 3.12 && source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Assess your first dataset

```bash
agentlens assess examples/sample_data/employees.csv
```

## Run the mini agent prototype

```bash
python examples/mini_agent.py
```

## Connect via MCP

Configure your MCP client to run `agentlens-mcp`, then call `profile_dataset_tool` with a file path.

## Next steps

- Complete the Week 1–2 prep exercises in the project document
- Extend the Profiler Agent (Week 3)
- Add LangGraph-based ReAct orchestration (Week 6)
