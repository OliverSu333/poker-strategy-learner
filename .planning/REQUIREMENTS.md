# Requirements: Poker GTO Decision Tree Generator

**Defined:** 2026-03-15
**Core Value:** 生成完整、结构化、GTO级别的德州扑克决策树文档，每个决策节点都清晰记录双方手牌范围、行动选项、下注sizing和频率分布

## v1 Requirements

Requirements for initial release. Each maps to roadmap phases.

### Browser Automation

- [ ] **BROWSER-01**: 启动Playwright浏览器并配置反机器人检测（stealth mode）
- [ ] **BROWSER-02**: 支持手动登录ChatGPT并保存session状态到文件
- [ ] **BROWSER-03**: 从保存的session文件恢复登录状态（跨运行复用）
- [ ] **BROWSER-04**: 检测session是否过期并提示用户重新登录

### ChatGPT Interaction

- [ ] **CHAT-01**: 向ChatGPT发送问题并等待响应
- [ ] **CHAT-02**: 解析ChatGPT的markdown格式响应
- [ ] **CHAT-03**: 跟踪当前会话的对话轮数
- [ ] **CHAT-04**: 当对话轮数达到30-40轮时自动创建新会话
- [ ] **CHAT-05**: 支持按主题管理多个独立的ChatGPT会话

### Decision Tree Generation

- [ ] **TREE-01**: 创建树形目录结构（如BTN_vs_BB/flop_dry/hero_bet/）
- [ ] **TREE-02**: 在每个目录生成README.md记录当前节点状态
- [ ] **TREE-03**: 记录手牌范围（百分比 + 代表性牌例）
- [ ] **TREE-04**: 记录下注sizing范围和频率分布
- [ ] **TREE-05**: 记录当前路径（从翻前到当前节点的完整路径）

### Orchestration System

- [ ] **ORCH-01**: Claude控制对话流程（决定问ChatGPT什么问题）
- [ ] **ORCH-02**: 使用sub-agent处理独立任务避免上下文溢出
- [ ] **ORCH-03**: 实时跟随模式：用户可见Claude与ChatGPT对话过程
- [ ] **ORCH-04**: 用户可在对话过程中插入问题或调整方向
- [ ] **ORCH-05**: 持久化对话历史到文件
- [ ] **ORCH-06**: 持久化已生成的决策树节点状态

### Poker Content

- [ ] **POKER-01**: 让ChatGPT提出翻牌牌面分类方案
- [ ] **POKER-02**: 让ChatGPT提出转牌牌面分类方案
- [ ] **POKER-03**: 让ChatGPT提出河牌牌面分类方案
- [ ] **POKER-04**: 为BTN vs BB open pot场景生成完整决策树
- [ ] **POKER-05**: 记录翻前双方的开牌范围
- [ ] **POKER-06**: 记录每个决策节点后双方范围的变化
- [ ] **POKER-07**: 记录GTO级别的sizing建议（包含EV考虑）
- [ ] **POKER-08**: 记录平衡策略和exploitative调整建议

## v2 Requirements

Deferred to future release. Tracked but not in current roadmap.

### Additional Scenarios

- **POKER-09**: EP vs BB open pot场景
- **POKER-10**: MP vs BB open pot场景
- **POKER-11**: CO vs BB open pot场景
- **POKER-12**: BTN vs BB 3bet pot场景
- **POKER-13**: 其他位置组合的3bet pot场景

### Advanced Features

- **TREE-06**: 图形化范围可视化（热力图）
- **TREE-07**: 导出决策树为PDF格式
- **TREE-08**: 导出决策树为HTML交互式网页
- **CHAT-06**: 自动检测ChatGPT响应质量并重新提问
- **POKER-14**: 支持多种筹码深度（50BB, 200BB）
- **POKER-15**: 范围对比工具（比较不同路径下的范围差异）

### Performance

- **ORCH-07**: 并行处理多个独立的决策分支
- **ORCH-08**: 缓存ChatGPT响应避免重复提问

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
|---------|--------|
| Claude自己进行扑克策略分析 | Claude缺乏扑克领域知识，所有专业问题必须由ChatGPT回答 |
| 实时对战辅助功能 | 违反扑克网站TOS，且不是学习工具的目标 |
| 多人底池分析 | 复杂度过高，v1专注于heads-up场景 |
| 完整9人桌所有位置组合 | 范围过大，v1先验证单一场景（BTN vs BB） |
| 自动登录ChatGPT | 会被反机器人系统阻止，手动登录更可靠 |
| 实时范围计算器 | 已有成熟工具（PokerKit），不需要重复造轮子 |
| 视频教学内容生成 | 超出文档生成范围 |
| 移动端应用 | v1专注于桌面端自动化 |

## Traceability

Which phases cover which requirements. Updated during roadmap creation.

| Requirement | Phase | Status |
|-------------|-------|--------|
| BROWSER-01 | Phase 1 | Pending |
| BROWSER-02 | Phase 1 | Pending |
| BROWSER-03 | Phase 1 | Pending |
| BROWSER-04 | Phase 1 | Pending |
| CHAT-01 | Phase 2 | Pending |
| CHAT-02 | Phase 2 | Pending |
| CHAT-03 | Phase 2 | Pending |
| CHAT-04 | Phase 4 | Pending |
| CHAT-05 | Phase 4 | Pending |
| TREE-01 | Phase 3 | Pending |
| TREE-02 | Phase 3 | Pending |
| TREE-03 | Phase 3 | Pending |
| TREE-04 | Phase 3 | Pending |
| TREE-05 | Phase 3 | Pending |
| ORCH-01 | Phase 4 | Pending |
| ORCH-02 | Phase 4 | Pending |
| ORCH-03 | Phase 4 | Pending |
| ORCH-04 | Phase 4 | Pending |
| ORCH-05 | Phase 4 | Pending |
| ORCH-06 | Phase 4 | Pending |
| POKER-01 | Phase 5 | Pending |
| POKER-02 | Phase 5 | Pending |
| POKER-03 | Phase 5 | Pending |
| POKER-04 | Phase 5 | Pending |
| POKER-05 | Phase 5 | Pending |
| POKER-06 | Phase 5 | Pending |
| POKER-07 | Phase 5 | Pending |
| POKER-08 | Phase 5 | Pending |

**Coverage:**
- v1 requirements: 28 total
- Mapped to phases: 28
- Unmapped: 0 ✓

---
*Requirements defined: 2026-03-15*
*Last updated: 2026-03-15 after roadmap creation*
