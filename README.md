# Mecha Machines

Implementation of: **Mecha-nudges for Machines**

- **arXiv ID**: 2603.23433v1
- **Generated**: 2026-03-25

[中文文档](README_CN.md)

## Overview

This is an implementation of the paper "Mecha-nudges for Machines", focusing on agent-based AI systems.

### Main Contributions

1. mecha-nudges: changes to how choices are presented that systematically influence ai agents without degrading the decision environment for humans


## Installation

```bash
# Clone the repository
git clone <repository-url>
cd mecha_machines

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from mecha_machines import Agent

# Create agent
agent = Agent()

# Run task
import asyncio
result = asyncio.run(agent.run("Your task here"))
print(result)
```

### With Configuration

```python
config = {
    "max_iterations": 20,
    "timeout": 60
}

agent = Agent(config=config)
```

### With Tools

```python
def my_tool(input_data):
    return f"Processed: {input_data}"

agent = Agent(tools=[my_tool])
```

## Key Algorithms

### BaseAgent

Base agent with perception, reasoning, and action capabilities

**Complexity**: O(1) per step

```python
from mecha_machines import BaseAgent

algo = BaseAgent()
result = algo.run(
    observation=..., goal=..., memory=...
)
```



## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=mecha_machines

# Run specific test
pytest tests/test_agent.py::TestAgent::test_agent_initialization
```

## Project Structure

```
mecha_machines/
├── __init__.py
├── agent.py          # Main agent implementation
├── utils.py          # Utility functions
├── baseagent.py  # BaseAgent algorithm
├── tests/
│   ├── test_agent.py
│   └── test_integration.py
├── examples/         # Usage examples
├── requirements.txt
└── README.md
```

## Dependencies

- typing-extensions


## License

MIT License - See LICENSE file for details.

## Citation

If you use this implementation, please cite the original paper:

```bibtex
@article{2603.23433v1,
  title = {Mecha-nudges for Machines},
  journal = {arXiv preprint arXiv:2603.23433v1},
  year = {2025}
}
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
