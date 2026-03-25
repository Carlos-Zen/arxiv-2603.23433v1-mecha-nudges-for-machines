# Mecha Machines

论文实现: **Mecha-nudges for Machines**

- **arXiv ID**: 2603.23433v1
- **生成日期**: 2026-03-25

[English Documentation](README.md)

## 概述

这是论文 "Mecha-nudges for Machines" 的实现，专注于基于Agent的AI系统。

### 主要贡献

1. mecha-nudges: changes to how choices are presented that systematically influence ai agents without degrading the decision environment for humans


## 安装

```bash
# 克隆仓库
git clone <repository-url>
cd mecha_machines

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

### 基本用法

```python
from mecha_machines import Agent

# 创建Agent
agent = Agent()

# 运行任务
import asyncio
result = asyncio.run(agent.run("你的任务"))
print(result)
```

### 使用配置

```python
config = {
    "max_iterations": 20,
    "timeout": 60
}

agent = Agent(config=config)
```

### 使用工具

```python
def my_tool(input_data):
    return f"处理结果: {input_data}"

agent = Agent(tools=[my_tool])
```

## 核心算法

### BaseAgent

Base agent with perception, reasoning, and action capabilities

**复杂度**: O(1) per step

```python
from mecha_machines import BaseAgent

algo = BaseAgent()
result = algo.run(
    observation=..., goal=..., memory=...
)
```



## 测试

```bash
# 运行所有测试
pytest

# 运行覆盖率测试
pytest --cov=mecha_machines

# 运行特定测试
pytest tests/test_agent.py::TestAgent::test_agent_initialization
```

## 项目结构

```
mecha_machines/
├── __init__.py
├── agent.py          # 主Agent实现
├── utils.py          # 工具函数
├── baseagent.py  # BaseAgent算法
├── tests/
│   ├── test_agent.py
│   └── test_integration.py
├── examples/         # 使用示例
├── requirements.txt
└── README.md
```

## 依赖项

- typing-extensions


## 许可证

MIT许可证 - 详见LICENSE文件。

## 引用

如果使用本实现，请引用原始论文：

```bibtex
@article{2603.23433v1,
  title = {Mecha-nudges for Machines},
  journal = {arXiv preprint arXiv:2603.23433v1},
  year = {2025}
}
```

## 贡献

欢迎贡献！请随时提交Pull Request。
