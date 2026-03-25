"""
Code Generator
根据实现计划生成完整的Python代码
"""

import json
import os
import re
import time
from typing import Dict, List
from pathlib import Path


class CodeGenerator:
    """代码生成器"""
    
    def __init__(self, plan_file: str):
        with open(plan_file, 'r', encoding='utf-8') as f:
            self.plan = json.load(f)
        self.module_name = self._get_module_name()
        self.base_dir = Path(self.module_name)
    
    def _get_module_name(self) -> str:
        """从论文标题生成模块名"""
        title = self.plan.get("paper_title", "agent_implementation")
        # 提取关键词
        words = re.findall(r'[A-Z][a-z]+', title)
        if not words:
            words = title.split()[:3]
        module = '_'.join([w.lower() for w in words[:3]])
        module = re.sub(r'[^\w_]', '', module)
        return module or "agent_implementation"
    
    def generate_all(self):
        """生成所有代码文件"""
        print(f"Generating code for: {self.plan['paper_title']}")
        print(f"Module name: {self.module_name}")
        
        # 创建目录结构
        self._create_directories()
        
        # 生成核心文件
        self._generate_init()
        self._generate_agent()
        self._generate_utils()
        self._generate_requirements()
        self._generate_tests()
        self._generate_readme()
        self._generate_readme_cn()
        
        # 为每个算法生成文件
        for algo in self.plan.get("key_algorithms", []):
            self._generate_algorithm(algo)
        
        print(f"\nCode generated in: {self.base_dir.absolute()}")
        return str(self.base_dir)
    
    def _create_directories(self):
        """创建目录结构"""
        self.base_dir.mkdir(exist_ok=True)
        (self.base_dir / "tests").mkdir(exist_ok=True)
        (self.base_dir / "examples").mkdir(exist_ok=True)
    
    def _generate_init(self):
        """生成__init__.py"""
        content = f'''"""
{self.plan['paper_title']}

Implementation of the paper: {self.plan['paper_id']}
"""

from .agent import Agent
from .utils import *

__version__ = "0.1.0"
__author__ = "Auto-generated"
__paper_id__ = "{self.plan['paper_id']}"

__all__ = [
    "Agent",
'''
        # 添加算法类到导出列表
        for algo in self.plan.get("key_algorithms", []):
            content += f'    "{algo["name"]}",\n'
        
        content += ''']
]'''
        
        self._write_file("__init__.py", content)
    
    def _generate_agent(self):
        """生成主Agent类"""
        content = f'''"""
Main Agent Implementation
Based on: {self.plan['paper_title']}
"""

import asyncio
from typing import Any, Dict, List, Optional, Callable
from dataclasses import dataclass, field
import json
import logging

from .utils import setup_logging, validate_input

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


@dataclass
class AgentState:
    """Agent state container"""
    memory: Dict[str, Any] = field(default_factory=dict)
    context: Dict[str, Any] = field(default_factory=dict)
    history: List[Dict] = field(default_factory=list)


class Agent:
    """
    Main Agent class implementing the paper's approach.
    
    Paper: {self.plan['paper_title']}
    arXiv ID: {self.plan['paper_id']}
    """
    
    def __init__(
        self,
        config: Optional[Dict] = None,
        tools: Optional[List[Callable]] = None,
        memory_backend: Optional[Any] = None
    ):
        """
        Initialize the agent.
        
        Args:
            config: Configuration dictionary
            tools: List of available tools/functions
            memory_backend: Optional memory storage backend
        """
        self.config = config or {{}}
        self.tools = tools or []
        self.memory_backend = memory_backend
        self.state = AgentState()
        
        # Initialize components
        self._setup_components()
        
        logger.info(f"Agent initialized: {{self.__class__.__name__}}")
    
    def _setup_components(self):
        """Setup agent components"""
        # Override in subclasses
        pass
    
    async def run(
        self,
        task: str,
        context: Optional[Dict] = None,
        max_iterations: int = 10
    ) -> Dict[str, Any]:
        """
        Run the agent on a task.
        
        Args:
            task: The task description
            context: Additional context
            max_iterations: Maximum number of iterations
            
        Returns:
            Result dictionary with output and metadata
        """
        logger.info(f"Starting task: {{task[:50]}}...")
        
        # Update context
        if context:
            self.state.context.update(context)
        
        # Main execution loop
        for iteration in range(max_iterations):
            logger.debug(f"Iteration {{iteration + 1}}/{{max_iterations}}")
            
            # Perceive
            observation = self._perceive(task)
            
            # Think
            reasoning = self._think(observation, task)
            
            # Act
            action = self._act(reasoning)
            
            # Update state
            self._update_state(observation, action)
            
            # Check if done
            if self._is_complete(task, action):
                break
        
        result = {{
            "output": action,
            "iterations": iteration + 1,
            "state": self._serialize_state()
        }}
        
        logger.info(f"Task completed in {{iteration + 1}} iterations")
        return result
    
    def _perceive(self, task: str) -> Dict[str, Any]:
        """Perceive the environment/task"""
        return {{
            "task": task,
            "context": self.state.context,
            "tools_available": len(self.tools)
        }}
    
    def _think(self, observation: Dict, goal: str) -> Dict[str, Any]:
        """Reasoning step"""
        # Base implementation - override for specific algorithms
        return {{
            "observation": observation,
            "goal": goal,
            "plan": []
        }}
    
    def _act(self, reasoning: Dict) -> Any:
        """Action step"""
        # Base implementation
        return reasoning
    
    def _update_state(self, observation: Dict, action: Any):
        """Update agent state"""
        self.state.history.append({{
            "observation": observation,
            "action": action,
            "timestamp": asyncio.get_event_loop().time()
        }})
        
        # Persist to memory backend if available
        if self.memory_backend:
            self._persist_memory()
    
    def _is_complete(self, task: str, action: Any) -> bool:
        """Check if task is complete"""
        # Override based on specific criteria
        return False
    
    def _serialize_state(self) -> Dict:
        """Serialize current state"""
        return {{
            "memory": self.state.memory,
            "context": self.state.context,
            "history_length": len(self.state.history)
        }}
    
    def _persist_memory(self):
        """Persist memory to backend"""
        if self.memory_backend:
            try:
                self.memory_backend.save(self.state.memory)
            except Exception as e:
                logger.error(f"Failed to persist memory: {{e}}")
    
    def reset(self):
        """Reset agent state"""
        self.state = AgentState()
        logger.info("Agent state reset")
    
    def get_history(self) -> List[Dict]:
        """Get execution history"""
        return self.state.history.copy()
'''
        
        self._write_file("agent.py", content)
    
    def _generate_utils(self):
        """生成工具函数"""
        content = '''"""
Utility functions
"""

import logging
import sys
from typing import Any, Dict, Optional
from functools import wraps
import time


def setup_logging(
    level: int = logging.INFO,
    format_str: Optional[str] = None
):
    """Setup logging configuration"""
    if format_str is None:
        format_str = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    logging.basicConfig(
        level=level,
        format=format_str,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


def validate_input(data: Dict, required_fields: list) -> bool:
    """Validate input data has required fields"""
    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")
    return True


def retry_on_error(max_retries: int = 3, delay: float = 1.0):
    """Decorator to retry function on error"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise
                    time.sleep(delay * (attempt + 1))
            return None
        return wrapper
    return decorator


def timer(func):
    """Decorator to time function execution"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        logging.getLogger(func.__module__).debug(
            f"{func.__name__} took {elapsed:.3f}s"
        )
        return result
    return wrapper


def safe_json_loads(data: str, default: Any = None) -> Any:
    """Safely load JSON string"""
    try:
        return json.loads(data)
    except (json.JSONDecodeError, TypeError):
        return default


class RateLimiter:
    """Simple rate limiter"""
    
    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            # Remove old calls
            self.calls = [c for c in self.calls if now - c < self.period]
            
            if len(self.calls) >= self.max_calls:
                sleep_time = self.period - (now - self.calls[0])
                if sleep_time > 0:
                    time.sleep(sleep_time)
            
            self.calls.append(time.time())
            return func(*args, **kwargs)
        return wrapper


class Cache:
    """Simple in-memory cache"""
    
    def __init__(self, ttl: float = 3600):
        self.ttl = ttl
        self._cache: Dict[str, tuple] = {}
    
    def get(self, key: str) -> Any:
        if key in self._cache:
            value, timestamp = self._cache[key]
            if time.time() - timestamp < self.ttl:
                return value
            del self._cache[key]
        return None
    
    def set(self, key: str, value: Any):
        self._cache[key] = (value, time.time())
    
    def clear(self):
        self._cache.clear()
'''
        
        self._write_file("utils.py", content)
    
    def _generate_algorithm(self, algo: Dict):
        """生成算法实现"""
        algo_name = algo["name"]
        algo_file = f"{algo_name.lower()}.py"
        
        content = f'''"""
{algo_name} Implementation

{algo["description"]}
"""

from typing import Any, Dict, List, Optional
import logging

logger = logging.getLogger(__name__)


class {algo_name}:
    """
    {algo["description"]}
    
    Complexity: {algo["complexity"]}
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize {algo_name}.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config or {{}}
        self._setup()
    
    def _setup(self):
        """Setup internal state"""
        pass
    
    def run(
        self,
        {', '.join([f"{inp}: Any" for inp in algo["inputs"]])}
    ) -> Dict[str, Any]:
        """
        Execute the algorithm.
        
        Args:
{chr(10).join([f"            {inp}: Input parameter" for inp in algo["inputs"]])}
            
        Returns:
            Dictionary with outputs: {algo["outputs"]}
        """
        logger.info(f"Running {algo_name}")
        
        # TODO: Implement algorithm logic
        # This is a placeholder implementation
        
        result = {{}}
{chr(10).join([f"        result['{out}'] = None  # TODO: Compute {out}" for out in algo["outputs"]])}
        
        return result
    
    def validate_inputs(self, **kwargs) -> bool:
        """Validate input parameters"""
        required = {algo["inputs"]}
        for field in required:
            if field not in kwargs:
                raise ValueError(f"Missing required input: {{field}}")
        return True
'''
        
        self._write_file(algo_file, content)
    
    def _generate_requirements(self):
        """生成requirements.txt"""
        deps = self.plan.get("dependencies", [])
        
        content = "# Auto-generated requirements\n"
        content += f"# Paper: {self.plan['paper_id']}\n\n"
        
        for dep in deps:
            content += f"{dep}\n"
        
        # 添加基础依赖
        content += "\n# Testing\npytest>=7.0\npytest-asyncio>=0.21\npytest-cov>=4.0\n\n"
        content += "# Development\nblack>=23.0\nflake8>=6.0\nmypy>=1.0\n"
        
        self._write_file("../requirements.txt", content)
    
    def _generate_tests(self):
        """生成测试文件"""
        # 主测试文件
        content = f'''"""
Tests for {self.module_name}
"""

import pytest
import asyncio
from unittest.mock import Mock, patch

from {self.module_name} import Agent
'''
        
        # 导入算法类
        for algo in self.plan.get("key_algorithms", []):
            content += f"from {self.module_name} import {algo['name']}\n"
        
        content += '''

# Fixtures
@pytest.fixture
def agent():
    """Create a basic agent instance"""
    return Agent()


@pytest.fixture
def mock_tools():
    """Create mock tools"""
    return [
        Mock(name="tool1"),
        Mock(name="tool2")
    ]


# Basic Tests
class TestAgent:
    """Test Agent class"""
    
    def test_agent_initialization(self):
        """Test agent can be initialized"""
        agent = Agent()
        assert agent is not None
        assert agent.config == {}
    
    def test_agent_with_config(self):
        """Test agent with configuration"""
        config = {{"key": "value"}}
        agent = Agent(config=config)
        assert agent.config == config
    
    @pytest.mark.asyncio
    async def test_agent_run(self, agent):
        """Test agent run method"""
        result = await agent.run("test task")
        assert "output" in result
        assert "iterations" in result
    
    def test_agent_reset(self, agent):
        """Test agent reset"""
        agent.reset()
        assert len(agent.state.history) == 0
    
    def test_get_history(self, agent):
        """Test getting history"""
        history = agent.get_history()
        assert isinstance(history, list)


# Algorithm Tests
'''
        
        # 为每个算法生成测试
        for algo in self.plan.get("key_algorithms", []):
            content += f'''
class Test{algo["name"]}:
    """Test {algo["name"]} algorithm"""
    
    def test_initialization(self):
        """Test algorithm initialization"""
        algo = {algo["name"]}()
        assert algo is not None
    
    def test_run(self):
        """Test algorithm execution"""
        algo = {algo["name"]}()
        result = algo.run(
            {', '.join([f'{inp}="test_{inp}"' for inp in algo["inputs"]])}
        )
        assert isinstance(result, dict)
'''
        
        # 集成测试
        content += '''

# Integration Tests
class TestIntegration:
    """Integration tests"""
    
    @pytest.mark.asyncio
    async def test_end_to_end(self):
        """Test end-to-end workflow"""
        agent = Agent()
        result = await agent.run("complex task")
        assert result is not None
        assert "output" in result
    
    @pytest.mark.asyncio
    async def test_with_tools(self, mock_tools):
        """Test agent with tools"""
        agent = Agent(tools=mock_tools)
        result = await agent.run("task requiring tools")
        assert result is not None


# Performance Tests
class TestPerformance:
    """Performance tests"""
    
    @pytest.mark.asyncio
    async def test_large_input(self):
        """Test with large input"""
        agent = Agent()
        large_task = "task " * 1000
        result = await agent.run(large_task)
        assert result is not None
'''
        
        self._write_file("tests/test_agent.py", content)
        
        # 生成pytest配置
        pytest_ini = '''[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short --strict-markers
markers =
    slow: marks tests as slow (deselect with '-m "not slow"')
    integration: marks tests as integration tests
'''
        self._write_file("../pytest.ini", pytest_ini)
    
    def _generate_readme(self):
        """生成英文README"""
        content = f'''# {self.module_name.replace("_", " ").title()}

Implementation of: **{self.plan["paper_title"]}**

- **arXiv ID**: {self.plan["paper_id"]}
- **Generated**: {time.strftime("%Y-%m-%d")}

[中文文档](README_CN.md)

## Overview

This is an implementation of the paper "{self.plan["paper_title"]}", focusing on agent-based AI systems.

### Main Contributions

'''
        
        for i, contrib in enumerate(self.plan.get("main_contributions", []), 1):
            content += f"{i}. {contrib}\n"
        
        content += f'''

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd {self.module_name}

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from {self.module_name} import Agent

# Create agent
agent = Agent()

# Run task
import asyncio
result = asyncio.run(agent.run("Your task here"))
print(result)
```

### With Configuration

```python
config = {{
    "max_iterations": 20,
    "timeout": 60
}}

agent = Agent(config=config)
```

### With Tools

```python
def my_tool(input_data):
    return f"Processed: {{input_data}}"

agent = Agent(tools=[my_tool])
```

## Key Algorithms

'''
        
        for algo in self.plan.get("key_algorithms", []):
            content += f'''### {algo["name"]}

{algo["description"]}

**Complexity**: {algo["complexity"]}

```python
from {self.module_name} import {algo["name"]}

algo = {algo["name"]}()
result = algo.run(
    {', '.join([f"{inp}=..." for inp in algo["inputs"]])}
)
```

'''
        
        content += f'''

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov={self.module_name}

# Run specific test
pytest tests/test_agent.py::TestAgent::test_agent_initialization
```

## Project Structure

```
{self.module_name}/
├── __init__.py
├── agent.py          # Main agent implementation
├── utils.py          # Utility functions
'''
        
        for algo in self.plan.get("key_algorithms", []):
            content += f"├── {algo['name'].lower()}.py  # {algo['name']} algorithm\n"
        
        content += f'''├── tests/
│   ├── test_agent.py
│   └── test_integration.py
├── examples/         # Usage examples
├── requirements.txt
└── README.md
```

## Dependencies

'''
        
        for dep in self.plan.get("dependencies", []):
            content += f"- {dep}\n"
        
        content += f'''

## License

MIT License - See LICENSE file for details.

## Citation

If you use this implementation, please cite the original paper:

```bibtex
@article{{{self.plan["paper_id"].replace("/", "_")},
  title = {{{self.plan["paper_title"]}}},
  journal = {{arXiv preprint arXiv:{self.plan["paper_id"]}}},
  year = {{2025}}
}}
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
'''
        
        self._write_file("../README.md", content)
    
    def _generate_readme_cn(self):
        """生成中文README"""
        content = f'''# {self.module_name.replace("_", " ").title()}

论文实现: **{self.plan["paper_title"]}**

- **arXiv ID**: {self.plan["paper_id"]}
- **生成日期**: {time.strftime("%Y-%m-%d")}

[English Documentation](README.md)

## 概述

这是论文 "{self.plan["paper_title"]}" 的实现，专注于基于Agent的AI系统。

### 主要贡献

'''
        
        for i, contrib in enumerate(self.plan.get("main_contributions", []), 1):
            content += f"{i}. {contrib}\n"
        
        content += f'''

## 安装

```bash
# 克隆仓库
git clone <repository-url>
cd {self.module_name}

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

### 基本用法

```python
from {self.module_name} import Agent

# 创建Agent
agent = Agent()

# 运行任务
import asyncio
result = asyncio.run(agent.run("你的任务"))
print(result)
```

### 使用配置

```python
config = {{
    "max_iterations": 20,
    "timeout": 60
}}

agent = Agent(config=config)
```

### 使用工具

```python
def my_tool(input_data):
    return f"处理结果: {{input_data}}"

agent = Agent(tools=[my_tool])
```

## 核心算法

'''
        
        for algo in self.plan.get("key_algorithms", []):
            content += f'''### {algo["name"]}

{algo["description"]}

**复杂度**: {algo["complexity"]}

```python
from {self.module_name} import {algo["name"]}

algo = {algo["name"]}()
result = algo.run(
    {', '.join([f"{inp}=..." for inp in algo["inputs"]])}
)
```

'''
        
        content += f'''

## 测试

```bash
# 运行所有测试
pytest

# 运行覆盖率测试
pytest --cov={self.module_name}

# 运行特定测试
pytest tests/test_agent.py::TestAgent::test_agent_initialization
```

## 项目结构

```
{self.module_name}/
├── __init__.py
├── agent.py          # 主Agent实现
├── utils.py          # 工具函数
'''
        
        for algo in self.plan.get("key_algorithms", []):
            content += f"├── {algo['name'].lower()}.py  # {algo['name']}算法\n"
        
        content += f'''├── tests/
│   ├── test_agent.py
│   └── test_integration.py
├── examples/         # 使用示例
├── requirements.txt
└── README.md
```

## 依赖项

'''
        
        for dep in self.plan.get("dependencies", []):
            content += f"- {dep}\n"
        
        content += f'''

## 许可证

MIT许可证 - 详见LICENSE文件。

## 引用

如果使用本实现，请引用原始论文：

```bibtex
@article{{{self.plan["paper_id"].replace("/", "_")},
  title = {{{self.plan["paper_title"]}}},
  journal = {{arXiv preprint arXiv:{self.plan["paper_id"]}}},
  year = {{2025}}
}}
```

## 贡献

欢迎贡献！请随时提交Pull Request。
'''
        
        self._write_file("../README_CN.md", content)
    
    def _write_file(self, filename: str, content: str):
        """写入文件"""
        if filename.startswith("../"):
            filepath = self.base_dir.parent / filename[3:]
        else:
            filepath = self.base_dir / filename
        
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"  Generated: {filepath}")


def main():
    """主函数"""
    import sys
    
    if len(sys.argv) < 2:
        # 查找最新的plan文件
        plan_files = [f for f in os.listdir('.') if f.startswith('plan_') and f.endswith('.json')]
        if not plan_files:
            print("No plan file found. Run analyze_paper.py first.")
            return
        plan_file = sorted(plan_files)[-1]
    else:
        plan_file = sys.argv[1]
    
    print(f"Using plan file: {plan_file}")
    
    generator = CodeGenerator(plan_file)
    generator.generate_all()


if __name__ == "__main__":
    import time
    main()
