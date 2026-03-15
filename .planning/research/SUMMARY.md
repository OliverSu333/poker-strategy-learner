# Research Summary

**Project:** Poker GTO Decision Tree Generator with ChatGPT Automation
**Research Date:** 2026-03-15
**Confidence:** HIGH

## Executive Summary

This research covers the feature landscape, technology stack, architecture patterns, and pitfalls for building a poker learning system that uses ChatGPT (via browser automation) to generate comprehensive GTO decision tree documentation.

**Key Finding:** This is a greenfield opportunity. No existing system combines ChatGPT automation with hierarchical decision tree generation for poker training. The closest competitors (GTO Wizard, PioSolver) require manual solver queries and don't generate structured learning materials.

## Research Files

| File | Purpose | Key Insights |
|------|---------|--------------|
| **FEATURES.md** | Feature landscape analysis | Table stakes: range visualization, equity calculation, position-specific analysis. Differentiators: ChatGPT explanations, automated tree generation, real-time conversation mode. Anti-features: real-time play assistance (TOS violation), Claude doing poker analysis (lacks domain knowledge). |
| **STACK.md** | Technology recommendations | **Conflict detected:** Existing codebase uses Python, research recommends Node.js/TypeScript. Recommend staying with Python (already implemented) + Playwright Python. Use PokerKit for poker math, native Python for markdown generation. |
| **ARCHITECTURE.md** | System design patterns | Multi-layer architecture: Orchestration (Claude + sub-agents), Browser Automation (Playwright), Memory/Context (session management), Document Generation (tree structure), Storage (file system + optional DB). |
| **PITFALLS.md** | Critical failure modes | Top risks: bot detection (use stealth mode), session expiration (implement health checks), context overflow (use sub-agents), selector brittleness (use accessibility tree), rate limiting (human-like delays). |

## Roadmap Implications

### Phase Structure Recommendation

**Phase 1: Foundation (Week 1)**
- Browser automation setup with anti-bot measures
- Session management with persistence
- Manual login + storageState approach

**Phase 2: Core Automation (Week 2)**
- ChatGPT interaction via Playwright
- Question generation and response parsing
- Basic conversation flow

**Phase 3: Document Generation (Week 3)**
- Tree structure creation (directories + README.md)
- Markdown generation from ChatGPT responses
- Node hierarchy management

**Phase 4: Scaling (Week 4+)**
- Multi-session management by topic
- Sub-agent orchestration for context management
- Memory bank for persistent facts

**Rationale:** Build browser automation first (hardest to debug), then add orchestration, then document generation. Validate each layer before adding complexity.

### Critical Dependencies

```
[Document Generation]
    └──requires──> [ChatGPT Automation]
                       └──requires──> [Browser Automation + Session Management]

[Multi-Session Management]
    └──requires──> [Session Persistence]
    └──requires──> [Context Overflow Detection]

[Sub-Agent Orchestration]
    └──requires──> [Conversation History Tracking]
    └──requires──> [State Externalization]
```

### Technology Stack Conflict Resolution

**Issue:** Research recommends Node.js/TypeScript, but existing codebase (phase-2-browser-automation branch) uses Python.

**Resolution:** **Stay with Python.** Rationale:
1. Playwright Python is mature and well-documented
2. PokerKit (best poker library) is Python-only
3. Rewriting would delay MVP by 2-3 weeks
4. Python is simpler for orchestration logic
5. No performance bottleneck (browser automation is I/O bound)

**Updated Stack:**
- **Language:** Python 3.8+
- **Browser Automation:** Playwright (Python)
- **Poker Math:** PokerKit
- **Markdown Generation:** Native Python (f-strings, pathlib)
- **Session Management:** Playwright Context API
- **Orchestration:** Python scripts + Claude sub-agents

## MVP Definition

### Launch With (v1)

Must-have features to validate the concept:

- [ ] **Browser automation with anti-bot measures** — Stealth mode, human-like delays
- [ ] **Session persistence** — Save/restore ChatGPT sessions via storageState
- [ ] **Single scenario generation** — BTN vs BB open pot, 100BB depth
- [ ] **Basic decision tree** — Preflop → Flop (2-3 textures) → Turn (1-2 cards)
- [ ] **Markdown documentation** — Directory structure with README.md per node
- [ ] **Range representation** — Percentage + example hands
- [ ] **Manual intervention** — User can see conversation, correct ChatGPT
- [ ] **Error recovery** — Session health checks, automatic re-authentication

**Estimated effort:** 3-4 weeks for single developer

### Add After Validation (v1.x)

Features to add once core is working:

- [ ] **Multi-session management** — Separate ChatGPT sessions per subtree
- [ ] **Sub-agent orchestration** — Prevent context overflow
- [ ] **Complete flop coverage** — All board texture categories
- [ ] **Turn/river expansion** — Full game tree depth
- [ ] **Exploitative adjustments** — Document deviations from GTO
- [ ] **Cross-reference linking** — "See also" links between similar spots

**Trigger:** After generating 1 complete decision tree successfully

### Future Consideration (v2+)

Features to defer until product-market fit:

- [ ] **Multiple positions** — EP, MP, CO (not just BTN)
- [ ] **3bet pots** — Reraised scenarios
- [ ] **Multiple stack depths** — 50BB, 200BB (not just 100BB)
- [ ] **PLO support** — Pot-Limit Omaha variant
- [ ] **Interactive quiz mode** — Test knowledge from generated trees
- [ ] **Export formats** — PDF, Anki flashcards

**Why defer:** Scope expansion before validating core value proposition

## Feature Prioritization Matrix

| Feature | User Value | Implementation Cost | Priority |
|---------|------------|---------------------|----------|
| Browser automation | HIGH | HIGH | P1 (blocker) |
| Session persistence | HIGH | MEDIUM | P1 (blocker) |
| Single scenario tree | HIGH | MEDIUM | P1 (MVP core) |
| Range visualization | MEDIUM | LOW | P1 (table stakes) |
| Manual intervention | HIGH | LOW | P1 (quality control) |
| Multi-session mgmt | MEDIUM | MEDIUM | P2 (scaling) |
| Sub-agent orchestration | MEDIUM | HIGH | P2 (context mgmt) |
| Complete flop coverage | MEDIUM | HIGH | P2 (completeness) |
| Multiple positions | LOW | HIGH | P3 (expansion) |
| 3bet pots | LOW | HIGH | P3 (expansion) |
| Interactive quiz | LOW | MEDIUM | P3 (nice-to-have) |

**Priority key:**
- P1: Must have for launch (validate concept)
- P2: Should have after validation (scale value)
- P3: Nice to have in future (expand scope)

## Competitive Landscape

### Existing Solutions

| Product | Approach | Strengths | Weaknesses |
|---------|----------|-----------|------------|
| **GTO Wizard** | Pre-solved library + quiz | 10M+ solutions, instant access, affordable ($35/mo) | No custom trees, no explanations, database not documentation |
| **PioSolver** | Custom solver | Deep analysis, full control, professional-grade | Manual queries, steep learning curve, expensive ($249+) |
| **PokerSnowie** | AI coach | Real-time feedback, error detection | Black box AI, no GTO guarantees, limited customization |
| **GTO+** | Budget solver | Affordable ($75 one-time), fast solving | Less polished UI, fewer features than PioSolver |

**Sources:**
- [Top Poker Training Software 2026](https://worldmetrics.org/best/poker-training-software/)
- [5 Best GTO Solvers](https://www.hudstore.poker/5-best-gto-poker-solvers)
- [Best Poker Training Sites 2026](https://pokerati.com/best-poker-training-sites/)

### Our Differentiation

**What we do differently:**
1. **Automated generation** — No manual solver queries, ChatGPT generates complete trees
2. **Natural language explanations** — Not just numbers, but reasoning and context
3. **Hierarchical documentation** — Navigate as folders/files, not database queries
4. **Transparent process** — User sees conversation, can intervene and correct
5. **Zero cost** — Uses existing ChatGPT subscription, no solver license needed

**What we don't compete on:**
- Precision (solvers are more accurate)
- Speed (pre-solved libraries are instant)
- Depth (solvers handle more complex scenarios)

**Target user:** Intermediate players who want structured learning materials with explanations, not just raw GTO numbers.

## Critical Risks & Mitigation

### Risk 1: Bot Detection Blocks Automation

**Likelihood:** HIGH  
**Impact:** CRITICAL (blocks entire system)

**Mitigation:**
- Use Playwright stealth mode from day 1
- Launch with `headless: false` (visible browser)
- Add human-like delays (1-3s jitter)
- Use persistent context with real browser profile
- Test with ChatGPT Plus account (less restrictive)

**Contingency:** If web automation fails, pivot to OpenAI API (higher cost but reliable)

### Risk 2: ChatGPT Gives Wrong Poker Advice

**Likelihood:** MEDIUM  
**Impact:** HIGH (undermines learning value)

**Mitigation:**
- User sees full conversation (can spot errors)
- Manual intervention mode (user corrects ChatGPT)
- Cross-reference with known GTO sources
- Add disclaimer: "AI-generated, verify critical decisions"
- Phase 2: Add PokerKit validation layer

**Contingency:** Position as "learning conversation starter" not "authoritative GTO source"

### Risk 3: Context Overflow Degrades Quality

**Likelihood:** HIGH  
**Impact:** MEDIUM (quality degrades over time)

**Mitigation:**
- Use sub-agents after 15-20 turns
- Split sessions by topic/subtree
- Externalize state to files (don't rely on context)
- Implement checkpointing (save progress frequently)

**Contingency:** Restart conversation with summary of previous context

### Risk 4: Session Expiration Breaks Long Runs

**Likelihood:** MEDIUM  
**Impact:** MEDIUM (loses progress)

**Mitigation:**
- Save storageState after every successful interaction
- Implement session health checks before each action
- Auto-retry with re-authentication on failure
- Checkpoint progress to disk frequently

**Contingency:** Resume from last checkpoint, regenerate lost nodes

## Technical Debt Warnings

### Avoid These Patterns

**1. Hardcoded Selectors**
- **Problem:** ChatGPT UI changes frequently, CSS selectors break
- **Solution:** Use accessibility tree (role-based selectors), fallback chains

**2. Synchronous Blocking**
- **Problem:** Waiting for ChatGPT responses blocks entire system
- **Solution:** Async/await patterns, timeout handling, progress indicators

**3. Monolithic Orchestrator**
- **Problem:** Single agent hits context limits, becomes unreliable
- **Solution:** Sub-agent architecture from Phase 2

**4. No Error Recovery**
- **Problem:** Single failure kills entire tree generation
- **Solution:** Checkpoint system, retry logic, graceful degradation

**5. Manual Session Management**
- **Problem:** Fragile cookie handling, frequent re-authentication
- **Solution:** Playwright persistent context + storageState API

## Success Metrics

### MVP Validation Criteria

**Must achieve to proceed to v1.x:**
- [ ] Generate 1 complete decision tree (BTN vs BB, 2-3 flop textures)
- [ ] Zero manual intervention needed after initial login
- [ ] Session survives 30+ minute generation run
- [ ] Output is human-readable and structurally correct
- [ ] User can navigate tree as folders/files
- [ ] ChatGPT provides explanations (not just ranges/frequencies)

**Nice to have:**
- [ ] Generation completes in <1 hour
- [ ] No bot detection issues
- [ ] User intervenes <3 times per tree

### Long-term Success Indicators

**Product-market fit signals:**
- Users generate multiple trees (repeat usage)
- Users share generated trees with others
- Users request additional positions/scenarios
- Users prefer this over manual solver queries

**Technical health indicators:**
- Session success rate >95%
- Bot detection rate <5%
- Context overflow incidents <1 per tree
- Average generation time <2 hours

## Next Steps for Roadmap Creation

### Immediate Actions

1. **Validate existing implementation** — Review phase-2-browser-automation branch code
2. **Identify gaps** — Compare existing code to architecture recommendations
3. **Define phases** — Break remaining work into 4-6 phases
4. **Estimate effort** — Size each phase (days/weeks)
5. **Sequence phases** — Order by dependencies and risk

### Questions to Answer

- **Q1:** How much of browser automation is already working?
- **Q2:** Is session persistence implemented?
- **Q3:** Are there any ChatGPT interaction tests?
- **Q4:** What's the current state of markdown generation?
- **Q5:** Is there any sub-agent infrastructure?

### Research Gaps

**Low confidence areas (need validation):**
- ChatGPT's actual poker knowledge quality (need to test)
- Optimal conversation length before context degrades (need to measure)
- Real bot detection rate with stealth mode (need to test)
- Time to generate complete tree (need to benchmark)

**Recommend:** Build small prototype to validate these unknowns before committing to full roadmap.

## Sources Summary

**Poker Training Systems:**
- [Top Poker Training Software 2026](https://worldmetrics.org/best/poker-training-software/)
- [5 Best GTO Solvers](https://www.hudstore.poker/5-best-gto-poker-solvers)
- [Poker Solvers Guide 2026](https://pokerfuse.com/learn-poker/tools/poker-solvers/)
- [Best Poker Training Sites 2026](https://pokerati.com/best-poker-training-sites/)

**Browser Automation:**
- [Playwright Guide 2026](https://blog.hashscraper.com/posts/playwright-crawling-complete-guide-2026-from-installation-to-anti-bot-bypass-1)
- [Playwright Best Practices](https://www.browserstack.com/guide/playwright-best-practices)
- [Playwright vs Selenium 2026](https://www.glukhov.org/post/2026/02/playwright-vs-selenium-puppeteer-lambdatest-zenrows/)

**ChatGPT Automation:**
- [ChatGPT Automation Guide](https://www.glbgpt.com/hub/how-to-use-chatgpt-agent/)
- [ChatGPT Features 2026](https://www.gend.co/blog/chatgpt-2026-latest-features)
- [ChatGPT Poker Coach](https://www.pokerlistings.com/blog/how-to-build-an-ai-poker-coach-with-chatgpt)

**Architecture Patterns:**
- [Playwright for AI Agents](https://bytetunnels.com/posts/playwright-for-browser-automation-in-ai-agents/)
- [Claude Subagents Guide](https://www.cursor-ide.com/blog/claude-subagents)
- [Context Window Management](https://www.f5.com/company/blog/managing-context-windows-in-ai-isnt-magic-its-architecture)

**Poker Libraries:**
- [PokerKit Documentation](https://pokerkit.readthedocs.io/en/stable/)
- [PokerKit Paper](https://ar5iv.labs.arxiv.org/abs/2308.07327)

---
*Research summary for: Poker GTO Decision Tree Generator*
*Researched: 2026-03-15*
*Confidence: HIGH - Based on 40+ sources from 2025-2026*
