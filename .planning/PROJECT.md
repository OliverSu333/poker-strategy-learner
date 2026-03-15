# Poker GTO Decision Tree Generator

## What This Is

一个通过 Playwright 自动化控制 ChatGPT 来学习德州扑克 GTO 策略的系统。Claude 作为编排者，负责向 ChatGPT 提问、记录答案，并将知识结构化为树形决策文档。所有扑克专业问题由 ChatGPT 回答，Claude 不做扑克策略判断。

## Core Value

生成完整、结构化、GTO 级别的德州扑克决策树文档，每个决策节点都清晰记录双方手牌范围、行动选项、下注sizing和频率分布。

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] 使用 Playwright 打开浏览器并访问 ChatGPT
- [ ] 实现 Claude 与 ChatGPT 的自动化对话流程
- [ ] 让 ChatGPT 提出翻牌/转牌/河牌的牌面分类方案
- [ ] 为 BTN vs BB open pot 场景生成完整决策树
- [ ] 决策树采用目录+README.md的树形文件结构
- [ ] 每个节点记录：当前路径、双方范围（百分比+代表性牌例）、sizing范围+频率
- [ ] 支持多 ChatGPT 会话管理（按主题分会话）
- [ ] 使用 sub-agent 避免上下文过长
- [ ] 实时跟随模式：用户可见对话过程，可随时插入问题

### Out of Scope

- Claude 自己进行扑克策略分析 — 所有专业问题必须问 ChatGPT
- 9人桌完整位置分析 — 简化为 EP, MP, CO, BTN, SB, BB
- 多人底池 — 只研究 heads-up（翻前两人）
- 多种筹码深度 — 只研究 100BB
- 实时对战功能 — 纯学习文档生成

## Context

**扑克场景简化：**
- 位置：EP, MP, CO, BTN, SB, BB
- 底池类型：open pot（首次加注）和 3bet pot（再加注）
- 人数：heads-up（翻前进入两人）
- 筹码深度：100BB 标准深度

**学习深度：GTO 级别**
- 详细的平衡策略
- EV 计算
- Exploitative 调整
- 下注 sizing 范围和频率分布
- 具体手牌范围组合

**文档结构：树形目录**
```
BTN_vs_BB_openPot/
├── README.md (翻前范围)
├── flop_dry_low/
│   ├── README.md (当前状态、双方范围)
│   ├── hero_bet_villain_call/
│   │   ├── README.md (turn前状态)
│   │   ├── turn_brick/
│   │   └── turn_overcard/
│   └── hero_check_villain_bet/
└── flop_wet_connected/
```

**范围表示方式：**
- 百分比范围（如"前15%范围"）
- 代表性牌例（如"AA, KK, AKs, QQ, AKo..."）

**会话管理策略：**
- 按主题分多个 ChatGPT 会话
- 每个牌面类型或决策分支可能是独立会话
- 避免单一会话上下文过长

## Constraints

- **技术栈**: Playwright + ChatGPT web interface
- **交互模式**: 实时跟随 - 用户可见 Claude 与 ChatGPT 对话，可随时介入
- **知识来源**: 所有扑克专业问题必须由 ChatGPT 回答，Claude 只负责编排和记录
- **上下文管理**: 使用 sub-agent 和多会话策略避免上下文溢出

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| 牌面分类由 ChatGPT 提出 | ChatGPT 有扑克领域知识，Claude 没有 | — Pending |
| 树形文件结构（目录+README） | 直观反映决策树结构，易于导航和扩展 | — Pending |
| 范围用百分比+例子表示 | 平衡可读性和精确性 | — Pending |
| 首个里程碑只做单一场景 | 验证完整流程后再扩展 | — Pending |
| 实时跟随模式 | 用户可监督 ChatGPT 回答质量，及时纠偏 | — Pending |

---
*Last updated: 2026-03-15 after initialization*
