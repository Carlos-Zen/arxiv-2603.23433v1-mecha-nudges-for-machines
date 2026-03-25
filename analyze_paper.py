"""
Paper Analyzer
分析论文内容并提取可实现的算法/方法
"""

import json
import os
import re
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class AlgorithmComponent:
    """算法组件"""
    name: str
    description: str
    inputs: List[str]
    outputs: List[str]
    pseudocode: str
    complexity: str


@dataclass
class ImplementationPlan:
    """实现计划"""
    paper_id: str
    paper_title: str
    main_contributions: List[str]
    key_algorithms: List[AlgorithmComponent]
    dependencies: List[str]
    file_structure: Dict[str, str]
    test_cases: List[Dict]


class PaperAnalyzer:
    """论文分析器"""
    
    def __init__(self):
        self.keywords = {
            "algorithm": ["algorithm", "procedure", "method", "approach", "framework"],
            "architecture": ["architecture", "model", "network", "system", "design"],
            "evaluation": ["experiment", "evaluation", "benchmark", "dataset", "metric"],
            "implementation": ["implementation", "code", "pseudo-code", "algorithm"]
        }
    
    def analyze_paper(self, paper: Dict) -> ImplementationPlan:
        """
        分析论文并生成实现计划
        
        Args:
            paper: 论文信息字典
            
        Returns:
            实现计划
        """
        title = paper.get("title", "")
        summary = paper.get("summary", "")
        arxiv_id = paper.get("arxiv_id", "")
        
        # 提取主要贡献
        contributions = self._extract_contributions(summary)
        
        # 识别关键算法
        algorithms = self._extract_algorithms(summary)
        
        # 确定依赖
        dependencies = self._extract_dependencies(summary)
        
        # 生成文件结构
        file_structure = self._generate_file_structure(title, algorithms)
        
        # 生成测试用例
        test_cases = self._generate_test_cases(algorithms)
        
        return ImplementationPlan(
            paper_id=arxiv_id,
            paper_title=title,
            main_contributions=contributions,
            key_algorithms=algorithms,
            dependencies=dependencies,
            file_structure=file_structure,
            test_cases=test_cases
        )
    
    def _extract_contributions(self, text: str) -> List[str]:
        """提取论文主要贡献"""
        contributions = []
        
        # 常见贡献模式
        patterns = [
            r'we propose\s+([^\.]+)',
            r'we introduce\s+([^\.]+)',
            r'we present\s+([^\.]+)',
            r'our (?:main |key )?contribution[^:]*:\s*([^\.\n]+)',
            r'(?:novel|new)\s+(?:approach|method|framework|algorithm)\s+(?:for|to)\s+([^\.]+)',
        ]
        
        text_lower = text.lower()
        for pattern in patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            contributions.extend(matches[:3])  # 限制数量
        
        # 去重并清理
        contributions = list(set([c.strip() for c in contributions if len(c) > 10]))
        
        return contributions[:5] if contributions else ["Novel agent-based approach"]
    
    def _extract_algorithms(self, text: str) -> List[AlgorithmComponent]:
        """提取算法组件"""
        algorithms = []
        
        # 识别算法名称
        algo_patterns = [
            r'(?:Algorithm|Procedure)\s+(\d+)[:\s]+([^\.\n]+)',
            r'(?:called|named)\s+["\']?([^"\']+(?:algorithm|method|approach))["\']?',
            r'(\w+(?:-\w+)*)\s+(?:algorithm|method|approach|framework)',
        ]
        
        text_lower = text.lower()
        
        # 基于关键词识别算法类型
        if "multi-agent" in text_lower or "multiagent" in text_lower:
            algorithms.append(AlgorithmComponent(
                name="MultiAgentCoordinator",
                description="Coordinates multiple agents to solve complex tasks",
                inputs=["task_description", "agent_pool", "constraints"],
                outputs=["agent_assignments", "execution_plan"],
                pseudocode="""def coordinate_agents(task, agents):
    assignments = []
    for subtask in decompose(task):
        best_agent = select_best_agent(subtask, agents)
        assignments.append((subtask, best_agent))
    return assignments""",
                complexity="O(n*m) where n=subtasks, m=agents"
            ))
        
        if "planning" in text_lower or "planner" in text_lower:
            algorithms.append(AlgorithmComponent(
                name="TaskPlanner",
                description="Plans task execution with step-by-step reasoning",
                inputs=["goal", "available_tools", "context"],
                outputs=["plan", "expected_outcome"],
                pseudocode="""def plan_task(goal, tools, context):
    steps = []
    current_state = context
    while not goal_reached(current_state, goal):
        next_action = select_best_action(current_state, goal, tools)
        steps.append(next_action)
        current_state = simulate(current_state, next_action)
    return steps""",
                complexity="O(d*b) where d=depth, b=branching factor"
            ))
        
        if "tool" in text_lower or "api" in text_lower:
            algorithms.append(AlgorithmComponent(
                name="ToolSelector",
                description="Selects appropriate tools for given tasks",
                inputs=["task", "available_tools", "tool_descriptions"],
                outputs=["selected_tools", "execution_order"],
                pseudocode="""def select_tools(task, tools):
    relevant = []
    for tool in tools:
        if is_relevant(tool, task):
            relevant.append(tool)
    return rank_by_utility(relevant, task)""",
                complexity="O(n) where n=number of tools"
            ))
        
        if "reasoning" in text_lower or "chain-of-thought" in text_lower:
            algorithms.append(AlgorithmComponent(
                name="ChainOfThoughtReasoner",
                description="Performs step-by-step reasoning for complex problems",
                inputs=["question", "context", "reasoning_steps"],
                outputs=["answer", "reasoning_trace"],
                pseudocode="""def reason(question, context):
    thoughts = []
    current = question
    for step in range(max_steps):
        thought = generate_thought(current, context)
        thoughts.append(thought)
        if is_final_answer(thought):
            break
        current = update_question(current, thought)
    return synthesize_answer(thoughts)""",
                complexity="O(k) where k=reasoning steps"
            ))
        
        # 如果没有识别到特定算法，添加通用Agent
        if not algorithms:
            algorithms.append(AlgorithmComponent(
                name="BaseAgent",
                description="Base agent with perception, reasoning, and action capabilities",
                inputs=["observation", "goal", "memory"],
                outputs=["action", "updated_memory"],
                pseudocode="""def run_agent(observation, goal, memory):
    perception = perceive(observation)
    reasoning = think(perception, goal, memory)
    action = act(reasoning)
    memory = update_memory(memory, perception, action)
    return action, memory""",
                complexity="O(1) per step"
            ))
        
        return algorithms
    
    def _extract_dependencies(self, text: str) -> List[str]:
        """提取依赖库"""
        deps = []
        text_lower = text.lower()
        
        # Python标准库
        if "async" in text_lower or "concurrent" in text_lower:
            deps.extend(["asyncio", "aiohttp"])
        
        if "http" in text_lower or "api" in text_lower or "web" in text_lower:
            deps.extend(["requests", "httpx"])
        
        if "data" in text_lower or "json" in text_lower:
            deps.append("pydantic")
        
        if "llm" in text_lower or "language model" in text_lower:
            deps.extend(["openai", "anthropic"])
        
        if "vector" in text_lower or "embedding" in text_lower:
            deps.extend(["numpy", "scikit-learn"])
        
        if "graph" in text_lower or "network" in text_lower:
            deps.append("networkx")
        
        # 基础依赖
        base_deps = ["typing-extensions"]
        
        return list(set(deps + base_deps))
    
    def _generate_file_structure(self, title: str, algorithms: List[AlgorithmComponent]) -> Dict[str, str]:
        """生成文件结构"""
        # 从标题生成模块名
        module_name = re.sub(r'[^\w]', '_', title.lower())[:30].strip('_')
        
        structure = {
            f"{module_name}/__init__.py": f"\"\"\"{title}\"\"\"\n\nfrom .agent import Agent\nfrom .utils import *\n\n__version__ = '0.1.0'",
            f"{module_name}/agent.py": "Main agent implementation",
            f"{module_name}/utils.py": "Utility functions",
            f"tests/test_agent.py": "Unit tests for agent",
            f"tests/test_integration.py": "Integration tests",
            "requirements.txt": "Python dependencies",
            "README.md": "Documentation (English)",
            "README_CN.md": "Documentation (Chinese)",
        }
        
        # 为每个算法添加文件
        for algo in algorithms:
            algo_file = f"{module_name}/{algo.name.lower()}.py"
            structure[algo_file] = f"Implementation of {algo.name}"
        
        return structure
    
    def _generate_test_cases(self, algorithms: List[AlgorithmComponent]) -> List[Dict]:
        """生成测试用例"""
        test_cases = [
            {
                "name": "test_basic_functionality",
                "description": "Test basic agent functionality",
                "input": {"task": "simple task", "context": {}},
                "expected": {"success": True}
            },
            {
                "name": "test_error_handling",
                "description": "Test error handling",
                "input": {"task": "invalid task", "context": None},
                "expected": {"error": "ValueError"}
            },
            {
                "name": "test_performance",
                "description": "Test performance with large input",
                "input": {"task": "complex task", "iterations": 100},
                "expected": {"execution_time": "< 1s"}
            }
        ]
        
        # 为每个算法添加特定测试
        for algo in algorithms:
            test_cases.append({
                "name": f"test_{algo.name.lower()}",
                "description": f"Test {algo.name} algorithm",
                "input": {k: f"sample_{k}" for k in algo.inputs},
                "expected": {k: f"expected_{k}" for k in algo.outputs}
            })
        
        return test_cases
    
    def generate_implementation_guide(self, plan: ImplementationPlan) -> str:
        """生成实现指南"""
        guide = f"""# Implementation Guide: {plan.paper_title}

## Paper ID
{plan.paper_id}

## Main Contributions
"""
        for i, contrib in enumerate(plan.main_contributions, 1):
            guide += f"{i}. {contrib}\n"
        
        guide += "\n## Key Algorithms\n\n"
        for algo in plan.key_algorithms:
            guide += f"### {algo.name}\n"
            guide += f"**Description:** {algo.description}\n\n"
            guide += f"**Complexity:** {algo.complexity}\n\n"
            guide += f"**Inputs:** {', '.join(algo.inputs)}\n\n"
            guide += f"**Outputs:** {', '.join(algo.outputs)}\n\n"
            guide += f"**Pseudocode:**\n```python\n{algo.pseudocode}\n```\n\n"
        
        guide += "## Dependencies\n\n"
        for dep in plan.dependencies:
            guide += f"- {dep}\n"
        
        guide += "\n## File Structure\n\n```\n"
        for file, desc in plan.file_structure.items():
            guide += f"{file}  # {desc}\n"
        guide += "```\n\n"
        
        guide += "## Test Cases\n\n"
        for test in plan.test_cases:
            guide += f"### {test['name']}\n"
            guide += f"- Description: {test['description']}\n"
            guide += f"- Input: {test['input']}\n"
            guide += f"- Expected: {test['expected']}\n\n"
        
        return guide


def main():
    """主函数"""
    # 读取最新论文
    if not os.path.exists("latest_papers.json"):
        print("No latest_papers.json found. Run fetch_paper.py first.")
        return
    
    with open("latest_papers.json", 'r', encoding='utf-8') as f:
        papers = json.load(f)
    
    if not papers:
        print("No papers to analyze.")
        return
    
    analyzer = PaperAnalyzer()
    
    # 分析第一篇论文
    paper = papers[0]
    print(f"Analyzing: {paper['title']}\n")
    
    plan = analyzer.analyze_paper(paper)
    guide = analyzer.generate_implementation_guide(plan)
    
    # 保存实现指南
    safe_title = re.sub(r'[^\w]', '_', paper['title'][:40])
    guide_file = f"implementation_guide_{safe_title}.md"
    
    with open(guide_file, 'w', encoding='utf-8') as f:
        f.write(guide)
    
    print(f"Implementation guide saved to: {guide_file}")
    
    # 保存实现计划JSON
    plan_file = f"plan_{paper['arxiv_id'].replace('/', '_')}.json"
    with open(plan_file, 'w', encoding='utf-8') as f:
        json.dump({
            "paper_id": plan.paper_id,
            "paper_title": plan.paper_title,
            "main_contributions": plan.main_contributions,
            "key_algorithms": [
                {
                    "name": a.name,
                    "description": a.description,
                    "inputs": a.inputs,
                    "outputs": a.outputs,
                    "complexity": a.complexity
                }
                for a in plan.key_algorithms
            ],
            "dependencies": plan.dependencies,
            "file_structure": plan.file_structure,
            "test_cases": plan.test_cases
        }, f, indent=2, ensure_ascii=False)
    
    print(f"Implementation plan saved to: {plan_file}")


if __name__ == "__main__":
    main()
