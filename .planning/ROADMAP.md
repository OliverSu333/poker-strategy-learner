# Roadmap: Poker GTO Decision Tree Generator

## Overview

This roadmap delivers a system that uses Playwright to automate ChatGPT conversations, with Claude orchestrating the dialogue to generate comprehensive GTO poker decision trees. We start with browser automation and session management, build up ChatGPT interaction capabilities, add document generation, implement Claude orchestration with real-time visibility, and finally generate complete poker content for BTN vs BB scenarios.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

Decimal phases appear between their surrounding integers in numeric order.

- [ ] **Phase 1: Browser Automation & Session Management** - Launch Playwright with stealth mode, manual login, session persistence
- [ ] **Phase 2: ChatGPT Interaction** - Send questions, parse responses, track conversation turns
- [ ] **Phase 3: Decision Tree Generation** - Create tree directories with README files containing ranges and paths
- [ ] **Phase 4: Orchestration System** - Claude controls conversation flow with real-time visibility and user intervention
- [ ] **Phase 5: Poker Content Generation** - Generate complete BTN vs BB decision tree with GTO analysis

## Phase Details

### Phase 1: Browser Automation & Session Management
**Goal**: User can launch browser, manually login to ChatGPT, and persist session across runs
**Depends on**: Nothing (first phase)
**Requirements**: BROWSER-01, BROWSER-02, BROWSER-03, BROWSER-04
**Success Criteria** (what must be TRUE):
  1. User can launch Playwright browser with stealth mode enabled
  2. User can manually login to ChatGPT and save session to file
  3. User can restart system and resume from saved session without re-login
  4. System detects expired sessions and prompts for re-login
**Plans**: 3

Plans:
- [ ] PLAN-A-foundation-browser-launch (Wave 1)
- [ ] PLAN-B-session-persistence (Wave 2)
- [ ] PLAN-C-manual-login-flow (Wave 3)

### Phase 2: ChatGPT Interaction
**Goal**: System can send questions to ChatGPT and parse responses
**Depends on**: Phase 1
**Requirements**: CHAT-01, CHAT-02, CHAT-03
**Success Criteria** (what must be TRUE):
  1. System sends text question to ChatGPT and receives response
  2. System parses markdown-formatted responses from ChatGPT
  3. System tracks conversation turn count within a session
**Plans**: TBD

Plans:
- [ ] TBD (to be created during plan-phase)

### Phase 3: Decision Tree Generation
**Goal**: System generates structured tree directories with README files
**Depends on**: Phase 2
**Requirements**: TREE-01, TREE-02, TREE-03, TREE-04, TREE-05
**Success Criteria** (what must be TRUE):
  1. System creates nested directory structure matching decision tree
  2. Each directory contains README.md with node state
  3. README files include hand ranges (percentage + examples)
  4. README files include bet sizing ranges and frequency distributions
  5. README files include complete path from preflop to current node
**Plans**: TBD

Plans:
- [ ] TBD (to be created during plan-phase)

### Phase 4: Orchestration System
**Goal**: Claude controls conversation flow with real-time visibility and user intervention
**Depends on**: Phase 3
**Requirements**: ORCH-01, ORCH-02, ORCH-03, ORCH-04, ORCH-05, ORCH-06, CHAT-04, CHAT-05
**Success Criteria** (what must be TRUE):
  1. Claude decides what questions to ask ChatGPT based on current tree state
  2. System uses sub-agents for independent tasks to avoid context overflow
  3. User can see Claude-ChatGPT conversation in real-time
  4. User can insert questions or adjust direction during conversation
  5. System creates new ChatGPT session when turn count reaches 30-40
  6. System persists conversation history and tree state to files
**Plans**: TBD

Plans:
- [ ] TBD (to be created during plan-phase)

### Phase 5: Poker Content Generation
**Goal**: Complete BTN vs BB decision tree with GTO-level analysis
**Depends on**: Phase 4
**Requirements**: POKER-01, POKER-02, POKER-03, POKER-04, POKER-05, POKER-06, POKER-07, POKER-08
**Success Criteria** (what must be TRUE):
  1. ChatGPT provides flop/turn/river board classification schemes
  2. System generates complete decision tree for BTN vs BB open pot scenario
  3. Each node records preflop opening ranges for both positions
  4. Each node records range evolution after each decision point
  5. Each node includes GTO-level sizing recommendations with EV considerations
  6. Each node includes balanced strategy and exploitative adjustment suggestions
**Plans**: TBD

Plans:
- [ ] TBD (to be created during plan-phase)

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4 → 5

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Browser Automation & Session Management | 0/3 | Ready to execute | - |
| 2. ChatGPT Interaction | 0/TBD | Not started | - |
| 3. Decision Tree Generation | 0/TBD | Not started | - |
| 4. Orchestration System | 0/TBD | Not started | - |
| 5. Poker Content Generation | 0/TBD | Not started | - |
