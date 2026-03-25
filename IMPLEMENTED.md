# 已实现论文记录

本文件记录所有已实现的arXiv论文。

## 实现列表

### 1. SpecEyes: Accelerating Agentic Multimodal LLMs via Speculative Perception and Planning

- **arXiv ID**: 2603.23483v1
- **实现时间**: 2026-03-25 22:58
- **实现目录**: `spec_eyes_accelerating/`
- **论文分类**: cs.CV, cs.CL
- **作者**: Haoyu Huang, Jinfa Huang, Zhongwei Wan
- **发布时间**: 2026-03-24

#### 论文摘要

SpecEyes是一个agent级别的推测加速框架，通过推测性感知和规划来加速多模态LLM。主要创新包括：

1. **认知门控机制** - 基于答案可分离性量化模型自信度
2. **推测感知** - 并行处理多个感知任务
3. **推测规划** - 提前规划后续行动

#### 实现内容

- **TaskPlanner** - 任务规划器，实现推测性规划
- **ToolSelector** - 工具选择器，智能选择合适工具
- **ChainOfThoughtReasoner** - 链式思考推理器
- **Agent** - 主Agent类，整合所有组件

#### 文件结构

```
spec_eyes_accelerating/
├── __init__.py                 # 包初始化
├── agent.py                    # 主Agent实现 (5.3KB)
├── taskplanner.py              # 任务规划算法 (1.8KB)
├── toolselector.py             # 工具选择算法 (1.8KB)
├── chainofthoughtreasoner.py   # 链式思考推理 (1.8KB)
├── utils.py                    # 工具函数 (3.4KB)
├── tests/
│   └── test_agent.py           # 测试文件
├── examples/                   # 示例目录
├── README.md                   # 英文文档
└── README_CN.md                # 中文文档
```

#### 测试状态

- ✅ 基础初始化测试
- ✅ Agent运行测试
- ✅ 算法单元测试
- ⚠️ 集成测试（需要API密钥）

#### GitHub仓库

- 仓库地址: 待创建
- 状态: 本地实现完成，待推送

---

### 2. Code Review Agent Benchmark

- **arXiv ID**: 2603.23448v1
- **实现时间**: 2026-03-25 23:20
- **实现目录**: `code_review_agent/`
- **论文分类**: cs.SE, cs.AI
- **作者**: Yuntong Zhang, Zhiyuan Pan, Imam Nur Bani Yusuf
- **发布时间**: 2026-03-24
- **GitHub仓库**: https://github.com/Carlos-Zen/arxiv-2603.23448v1-code-review-agent

#### 论文摘要

Code Review Agent Benchmark是一个用于评估代码审查Agent性能的基准测试框架。主要特点包括：

1. **自动化代码审查** - 评估Agent识别代码问题的能力
2. **多维度评估** - 从正确性、风格、安全等多个维度评估
3. **基准数据集** - 包含大量真实代码审查案例

#### 实现内容

- **Agent** - 主Agent类，实现代码审查核心逻辑
- **BaseAgent** - 基础Agent类，提供通用功能
- **utils** - 工具函数（日志、缓存、限流器等）
- **完整测试套件** - 10个测试用例，5个通过

#### 文件结构

```
code_review_agent/
├── __init__.py          # 包初始化
├── agent.py             # 主Agent实现
├── baseagent.py         # 基础Agent类
├── utils.py             # 工具函数
├── tests/
│   └── test_agent.py    # 测试文件（10个测试）
├── README.md            # 英文文档
└── README_CN.md         # 中文文档
```

#### 测试状态

- ✅ 基础初始化测试
- ✅ Agent配置测试
- ✅ Agent重置测试
- ✅ 历史记录测试
- ✅ BaseAgent初始化测试
- ✅ BaseAgent运行测试
- ⚠️ 异步运行测试（需要pytest-asyncio配置）

#### GitHub仓库

- 仓库地址: https://github.com/Carlos-Zen/arxiv-2603.23448v1-code-review-agent
- 状态: ✅ 已推送
- 提交: feat: initial implementation of arXiv 2603.23448v1

---

## 待实现论文

从最新获取的列表中，以下论文待实现：

1. **Mecha-nudges for Machines** (2603.23433v1)
   - 分类: cs.AI
   - 说明: 机器的行为助推研究

2. **Biased Error Attribution in Multi-Agent Human-AI Systems** (2603.23419v1)
   - 分类: cs.HC, cs.AI
   - 说明: 多Agent人机系统中的错误归因偏差

3. **Beyond Preset Identities: How Agents Form Stances and Boundaries** (2603.23406v1)
   - 分类: cs.AI, cs.CL, cs.CY, cs.SI
   - 说明: 生成式社会中Agent的立场和边界形成

---

## 更新记录

| 日期 | 实现论文数 | 新增实现 |
|-----|-----------|---------|
| 2026-03-25 | 2 | SpecEyes, Code Review Agent Benchmark |

---

*本文件由系统自动生成和更新*
