# Architecture

## Overview
德州扑克学习系统采用单体脚本架构，由6个核心组件组成：浏览器自动化、问题生成器、答案解析器、数据管理器、Markdown生成器和主控脚本。系统通过Playwright控制浏览器与ChatGPT交互，自动提问并解析答案，将知识组织成JSON格式的决策树，并生成易读的Markdown文档。

## Tech Stack
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| 语言 | Python | 3.10+ | 主要开发语言，简洁灵活 |
| 浏览器自动化 | Playwright | 1.40+ | 控制浏览器访问ChatGPT |
| LLM解析 | Anthropic Claude | Sonnet 4.6 | 结构化提取ChatGPT答案 |
| 数据存储 | JSON | - | 轻量级结构化数据存储 |
| 文档生成 | Markdown | - | 易读的文档格式 |

## System Components

### Component 1: 浏览器自动化 (browser_automation.py)
- **Purpose**: 控制浏览器访问ChatGPT，发送问题并获取回答
- **Responsibilities**:
  - 启动和管理浏览器实例
  - 保持登录状态（session管理）
  - 发送消息到ChatGPT
  - 等待并提取回复内容
  - 检测对话长度并开启新对话
- **Dependencies**: Playwright, config.json

### Component 2: 问题生成器 (question_generator.py)
- **Purpose**: 加载和管理问题模板，生成系统化的问题序列
- **Responsibilities**:
  - 从JSON模板加载问题
  - 处理问题之间的依赖关系
  - 按模块组织问题（翻前/翻牌/转牌/河牌）
- **Dependencies**: JSON模板文件

### Component 3: 答案解析器 (answer_parser.py)
- **Purpose**: 从ChatGPT的自然语言回答中提取结构化信息
- **Responsibilities**:
  - 使用Claude API进行语义解析
  - 提取关键信息（手牌范围、行动、下注大小等）
  - 输出标准化的JSON格式
- **Dependencies**: Anthropic Claude API

### Component 4: 数据管理器 (data_manager.py)
- **Purpose**: 管理对话历史和决策树的持久化存储
- **Responsibilities**:
  - 保存对话记录到JSON文件
  - 保存决策树到JSON文件
  - 提供数据读取接口
  - 维护数据版本
- **Dependencies**: 文件系统

### Component 5: Markdown生成器 (markdown_generator.py)
- **Purpose**: 将JSON决策树转换为易读的Markdown文档
- **Responsibilities**:
  - 遍历决策树结构
  - 生成格式化的Markdown内容
  - 按模块组织输出文件
  - 添加交叉引用链接
- **Dependencies**: 决策树JSON数据

### Component 6: 主控脚本 (main.py)
- **Purpose**: 协调所有组件，实现完整的学习流程
- **Responsibilities**:
  - 提供用户界面（模块选择）
  - 初始化所有组件
  - 控制问答循环
  - 处理错误和异常
  - 管理对话切换
- **Dependencies**: 所有其他组件

## File/Directory Structure
```
poker-learning/
├── memory_bank/              # 规划文件（本目录）
│   ├── topic.md
│   ├── architecture.md
│   ├── implementation_plan.md
│   ├── progress.md
│   └── findings.md
├── main.py                   # 主控脚本
├── browser_automation.py     # 浏览器自动化
├── question_generator.py     # 问题生成器
├── answer_parser.py          # 答案解析器
├── data_manager.py           # 数据管理器
├── markdown_generator.py     # Markdown生成器
├── config.json               # 配置文件
├── requirements.txt          # Python依赖
├── .gitignore               # Git忽略文件
├── modules/                  # 模块目录
│   ├── preflop.py           # 翻前模块
│   ├── flop.py              # 翻牌模块
│   ├── turn.py              # 转牌模块
│   └── river.py             # 河牌模块
├── templates/                # 问题模板
│   ├── preflop.json
│   ├── flop.json
│   ├── turn.json
│   └── river.json
├── data/                     # 数据存储
│   ├── conversations/        # 对话历史（JSON）
│   └── decision_trees/       # 决策树（JSON）
├── output/                   # 输出目录
│   └── markdown/             # Markdown文档
│       ├── preflop/
│       ├── flop/
│       ├── turn/
│       └── river/
└── browser_session/          # 浏览器会话数据
    └── state.json
```

## Data Flow
```
用户选择模块
    ↓
加载问题模板 (QuestionGenerator)
    ↓
启动浏览器 (ChatGPTAutomation)
    ↓
循环处理每个问题：
    ├─ 发送问题到ChatGPT (ChatGPTAutomation)
    ├─ 获取回答 (ChatGPTAutomation)
    ├─ 解析答案 (AnswerParser)
    ├─ 保存对话记录 (DataManager)
    └─ 检查对话长度，必要时开启新对话
    ↓
构建决策树 (DataManager)
    ↓
生成Markdown文档 (MarkdownGenerator)
    ↓
关闭浏览器，完成
```

## Key Design Decisions

| Decision | Rationale | Trade-offs |
|----------|-----------|------------|
| 单体脚本架构 | 快速启动，易于理解和调试，适合模块化运行需求 | 随着复杂度增加可能需要重构 |
| 浏览器自动化而非API | 用户要求使用网页版ChatGPT，避免API费用 | 速度较慢，可能不稳定 |
| JSON数据存储 | 轻量级，易于版本控制，便于程序处理 | 不支持复杂查询 |
| LLM二次解析 | 能理解复杂的自然语言回答，输出格式一致 | 需要额外的API调用成本 |
| 模块化运行 | 每次处理一个主题，可及时查看结果，灵活控制 | 完整运行需要多次执行 |

## Integration Points
- **ChatGPT网页版**: 通过Playwright浏览器自动化访问，需要手动登录（首次），session保存在本地
- **Anthropic Claude API**: 用于答案解析，需要API key（环境变量ANTHROPIC_API_KEY）
- **文件系统**: 所有数据持久化到本地文件，无外部数据库依赖

## Error Handling Strategy
- **网络错误**: 自动重试最多3次
- **ChatGPT限流**: 检测限流提示，自动暂停等待
- **浏览器崩溃**: 保存中间状态，支持断点续传
- **解析失败**: 保存原始答案，标记为需要人工审核

## Scalability Considerations
- **问题模板扩展**: 通过添加JSON文件轻松扩展到50+问题
- **新模块添加**: 创建新的Python模块和问题模板即可
- **输出格式扩展**: 可添加PDF、HTML等生成器
- **数据存储升级**: 未来可迁移到SQLite或PostgreSQL

---
**Last Updated**: 2026-03-14
