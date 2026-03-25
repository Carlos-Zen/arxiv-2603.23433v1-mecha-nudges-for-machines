# ArXiv Agent Papers 自动实现项目

自动获取arXiv最新Agent相关论文，完成代码实现、测试，并提交到GitHub。

## 📋 项目概述

本项目实现了一个完整的自动化流水线，每20分钟执行以下任务：

1. **论文获取** - 从arXiv API获取最新的Agent相关论文
2. **智能分析** - 分析论文结构和可实现的算法
3. **代码生成** - 自动生成完整的Python实现
4. **测试验证** - 运行pytest进行测试
5. **GitHub提交** - 创建仓库并推送代码
6. **去重记录** - 记录已实现的论文避免重复

## 🗂️ 项目结构

```
docs/arxiv-agent-papers/
├── fetch_paper.py              # arXiv论文获取模块
├── analyze_paper.py            # 论文分析模块
├── code_generator.py           # 代码生成器
├── github_manager.py           # GitHub仓库管理
├── run_pipeline.py             # 主流程控制器
├── cron_task.py                # 定时任务入口
├── project_config.json         # 项目配置（含已实现论文列表）
├── requirements.txt            # Python依赖
├── setup.py                    # 包配置
├── README.md                   # 项目文档（英文）
├── README_CN.md                # 项目文档（中文）
├── PROJECT_README.md           # 本文件
│
├── spec_eyes_accelerating/     # 已生成的论文实现示例
│   ├── __init__.py
│   ├── agent.py
│   ├── taskplanner.py
│   ├── toolselector.py
│   ├── chainofthoughtreasoner.py
│   ├── utils.py
│   ├── tests/
│   ├── examples/
│   ├── README.md              # 双语文档
│   └── README_CN.md
│
├── implementation_guide_*.md   # 论文实现指南
├── plan_*.json                 # 论文分析计划
└── latest_papers.json          # 最新获取的论文列表
```

## ⚙️ 配置说明

### 搜索配置 (project_config.json)

```json
{
  "search_keywords": [
    "agent",
    "LLM agent",
    "autonomous agent",
    "multi-agent",
    "AI agent",
    "tool use",
    "function calling",
    "reasoning agent"
  ],
  "categories": [
    "cs.AI",    // 人工智能
    "cs.CL",    // 计算语言学
    "cs.LG",    // 机器学习
    "cs.MA",    // 多智能体系统
    "cs.SE"     // 软件工程
  ]
}
```

### 已实现论文记录

```json
{
  "implemented_papers": [
    {
      "arxiv_id": "2603.23483v1",
      "title": "SpecEyes: Accelerating Agentic Multimodal LLMs...",
      "implemented_at": "2026-03-25T22:58:00",
      "implementation_path": "spec_eyes_accelerating"
    }
  ]
}
```

## 🚀 使用方法

### 1. 手动运行

```bash
cd docs/arxiv-agent-papers

# 运行完整流程
python run_pipeline.py

# 查看状态
python run_pipeline.py status

# 列出已实现的论文
python run_pipeline.py list
```

### 2. 单独模块运行

```bash
# 仅获取论文
python fetch_paper.py

# 分析论文（需要先运行fetch_paper.py）
python analyze_paper.py

# 生成代码（需要先运行analyze_paper.py）
python code_generator.py

# GitHub提交
python github_manager.py setup <paper_id> <title> <dir>
```

### 3. 定时任务

已配置的定时任务ID: `e6f30ca1-4a12-450a-9640-a8b9ec014d01`

- **频率**: 每20分钟
- **命令**: 运行完整流水线
- **去重**: 自动检查implemented_papers列表

查看任务状态:
```bash
copaw cron get e6f30ca1-4a12-450a-9640-a8b9ec014d01
```

## 📦 生成的代码结构

每个论文实现包含以下文件：

```
<module_name>/
├── __init__.py              # 包初始化
├── agent.py                 # 主Agent类（含Perceive-Think-Act循环）
├── utils.py                 # 工具函数（日志、缓存、限流器等）
├── taskplanner.py           # 任务规划算法
├── toolselector.py          # 工具选择算法
├── chainofthoughtreasoner.py # 链式思考推理
├── tests/
│   ├── test_agent.py        # 单元测试
│   └── test_integration.py  # 集成测试
├── examples/                # 使用示例
├── requirements.txt         # 依赖
├── pytest.ini              # 测试配置
├── README.md               # 英文文档（含论文引用）
└── README_CN.md            # 中文文档
```

## 🧪 测试

生成的代码包含完整的测试套件：

```bash
cd <module_name>

# 安装依赖
pip install -r requirements.txt

# 运行测试
pytest

# 覆盖率测试
pytest --cov=.

# 特定测试
pytest tests/test_agent.py::TestAgent::test_agent_initialization
```

## 📝 文档规范

### README.md 结构

1. **标题** - 论文标题
2. **arXiv ID** - 论文ID和生成日期
3. **中文文档链接** - 跳转到README_CN.md
4. **Overview** - 项目概述
5. **Main Contributions** - 主要贡献列表
6. **Installation** - 安装说明
7. **Usage** - 使用示例
8. **Key Algorithms** - 核心算法说明
9. **Testing** - 测试命令
10. **Project Structure** - 项目结构
11. **Dependencies** - 依赖列表
12. **License** - 许可证
13. **Citation** - 论文引用格式

### README_CN.md 结构

与README.md对应，内容翻译成中文，顶部添加英文文档链接。

## 🔧 技术栈

- **Python 3.8+** - 主要编程语言
- **requests** - HTTP请求
- **feedparser** - RSS/Atom解析
- **pytest** - 测试框架
- **GitHub CLI (gh)** - GitHub操作
- **copaw cron** - 定时任务管理

## 📊 已实现论文列表

| arXiv ID | 标题 | 实现时间 | 状态 |
|---------|------|---------|------|
| 2603.23483v1 | SpecEyes: Accelerating Agentic Multimodal LLMs via Speculative Perception and Planning | 2026-03-25 | ✅ 已完成 |

## 🔄 工作流程

```
┌─────────────────┐
│   定时触发      │
│  (每20分钟)    │
└────────┬────────┘
         ▼
┌─────────────────┐
│  1. 获取论文    │
│  fetch_paper.py │
└────────┬────────┘
         ▼
┌─────────────────┐
│  2. 检查去重    │
│ project_config  │
└────────┬────────┘
         ▼
┌─────────────────┐
│  3. 分析论文    │
│ analyze_paper.py│
└────────┬────────┘
         ▼
┌─────────────────┐
│  4. 生成代码    │
│code_generator.py│
└────────┬────────┘
         ▼
┌─────────────────┐
│  5. 运行测试    │
│     pytest      │
└────────┬────────┘
         ▼
┌─────────────────┐
│  6. GitHub提交  │
│github_manager.py│
└────────┬────────┘
         ▼
┌─────────────────┐
│  7. 记录完成    │
│ project_config  │
└─────────────────┘
```

## 🐛 故障排除

### 常见问题

1. **feedparser模块未找到**
   ```bash
   pip install feedparser requests
   ```

2. **GitHub未认证**
   ```bash
   gh auth login
   ```

3. **测试失败**
   - 检查依赖是否安装
   - 查看具体错误信息
   - 可能是预期内的失败（需要人工完善）

4. **没有新论文**
   - 检查网络连接
   - 查看arXiv API状态
   - 可能是已获取所有最新论文

## 📈 扩展计划

- [ ] 支持更多论文源（如OpenReview、PapersWithCode）
- [ ] 集成代码质量检查（black, flake8, mypy）
- [ ] 自动生成Jupyter Notebook示例
- [ ] 支持多语言实现（TypeScript, Go等）
- [ ] 集成LLM进行更智能的代码生成

## 📜 许可证

MIT License

## 🙏 致谢

- arXiv提供开放获取的学术论文
- GitHub提供代码托管服务
- 所有开源项目的贡献者
