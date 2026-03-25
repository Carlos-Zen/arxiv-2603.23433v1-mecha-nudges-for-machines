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

## 待实现论文

从最新获取的列表中，以下论文待实现：

1. **Code Review Agent Benchmark** (2603.23448v1)
   - 分类: cs.SE, cs.AI
   - 说明: 代码审查Agent基准测试

2. **Mecha-nudges for Machines** (2603.23433v1)
   - 分类: cs.AI
   - 说明: 机器的行为助推研究

3. **Biased Error Attribution in Multi-Agent Human-AI Systems** (2603.23419v1)
   - 分类: cs.HC, cs.AI
   - 说明: 多Agent人机系统中的错误归因偏差

4. **Beyond Preset Identities: How Agents Form Stances and Boundaries** (2603.23406v1)
   - 分类: cs.AI, cs.CL, cs.CY, cs.SI
   - 说明: 生成式社会中Agent的立场和边界形成

---

## 更新记录

| 日期 | 实现论文数 | 新增实现 |
|-----|-----------|---------|
| 2026-03-25 | 1 | SpecEyes |

---

*本文件由系统自动生成和更新*
