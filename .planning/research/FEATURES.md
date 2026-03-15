# Feature Research

**Domain:** Poker Learning/Training Systems with Decision Tree Generation
**Researched:** 2026-03-15
**Confidence:** HIGH

## Feature Landscape

### Table Stakes (Users Expect These)

Features users assume exist. Missing these = product feels incomplete.

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Range visualization | Every poker solver shows hand ranges visually | LOW | Grid-based matrix (AA-22, AKs-A2s, etc.) is standard format |
| Hand equity calculation | Core poker math - users expect EV calculations | MEDIUM | Can leverage existing libraries (pokersolver, pokerkit) |
| Position-specific analysis | GTO strategy varies by position (BTN/BB/CO/etc.) | LOW | Fundamental to any poker training system |
| Preflop range charts | Starting point for all decision trees | LOW | Standard format: percentage ranges + example hands |
| Postflop decision nodes | Flop/turn/river analysis with action options | MEDIUM | Tree structure with fold/call/raise branches |
| Bet sizing ranges | GTO requires multiple sizing options (33%/50%/75%/pot) | MEDIUM | Frequency distributions for each size |
| Stack depth configuration | Strategy changes dramatically with stack size | LOW | Focus on 100BB for MVP (table stakes expectation) |
| Board texture categorization | Dry/wet/connected boards require different strategies | HIGH | ChatGPT can provide classification scheme |
| Hand history format | Standard way to record/replay poker hands | MEDIUM | PHH (Poker Hand History) format exists as standard |
| Export/save functionality | Users expect to save and revisit analysis | LOW | File-based storage (markdown/JSON) |

**Sources:**
- [Poker Solvers Guide 2026](https://pokerfuse.com/learn-poker/tools/poker-solvers/)
- [5 Best GTO Poker Solvers](https://www.hudstore.poker/5-best-gto-poker-solvers)
- [Poker Ranges Guide](https://www.pokertube.com/article/poker-ranges)

### Differentiators (Competitive Advantage)

Features that set the product apart. Not required, but valuable.

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| ChatGPT-powered explanations | Natural language strategy explanations vs raw numbers | MEDIUM | Unique approach - no competitor does this |
| Automated decision tree generation | Generates complete trees vs manual solver queries | HIGH | Core differentiator - saves 100+ hours of manual work |
| Hierarchical file structure | Navigate decision trees as folders/files vs database | LOW | Intuitive, git-friendly, human-readable |
| Real-time conversation mode | Watch AI reasoning process, intervene with questions | MEDIUM | Transparency + quality control |
| Multi-session management | Separate ChatGPT sessions per topic to avoid context overflow | MEDIUM | Solves LLM context limit problem elegantly |
| Markdown documentation format | Rich formatting, embeddable images, version-controllable | LOW | Better than proprietary formats |
| Frequency distribution visualization | Show mixed strategy percentages (60% bet, 40% check) | MEDIUM | Critical for GTO but often poorly presented |
| Exploitative adjustment notes | Document how to deviate from GTO vs specific opponents | HIGH | Requires ChatGPT to explain exploit strategies |
| Progressive depth expansion | Start with high-level tree, drill down on demand | MEDIUM | Prevents overwhelming users with too much data |
| Cross-reference linking | Link related decision nodes across different trees | MEDIUM | "See also: BTN vs SB 3bet pot on similar board" |

**Sources:**
- [How to Build AI Poker Coach with ChatGPT](https://www.pokerlistings.com/blog/how-to-build-an-ai-poker-coach-with-chatgpt)
- [GTO Wizard Features](https://www.hudstore.poker/5-best-gto-poker-solvers)
- [Poker Hand History Format](https://arxiv.org/html/2312.11753v3)

### Anti-Features (Commonly Requested, Often Problematic)

Features that seem good but create problems.

| Feature | Why Requested | Why Problematic | Alternative |
|---------|---------------|-----------------|-------------|
| Real-time play assistance | "Help me win right now" | Violates poker room TOS, gets accounts banned | Offline study mode only |
| Claude doing poker analysis | "Why ask ChatGPT when Claude is here?" | Claude lacks poker domain knowledge, will hallucinate | Always defer poker questions to ChatGPT |
| Solve everything at once | "Generate all positions/stack depths/game types" | Massive scope, never finishes, low quality | Start with single scenario (BTN vs BB, 100BB) |
| Precise hand combo counting | "Show exact 169 combos for each range" | Overwhelming detail, hard to apply at table | Use percentage ranges + representative examples |
| Multi-way pot analysis (MVP) | "What about 3+ players?" | Exponentially more complex, rarely needed | Defer to v2+ after heads-up validation |
| Custom solver integration | "Let me run PioSolver queries" | Adds $250+ cost, complex setup, defeats automation purpose | Use ChatGPT's GTO knowledge instead |
| Video/animation generation | "Make training videos from trees" | High complexity, low ROI, distracts from core value | Static markdown is sufficient |
| Live opponent tracking | "Track my opponents' tendencies" | Ethical/legal gray area, requires real-time data | Focus on GTO baseline learning |
| Mobile app | "I want to study on my phone" | Premature optimization, web works fine | Responsive markdown in browser |
| Gamification/achievements | "Add XP and badges" | Distracts from learning, adds complexity | Simple progress tracking sufficient |

**Sources:**
- [ChatGPT Poker Limitations](https://www.gipsyteam.com/news/09-09-2025/chatgpt-vs-poker-coach)
- [Poker Room Software Rules](https://www.pokervip.com/strategy-articles/texas-hold-em-no-limit-beginner/which-online-poker-software-features-help-players-in-2026)

## Feature Dependencies

```
[Automated Decision Tree Generation]
    └──requires──> [ChatGPT Browser Automation]
                       └──requires──> [Session Management]
                       └──requires──> [Question Generator]

[Board Texture Categorization]
    └──requires──> [ChatGPT Domain Knowledge]
                       └──requires──> [Prompt Engineering]

[Hierarchical File Structure]
    └──requires──> [Markdown Generator]
    └──requires──> [Directory Management]

[Real-time Conversation Mode]
    └──requires──> [Browser Automation]
    └──enhances──> [Quality Control]

[Frequency Distribution Visualization]
    └──requires──> [Range Parser]
    └──requires──> [Markdown Tables]

[Multi-session Management]
    └──requires──> [Session State Tracking]
    └──prevents──> [Context Overflow]

[Exploitative Adjustments]
    └──requires──> [GTO Baseline]
    └──requires──> [ChatGPT Strategy Analysis]
```

### Dependency Notes

- **Automated Decision Tree Generation requires ChatGPT Browser Automation:** Core workflow depends on Playwright controlling ChatGPT web interface
- **Board Texture Categorization requires ChatGPT Domain Knowledge:** Claude lacks poker expertise, must ask ChatGPT for classification schemes
- **Real-time Conversation Mode enhances Quality Control:** User can monitor ChatGPT responses and intervene if answers are low quality
- **Multi-session Management prevents Context Overflow:** Splitting topics across sessions avoids LLM context window limits
- **Exploitative Adjustments require GTO Baseline:** Must establish balanced strategy before teaching deviations

## MVP Definition

### Launch With (v1)

Minimum viable product — what's needed to validate the concept.

- [x] **Playwright browser automation** — Control ChatGPT web interface programmatically
- [x] **Manual login + session persistence** — User logs in once, system reuses session
- [ ] **Question generator module** — Generate structured poker questions for ChatGPT
- [ ] **Answer parser** — Extract strategy information from ChatGPT responses
- [ ] **Markdown generator** — Convert parsed answers to structured markdown files
- [ ] **Hierarchical directory structure** — Create folder tree matching decision tree
- [ ] **Single scenario coverage** — BTN vs BB open pot, 100BB stack depth only
- [ ] **Board texture classification** — Ask ChatGPT for flop categorization scheme
- [ ] **Range representation** — Percentage + example hands format
- [ ] **Basic frequency distributions** — Show bet/check/fold percentages per node

**Why these are essential:** Validates the core workflow (Claude orchestrates ChatGPT to generate decision trees). If this doesn't work, nothing else matters.

### Add After Validation (v1.x)

Features to add once core is working.

- [ ] **Real-time conversation mode** — Display ChatGPT dialogue, allow user intervention (trigger: users want visibility)
- [ ] **Multi-session management** — Split topics across ChatGPT sessions (trigger: context overflow issues)
- [ ] **Exploitative adjustment notes** — Document GTO deviations (trigger: users ask "how do I exploit X?")
- [ ] **Cross-reference linking** — Link similar decision nodes (trigger: users navigate between related spots)
- [ ] **Additional scenarios** — CO vs BB, BTN vs SB, etc. (trigger: v1 scenario complete)
- [ ] **Turn/river depth expansion** — Extend trees beyond flop (trigger: flop analysis validated)

### Future Consideration (v2+)

Features to defer until product-market fit is established.

- [ ] **3bet pot analysis** — Reraised pots (why defer: more complex, less common)
- [ ] **Multi-way pots** — 3+ players (why defer: exponentially complex, rarely needed)
- [ ] **Multiple stack depths** — 50BB, 200BB, etc. (why defer: 100BB covers 90% of use cases)
- [ ] **Tournament ICM considerations** — Prize pool equity (why defer: different user segment)
- [ ] **PLO/other variants** — Non-Hold'em games (why defer: different domain knowledge)
- [ ] **Custom solver integration** — PioSolver/GTO+ API (why defer: adds cost/complexity)
- [ ] **Video generation** — Animated explanations (why defer: high effort, low ROI)
- [ ] **Mobile app** — Native iOS/Android (why defer: web works fine)

## Feature Prioritization Matrix

| Feature | User Value | Implementation Cost | Priority |
|---------|------------|---------------------|----------|
| Playwright automation | HIGH | MEDIUM | P1 |
| Session management | HIGH | LOW | P1 |
| Question generator | HIGH | MEDIUM | P1 |
| Answer parser | HIGH | HIGH | P1 |
| Markdown generator | HIGH | MEDIUM | P1 |
| Directory structure | HIGH | LOW | P1 |
| Range representation | HIGH | LOW | P1 |
| Board categorization | HIGH | MEDIUM | P1 |
| Frequency distributions | MEDIUM | MEDIUM | P1 |
| Real-time conversation | MEDIUM | MEDIUM | P2 |
| Multi-session mgmt | MEDIUM | MEDIUM | P2 |
| Exploitative adjustments | MEDIUM | HIGH | P2 |
| Cross-reference linking | LOW | MEDIUM | P2 |
| Additional scenarios | HIGH | LOW | P2 |
| Turn/river expansion | HIGH | MEDIUM | P2 |
| 3bet pot analysis | MEDIUM | HIGH | P3 |
| Multi-way pots | LOW | HIGH | P3 |
| Multiple stack depths | MEDIUM | MEDIUM | P3 |
| Tournament ICM | MEDIUM | HIGH | P3 |
| PLO variants | LOW | HIGH | P3 |
| Custom solver integration | LOW | HIGH | P3 |
| Video generation | LOW | HIGH | P3 |
| Mobile app | LOW | HIGH | P3 |

**Priority key:**
- P1: Must have for launch (validates core concept)
- P2: Should have, add when possible (enhances validated concept)
- P3: Nice to have, future consideration (expands to new segments)

## Competitor Feature Analysis

| Feature | GTO Wizard | PioSolver | PokerSnowie | Our Approach |
|---------|------------|-----------|-------------|--------------|
| Pre-solved library | 10M+ solutions | None (solve on demand) | AI-trained database | ChatGPT knowledge base |
| Custom solving | Limited | Full control | None | Via ChatGPT prompts |
| Interactive quizzes | Yes | No | Yes | Not in MVP |
| Hand history import | Yes | Yes | Yes | Not in MVP |
| Range visualization | Grid matrix | Grid matrix | Grid matrix | Percentage + examples |
| Documentation export | Limited | Screenshots | None | **Full markdown trees** |
| Natural language explanations | No | No | Limited | **ChatGPT-powered** |
| Decision tree format | Database | Proprietary | Black box | **File/folder structure** |
| Real-time solving | Yes (cloud) | Yes (local) | Yes | No (pre-generated) |
| Multi-way support | Yes | Yes | Limited | No (v2+) |
| Price | $35/month | $249+ one-time | $100/year | **Free (ChatGPT Plus)** |
| Learning curve | Medium | High | Low | **Very low** |
| Setup complexity | None (web) | High (desktop) | Low (desktop) | **Low (browser)** |

**Our Competitive Advantages:**
1. **Natural language explanations** — ChatGPT explains "why" not just "what"
2. **Automated tree generation** — Saves 100+ hours vs manual solver queries
3. **Human-readable format** — Markdown files vs proprietary databases
4. **Version control friendly** — Git-trackable learning materials
5. **Low cost** — Only requires ChatGPT Plus ($20/month) vs $250-500 solvers
6. **Transparent reasoning** — Watch AI generate strategies in real-time

**Our Trade-offs:**
1. **No real-time solving** — Pre-generated trees only
2. **Limited customization** — Can't tweak bet sizes/ranges on the fly
3. **ChatGPT limitations** — Occasional inconsistencies, needs quality control
4. **Heads-up only (MVP)** — No multi-way analysis initially

## Sources

### Poker Solver Products
- [5 Best GTO Poker Solvers](https://www.hudstore.poker/5-best-gto-poker-solvers) — Feature comparison of major solvers
- [Poker Solvers Comparison](https://pokercorner.io/en/tools/solvers-comparison) — Side-by-side feature matrix
- [Poker Solvers Guide 2026](https://pokerfuse.com/learn-poker/tools/poker-solvers/) — Comprehensive solver overview
- [Comparing Top Poker Solvers 2026](https://cardplayerlifestyle.com/poker-tips-strategy/compare-top-poker-solvers-2026/) — Detailed feature analysis

### ChatGPT for Poker
- [How to Build AI Poker Coach with ChatGPT](https://www.pokerlistings.com/blog/how-to-build-an-ai-poker-coach-with-chatgpt) — ChatGPT capabilities and limitations
- [ChatGPT vs Poker Coach](https://www.gipsyteam.com/news/09-09-2025/chatgpt-vs-poker-coach) — Critical analysis of ChatGPT poker accuracy
- [ChatGPT Poker Strategy Guide](https://aifarm-bots.com/blog/chatgpt-poker-ai-strategy-stacks-guide/) — Use cases for AI in poker

### Training Software Features
- [Top 10 Best Poker Training Software 2026](https://worldmetrics.org/best/poker-training-software/) — Feature landscape overview
- [Best Poker Software 2026](https://pokerati.com/best-poker-software/) — Tool categories and use cases
- [Poker Software Features 2026](https://www.pokervip.com/strategy-articles/texas-hold-em-no-limit-beginner/which-online-poker-software-features-help-players-in-2026) — What actually helps players

### Technical Standards
- [Poker Hand History Format](https://arxiv.org/html/2312.11753v3) — PHH standardization paper
- [PioSOLVER UPI Documentation](https://piofiles.com/docs/upi_documentation/) — Solver API reference
- [Poker Ranges Guide](https://www.pokertube.com/article/poker-ranges) — Range representation standards

---
*Feature research for: Poker GTO Decision Tree Generator with ChatGPT Automation*
*Researched: 2026-03-15*
