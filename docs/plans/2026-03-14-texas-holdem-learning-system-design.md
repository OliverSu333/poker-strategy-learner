# Texas Hold'em 学习系统设计文档

**日期**: 2026-03-14
**版本**: 1.0
**状态**: 已批准

## 项目概述

通过浏览器自动化与ChatGPT对话，系统化学习德州扑克策略，并构建完整的决策树知识库。系统采用模块化设计，每次运行处理一个主题（翻前/翻牌/转牌/河牌），自动生成问题、获取答案、解析内容并组织成结构化的决策树文档。

## 核心需求

- **自动化程度**: 全自动 - 脚本自动生成问题、提问、整理答案
- **决策树粒度**: 完整版 - 50+个详细场景，精细划分翻前范围、翻牌纹理、对手类型、筹码深度
- **数据存储**: JSON + Markdown视图 - 结构化数据便于程序处理，Markdown便于阅读
- **技术栈**: Python + Playwright - 灵活易用的浏览器自动化方案
- **ChatGPT访问**: 浏览器自动化访问网页版ChatGPT（使用 /browser-automation skill）
- **运行模式**: 模块化 - 每次处理一个主题，逐步构建决策树

## 系统架构

### 架构方案：单体脚本架构

选择理由：
1. 契合模块化运行需求，每次处理一个主题
2. 快速启动，边用边改进
3. Python + Playwright + JSON组合足够灵活
4. 未来可逐步重构为更复杂的架构

### 目录结构

```
poker-learning/
├── main.py                    # 主控脚本
├── config.json                # 配置文件
├── modules/                   # 模块目录
│   ├── preflop.py            # 翻前策略模块
│   ├── flop.py               # 翻牌策略模块
│   ├── turn.py               # 转牌策略模块
│   └── river.py              # 河牌策略模块
├── browser_automation.py      # 浏览器控制
├── question_generator.py      # 问题生成器
├── answer_parser.py           # 答案解析器
├── data_manager.py            # 数据管理（JSON读写）
├── markdown_generator.py      # Markdown生成器
├── templates/                 # 问题模板
│   ├── preflop.json
│   ├── flop.json
│   ├── turn.json
│   └── river.json
├── data/                      # 数据存储
│   ├── conversations/         # 对话历史（JSON）
│   └── decision_trees/        # 决策树（JSON）
├── output/                    # 输出目录
│   └── markdown/              # 生成的Markdown文档
└── browser_session/           # 浏览器会话数据
```

## 核心组件设计

### 1. 主控脚本 (main.py)

**职责**：
- 提供命令行界面，选择要学习的模块
- 协调各组件的工作流程
- 处理错误和异常情况
- 支持断点续传

**主要功能**：
- 模块选择菜单
- 进度跟踪和状态保存
- 日志记录

### 2. 浏览器自动化 (browser_automation.py)

**职责**：
- 使用Playwright控制浏览器访问chat.openai.com
- 管理登录状态
- 发送问题并获取回答
- 检测对话长度，自动开启新对话

**关键实现**：
- **登录状态管理**: 首次手动登录，保存session，后续复用
- **对话检测**: 通过DOM选择器定位元素，等待回复完成
- **错误处理**: 网络超时重试（最多3次），检测限流提示

**技术细节**：
```python
# 保存认证信息
context.storage_state(path="browser_session/state.json")

# 等待回复完成
page.wait_for_selector("button[aria-label='Stop generating']", state="hidden")
```

### 3. 问题生成器 (question_generator.py)

**职责**：
- 加载问题模板
- 根据决策树结构生成系统化的问题序列
- 处理问题之间的依赖关系

**问题模板结构** (templates/preflop.json)：
```json
{
  "module": "preflop",
  "questions": [
    {
      "id": "pf_utg_premium",
      "text": "在UTG位置，100bb有效筹码，哪些起手牌应该open raise？raise的size应该是多少？",
      "category": "position_strategy",
      "dependencies": []
    },
    {
      "id": "pf_utg_vs_3bet",
      "text": "UTG open raise后面对CO的3bet，应该如何应对？哪些牌4bet，哪些牌call，哪些牌fold？",
      "category": "3bet_defense",
      "dependencies": ["pf_utg_premium"]
    }
  ]
}
```

**问题生成策略**：

**翻前模块**：
- 第1层：按位置分类（UTG, MP, CO, BTN, SB, BB）
- 第2层：按牌力分类（Premium, Strong, Medium, Speculative）
- 第3层：按场景细化（面对3bet, 面对冷call, 多人底池）

**翻牌后模块**：
- 第1层：翻牌纹理分类（高张彩虹面、中张同花面、低张连接面等）
- 第2层：角色定位（Aggressor vs Defender）
- 第3层：具体行动（Cbet频率、Check-raise范围、Float范围）

### 4. 答案解析器 (answer_parser.py)

**职责**：
- 提取ChatGPT回答中的关键信息
- 结构化存储策略建议
- 识别重要概念

**解析策略**：

**方案A：规则提取**（简单快速）
- 使用正则表达式提取关键词
- 识别数值信息
- 适合结构化回答

**方案B：LLM二次解析**（推荐）
- 将ChatGPT回答发送给Claude进行结构化提取
- 使用预定义JSON schema确保格式一致
- 可理解复杂策略描述

### 5. 数据管理器 (data_manager.py)

**职责**：
- JSON格式存储和读取
- 提供数据的增删改查接口
- 维护决策树版本历史

**数据版本管理**：
- 每次运行生成带时间戳的数据快照
- 决策树支持版本号，可对比不同版本差异
- 保留原始对话记录，支持重新解析

### 6. Markdown生成器 (markdown_generator.py)

**职责**：
- 将JSON数据转换为Markdown文档
- 生成决策树可视化表示
- 支持多种视图组织方式

## 数据结构设计

### 对话历史 (data/conversations/)

```json
{
  "conversation_id": "conv_20260314_001",
  "module": "preflop",
  "timestamp": "2026-03-14T20:45:00Z",
  "questions": [
    {
      "id": "q1",
      "text": "在UTG位置，哪些起手牌应该open raise？",
      "answer": "ChatGPT的完整回答...",
      "extracted_info": {
        "hand_ranges": ["AA-TT", "AK", "AQ"],
        "action": "raise",
        "position": "UTG",
        "sizing": "2.5-3bb"
      }
    }
  ],
  "chatgpt_url": "https://chat.openai.com/c/xxx"
}
```

### 决策树 (data/decision_trees/)

```json
{
  "tree_id": "preflop_utg_v1",
  "version": "1.0",
  "last_updated": "2026-03-14T20:45:00Z",
  "root": {
    "node_id": "root",
    "type": "position",
    "value": "UTG",
    "children": [
      {
        "node_id": "utg_premium",
        "type": "hand_range",
        "value": "AA-TT, AK",
        "action": "raise",
        "sizing": "2.5-3bb",
        "reasoning": "强牌范围，建立底池优势",
        "source_conversation": "conv_20260314_001",
        "children": []
      }
    ]
  }
}
```

### Markdown输出格式 (output/markdown/)

**目录结构**：
```
output/markdown/
├── preflop/
│   ├── overview.md          # 翻前策略总览
│   ├── utg.md               # UTG位置详细策略
│   ├── mp.md                # MP位置详细策略
│   └── ...
├── postflop/
│   ├── flop/
│   │   ├── high_card_rainbow.md
│   │   └── ...
│   ├── turn/
│   └── river/
└── decision_tree_full.md    # 完整决策树
```

**文档格式示例**：
```markdown
# 翻前策略

## UTG位置

### Premium Hands (AA-TT, AK)
- **行动**: Raise 2.5-3bb
- **理由**: 强牌范围，建立底池优势
- **来源**: [对话记录](../../data/conversations/conv_20260314_001.json)

### 面对3bet
- **4bet范围**: AA-QQ, AK
- **Call范围**: JJ-TT, AQ
- **Fold范围**: 其他
- **来源**: [对话记录](../../data/conversations/conv_20260314_002.json)
```

## 工作流程设计

### 单次运行流程

```
1. 启动脚本 (python main.py)
   ↓
2. 选择模块（翻前/翻牌/转牌/河牌）
   ↓
3. 加载该模块的问题模板
   ↓
4. 启动浏览器，访问ChatGPT
   ↓
5. 循环处理问题：
   - 发送问题到ChatGPT
   - 等待回答（检测"Stop generating"按钮消失）
   - 保存对话到JSON
   - 解析答案，更新决策树
   - 检查对话长度（>15轮则开新对话）
   ↓
6. 生成Markdown报告
   ↓
7. 关闭浏览器，保存所有数据
```

### 对话管理策略

- **对话长度限制**: 每个对话最多15-20轮问答
- **自动开启新对话**: 超过限制自动开启新对话
- **上下文传递**: 新对话开始时提供简短的上下文总结
- **主题聚焦**: 每个对话聚焦一个子主题（如"UTG位置的翻前策略"）

### 错误恢复机制

- **状态保存**: 每处理完一个问题就保存状态
- **断点续传**: 程序崩溃后可从上次中断处继续
- **恢复命令**: 提供`--resume`参数恢复未完成的会话
- **中间数据**: 保存中间状态到临时文件

## 配置文件设计

**config.json**：
```json
{
  "browser": {
    "headless": false,
    "timeout": 30000,
    "session_path": "./browser_session"
  },
  "chatgpt": {
    "url": "https://chat.openai.com",
    "max_questions_per_conversation": 15,
    "wait_between_questions": 2,
    "retry_on_error": 3
  },
  "modules": {
    "preflop": {
      "enabled": true,
      "question_template": "templates/preflop.json"
    },
    "flop": {
      "enabled": true,
      "question_template": "templates/flop.json"
    },
    "turn": {
      "enabled": true,
      "question_template": "templates/turn.json"
    },
    "river": {
      "enabled": true,
      "question_template": "templates/river.json"
    }
  },
  "parser": {
    "method": "llm",
    "llm_model": "claude-sonnet-4-6"
  },
  "output": {
    "data_dir": "./data",
    "markdown_dir": "./output/markdown"
  }
}
```

## 扩展性设计

### 添加新模块

1. 在`modules/`下创建新的Python文件
2. 在`templates/`下创建对应的问题模板JSON
3. 在`config.json`中注册新模块
4. 无需修改核心代码

### 模块化扩展点

- **问题模板**: 独立的JSON文件，易于修改和扩展
- **解析策略**: 可插拔的解析器，支持规则和LLM两种方式
- **输出格式**: 可扩展支持PDF、HTML等格式
- **数据存储**: 可替换为数据库存储

## 技术栈

- **语言**: Python 3.10+
- **浏览器自动化**: Playwright
- **数据格式**: JSON
- **文档格式**: Markdown
- **LLM解析**: Claude API (可选)

## 依赖项

```
playwright>=1.40.0
python-dotenv>=1.0.0
anthropic>=0.18.0  # 用于答案解析
```

## 下一步

1. 创建详细的实现计划
2. 搭建项目骨架
3. 实现核心组件
4. 编写问题模板
5. 测试和迭代

## 附录：决策树覆盖范围

### 翻前策略（预计20-25个场景）
- 6个位置 × 4个牌力等级
- 面对3bet/4bet的应对
- 多人底池策略

### 翻牌后策略（预计30-35个场景）
- 10种常见翻牌纹理
- Aggressor vs Defender角色
- Cbet/Check-raise/Float策略

### 转牌和河牌（预计10-15个场景）
- 转牌改变纹理的应对
- 河牌价值下注和诈唬平衡
- 面对河牌超额下注的应对
