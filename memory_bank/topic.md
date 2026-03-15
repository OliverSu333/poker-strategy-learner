# Topic: Texas Hold'em 学习系统

## Core Objective
通过浏览器自动化与ChatGPT对话，系统化学习德州扑克策略，并构建完整的决策树知识库。

## Context & Motivation
- **Background**: 德州扑克是一个复杂的策略游戏，需要系统化学习不同场景下的最优决策。通过与ChatGPT对话可以获取专业的策略建议，但需要结构化的方式来组织和积累这些知识。
- **Motivation**: 构建一个自动化系统，能够系统性地向ChatGPT提问，获取答案，并将知识组织成易于查阅的决策树，从而高效地学习德州扑克策略。
- **Expected Outcome**: 生成覆盖50+个详细场景的完整决策树，包括翻前、翻牌、转牌、河牌各个阶段的策略指导，所有内容以JSON和Markdown格式保存。

## Scope
**In Scope:**
- 浏览器自动化访问ChatGPT网页版
- 自动生成并提问系统化的德州扑克策略问题
- 解析ChatGPT回答并提取关键信息
- 构建结构化的决策树（JSON格式）
- 生成易读的Markdown文档
- 支持模块化运行（翻前/翻牌/转牌/河牌）
- 对话管理（自动开启新对话、保存历史）
- 错误处理和断点续传

**Out of Scope:**
- 使用OpenAI API（仅使用浏览器自动化）
- 实时对战辅助工具
- 概率计算器
- 手牌历史分析
- 多人协作功能

## Key Constraints
- **Time**: 无严格时间限制，可逐步完善
- **Resources**:
  - Python 3.10+
  - Playwright浏览器自动化
  - ChatGPT网页版账户
  - 可选：Claude API用于答案解析
- **Technical**:
  - 必须使用浏览器自动化而非API
  - 需要处理ChatGPT的对话长度限制
  - 需要保持登录状态
- **Other**:
  - ChatGPT可能有使用频率限制
  - 需要手动登录ChatGPT（首次）

## Success Criteria
1. 系统能够自动运行，无需人工干预即可完成一个模块的学习
2. 生成的决策树覆盖至少50个详细场景，包含翻前、翻牌、转牌、河牌策略
3. 所有对话历史和决策树以结构化JSON格式保存
4. 生成的Markdown文档清晰易读，便于查阅
5. 系统支持断点续传，崩溃后可恢复
6. 对话管理正常工作，能自动检测并开启新对话

---
**Created**: 2026-03-14
**Last Updated**: 2026-03-14
