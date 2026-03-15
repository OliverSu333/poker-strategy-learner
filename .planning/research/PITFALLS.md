# Pitfalls Research

**Domain:** Browser Automation + AI Chat Control (Playwright + ChatGPT)
**Researched:** 2026-03-15
**Confidence:** HIGH

## Critical Pitfalls

### Pitfall 1: Bot Detection Kills Automation

**What goes wrong:**
ChatGPT (and most modern web apps) deploy sophisticated anti-bot systems that detect headless browsers through fingerprinting, behavioral analysis, and TLS signatures. Your automation gets blocked with Cloudflare challenges, CAPTCHAs, or silent failures where the page loads but critical elements never appear.

**Why it happens:**
Playwright's default configuration leaves detectable traces: `navigator.webdriver` is true, missing browser plugins, suspicious canvas fingerprints, mechanical timing patterns, and HTTP/2 fingerprints that don't match real browsers. [Source: [Playwright Bot Detection](https://browserstack.wpengine.com/guide/playwright-bot-detection), [Cloudflare Bypass 2026](https://roundproxies.com/blog/bypass-cloudflare/)]

**How to avoid:**
- Use `playwright-extra` with stealth plugins to mask automation signals
- Launch with persistent context (`launchPersistentContext`) to maintain realistic browser profiles
- Add human-like delays with random jitter (1-3 seconds between actions)
- Avoid headless mode for ChatGPT - use headed browser with `headless: false`
- Rotate user agents and maintain consistent browser fingerprints
- Never use default Chromium - use real Chrome/Firefox installations

**Warning signs:**
- Cloudflare "Checking your browser" loops
- Elements load but remain unclickable
- Session works locally but fails in CI/Docker
- Intermittent "Access Denied" or 403 errors
- ChatGPT shows "unusual activity" warnings

**Phase to address:**
Phase 2 (Browser Automation Setup) - Must be solved before any ChatGPT interaction works reliably.

---

### Pitfall 2: Session Expiration Destroys Long Conversations

**What goes wrong:**
ChatGPT sessions expire after inactivity (typically 1-2 hours) or when conversation length triggers server-side limits. Your automation loses authentication mid-conversation, causing all subsequent requests to fail silently or redirect to login. [Source: [ChatGPT Session Issues](https://community.openai.com/t/chatgpt-absurdly-slow-im-paying-for-this-people-you-had-one-job/1134615)]

**Why it happens:**
Developers assume sessions persist indefinitely and don't implement session health checks. ChatGPT reloads entire conversation history on each message, causing exponential slowdown and eventual timeout as conversations grow beyond ~50 turns.

**How to avoid:**
- Implement session health checks before each interaction (verify presence of chat input element)
- Save `storageState` after manual login and reload it on session expiration
- Split long conversations into multiple sessions by topic/subtree
- Monitor for session expiration signals (redirect to login, missing UI elements)
- Implement automatic re-authentication flow with saved credentials
- Set conversation length limits (max 30-40 turns per session)

**Warning signs:**
- Automation hangs waiting for response that never comes
- Sudden redirects to login page
- "ChatGPT is unresponsive" alerts
- Response times increasing exponentially with conversation length
- Missing chat history after page reload

**Phase to address:**
Phase 2 (Browser Automation) - Session management must be robust from the start.
Phase 4 (Multi-Session Management) - Implement session splitting strategy.

---

### Pitfall 3: Context Window Overflow in Multi-Turn Orchestration

**What goes wrong:**
Claude (the orchestrator) loses critical context as the conversation with ChatGPT grows. After 20-30 exchanges, Claude starts forgetting initial instructions, making contradictory decisions, or hallucinating previous responses. Reliability drops by 112% in multi-turn scenarios. [Source: [LLMs Get Lost](https://ownyourai.com/llms-get-lost-in-multi-turn-conversation/), [Multi-Turn Failures](https://www.prompthub.us/blog/why-llms-fail-in-multi-turn-conversations-and-how-to-fix-it)]

**Why it happens:**
Every ChatGPT response, screenshot, and intermediate state gets appended to Claude's context. The context window fills with conversation history, pushing out system instructions and critical constraints. LLMs exhibit "context amnesia" where recent information overwrites earlier critical details.

**How to avoid:**
- Use sub-agents for each decision tree branch (fresh context per subtree)
- Externalize state to files: save conversation summaries, decision paths, and range data to structured files
- Implement checkpointing: save state after each major decision node
- Use structured memory: extract key facts (ranges, frequencies, paths) into compact JSON
- Limit conversation depth: spawn new sub-agent after 15-20 turns
- Include critical constraints in every sub-agent prompt, not just initial prompt

**Warning signs:**
- Claude asks questions already answered earlier
- Contradictory decisions (e.g., different range percentages for same scenario)
- Forgetting to ask ChatGPT and making poker decisions itself
- Reverting to default behaviors despite explicit instructions
- Hallucinating ChatGPT responses that never occurred

**Phase to address:**
Phase 5 (Sub-Agent Architecture) - Critical for maintaining reliability across deep decision trees.

---

### Pitfall 4: Selector Brittleness Breaks on UI Updates

**What goes wrong:**
ChatGPT updates its UI (React component changes, CSS class renames, DOM restructuring), and all your selectors break instantly. Automation fails with "element not found" errors despite the page loading successfully. [Source: [Selector Brittleness](https://www.technetexperts.com/robust-scraper-pagination-heuristics/), [DOM Selection Best Practices](https://www.webscrapinghq.com/blog/playwright-dom-selection-best-practices)]

**Why it happens:**
Developers use auto-generated CSS classes (`.css-123xyz`), brittle XPath expressions, or overly specific selectors that couple tightly to implementation details. Modern frameworks like React generate dynamic class names that change with every build.

**How to avoid:**
- Prefer semantic locators: `getByRole('textbox')`, `getByPlaceholder('Send a message')`
- Use ARIA labels and data-testid attributes when available
- Avoid: auto-generated classes, deep CSS paths, positional selectors
- Implement fallback selector chains: try semantic first, fall back to text content
- Use text content matching: `page.getByText('Send')` more stable than class names
- Test selectors against multiple ChatGPT UI versions if possible
- Build selector health checks: verify critical selectors on startup

**Warning signs:**
- "Element not found" errors after ChatGPT UI updates
- Selectors work in dev but fail in production
- Need to update selectors every few weeks
- Selectors break when ChatGPT A/B tests new UI
- Different behavior between ChatGPT Plus and Free tiers

**Phase to address:**
Phase 2 (Browser Automation) - Use resilient selectors from day one.
Phase 8 (Testing & Optimization) - Add selector health monitoring.

---

### Pitfall 5: Race Conditions Create Flaky Automation

**What goes wrong:**
Automation clicks buttons before they're ready, reads responses before they're complete, or proceeds to next step while ChatGPT is still typing. Tests pass locally but fail in CI. Success rate drops to 60-80% with no code changes. [Source: [Flaky Tests](https://betterstack.com/community/guides/testing/avoid-flaky-playwright-tests/), [Race Conditions](https://testautomationu.applitools.com/selenium-webdriver-python-tutorial/chapter8.html)]

**Why it happens:**
Developers rely on fixed delays (`sleep(2)`) instead of waiting for actual conditions. ChatGPT's response streaming creates dynamic timing - responses can take 2 seconds or 20 seconds depending on complexity. Network latency varies between environments.

**How to avoid:**
- Never use fixed `sleep()` - always wait for conditions
- Wait for ChatGPT response completion: monitor for stop button disappearing or regenerate button appearing
- Use Playwright's auto-waiting: `page.click()` waits for element to be actionable
- Implement custom wait conditions: `page.waitForFunction()` for streaming completion
- Set appropriate timeouts: 30-60 seconds for ChatGPT responses (complex queries take time)
- Add retry logic with exponential backoff for transient failures
- Verify element state before interaction: `isVisible()`, `isEnabled()`

**Warning signs:**
- Tests pass 3 times then fail once with no changes
- Different success rates between local and CI
- "Element not clickable" or "Element detached from DOM" errors
- Partial responses captured (ChatGPT still typing)
- Actions trigger before page fully loads

**Phase to address:**
Phase 2 (Browser Automation) - Implement proper waiting strategies from the start.
Phase 8 (Testing & Optimization) - Add retry logic and timeout tuning.

---

### Pitfall 6: Rate Limiting Triggers Silent Failures

**What goes wrong:**
ChatGPT rate limits your automation after 20-50 requests in quick succession. Instead of clear errors, you get degraded responses, increased latency, or silent failures where messages appear sent but never get responses. [Source: [Rate Limiting](https://scrape.do/blog/web-scraping-rate-limit/), [Adaptive Throttling](https://scrapingant.com/blog/adaptive-throttling-using-live-telemetry-to-keep-scrapers)]

**Why it happens:**
Automation sends requests at mechanical intervals (exactly 2 seconds apart) or in rapid bursts. ChatGPT's rate limiting is multi-layered: per-IP, per-account, per-session, and behavioral analysis. Limits are not documented and change dynamically.

**How to avoid:**
- Add human-like delays: random jitter between 3-8 seconds between messages
- Implement adaptive throttling: slow down if response times increase
- Monitor response latency: if responses take >10s, back off exponentially
- Respect ChatGPT Plus limits: ~50 messages per 3 hours for GPT-4
- Use multiple sessions across different topics to distribute load
- Implement circuit breakers: stop after 3 consecutive slow responses
- Never parallelize requests to same ChatGPT session

**Warning signs:**
- Response times gradually increasing over session
- "Too many requests" errors (rare - usually silent)
- Messages sent but no response generated
- ChatGPT shows "I'm at capacity" messages
- Automation works for first 20 messages then degrades

**Phase to address:**
Phase 3 (Question Generator) - Build throttling into message sending logic.
Phase 8 (Testing & Optimization) - Tune throttling parameters based on observed limits.

---

### Pitfall 7: No Error Recovery = Fragile Automation

**What goes wrong:**
Any error (network glitch, ChatGPT timeout, selector failure) crashes the entire automation. Hours of conversation history lost. No way to resume from failure point. [Source: [Error Recovery](https://arunbaby.com/ai-agents/0033-error-handling-recovery/), [Multi-Agent Recovery](https://galileo.ai/blog/multi-agent-ai-system-failure-recovery)]

**Why it happens:**
Developers focus on happy path and assume everything works. No checkpointing, no state persistence, no retry logic. When failures occur (and they will), there's no recovery mechanism.

**How to avoid:**
- Implement checkpointing: save conversation state after each Q&A pair
- Externalize state: write decision tree progress to files continuously
- Add retry logic: 3 attempts with exponential backoff for transient failures
- Distinguish error types: retry network errors, abort on authentication failures
- Implement circuit breakers: stop after N consecutive failures, alert operator
- Save screenshots on failure for debugging
- Log all interactions: questions sent, responses received, actions taken
- Build resume capability: detect incomplete subtrees and continue from last checkpoint

**Warning signs:**
- Single failure requires restarting entire process
- No way to know what was completed before failure
- Lost work when automation crashes
- Can't debug failures without reproducing them
- No visibility into what went wrong

**Phase to address:**
Phase 6 (Error Handling & Recovery) - Dedicated phase for robust error handling.
Phase 7 (Markdown Generation) - Ensure partial results are saved continuously.

---

### Pitfall 8: Conversation State Confusion Across Sessions

**What goes wrong:**
When using multiple ChatGPT sessions (one per decision branch), Claude loses track of which session contains which context. Asks same questions to different sessions, mixes up responses, or sends follow-up questions to wrong session. [Source: [State Management](https://arunbaby.com/ai-agents/0032-state-management-checkpoints/), [Session Management](https://www.zedhaque.com/blog/voice-agents-session-management/)]

**Why it happens:**
No explicit session-to-context mapping. Claude treats all ChatGPT sessions as interchangeable. No mechanism to track "Session A is for dry flops, Session B is for wet flops."

**How to avoid:**
- Maintain explicit session registry: map session IDs to decision tree paths
- Include session context in every sub-agent prompt: "You are working with Session X which covers [topic]"
- Use session naming: create sessions with descriptive names visible in UI
- Implement session validation: verify session context before sending questions
- One session per major decision branch (flop type, turn card category)
- Save session metadata: creation time, topic, last interaction, message count
- Close sessions explicitly when branch is complete

**Warning signs:**
- Asking ChatGPT about scenarios not relevant to current session
- Confusion about what was already discussed
- Duplicate questions across sessions
- Responses don't match expected context
- Sub-agents referencing information from different sessions

**Phase to address:**
Phase 4 (Multi-Session Management) - Build session tracking from the start.
Phase 5 (Sub-Agent Architecture) - Ensure sub-agents receive correct session context.

---

## Technical Debt Patterns

Shortcuts that seem reasonable but create long-term problems.

| Shortcut | Immediate Benefit | Long-term Cost | When Acceptable |
|----------|-------------------|----------------|-----------------|
| Hardcoded CSS selectors | Fast to implement | Breaks on every UI update, requires constant maintenance | Never - always use semantic locators |
| Fixed sleep() delays | Simple, works locally | Flaky in production, wastes time, unreliable | Never - use condition-based waits |
| Single ChatGPT session for everything | Simpler state management | Context overflow, session timeouts, rate limiting | Only for MVP with <20 total questions |
| No checkpointing | Faster initial development | Lost work on failures, can't resume, debugging nightmare | Never - implement from Phase 2 |
| Manual login every time | No credential storage needed | Wastes time, breaks automation, not scalable | Only during initial development |
| Storing session tokens in code | Quick to implement | Security risk, tokens expire, not portable | Never - use storageState files |
| Synchronous error handling | Simpler code flow | Crashes on first error, no recovery | Only for throwaway prototypes |
| No logging/instrumentation | Faster to write | Impossible to debug production issues | Never - add logging from day one |

---

## Integration Gotchas

Common mistakes when connecting to external services.

| Integration | Common Mistake | Correct Approach |
|-------------|----------------|------------------|
| ChatGPT Web UI | Assuming stable DOM structure | Use semantic locators, implement fallback selectors, monitor for UI changes |
| ChatGPT Authentication | Storing credentials in code | Use persistent browser context with saved storageState, implement session health checks |
| ChatGPT Response Streaming | Reading response before completion | Wait for streaming indicators (stop button disappears, regenerate appears) |
| Playwright Browser Launch | Using default headless mode | Use headed mode or persistent context with stealth plugins to avoid detection |
| Cloudflare Protection | Ignoring anti-bot measures | Use real browser profiles, human-like timing, avoid headless mode |
| Session Persistence | Assuming sessions last forever | Implement session expiration detection and re-authentication flow |
| Rate Limiting | Sending requests at fixed intervals | Add random jitter, implement adaptive throttling based on response times |
| Context Window | Treating Claude's memory as infinite | Externalize state to files, use sub-agents, implement checkpointing |

---

## Performance Traps

Patterns that work at small scale but fail as usage grows.

| Trap | Symptoms | Prevention | When It Breaks |
|------|----------|------------|----------------|
| Single session for entire tree | Exponential slowdown, timeouts | Split into multiple sessions by topic | After 30-40 message exchanges |
| No conversation length limits | ChatGPT reloads entire history each time | Limit sessions to 30 turns, spawn new session | After 50+ messages (2-3 minute delays) |
| Loading full conversation history into Claude | Context window overflow, forgotten instructions | Externalize to files, use structured summaries | After 15-20 Q&A pairs |
| Sequential sub-agent execution | Hours to generate full tree | Parallelize independent branches (with separate sessions) | When tree has >5 major branches |
| Saving full HTML on every interaction | Disk space explosion, slow I/O | Save only extracted text/responses | After 100+ interactions |
| No response caching | Redundant API calls for same questions | Cache ChatGPT responses by question hash | When asking similar questions across branches |
| Synchronous screenshot capture | Blocks automation flow | Capture screenshots asynchronously in background | When taking >10 screenshots per session |

---

## Security Mistakes

Domain-specific security issues beyond general web security.

| Mistake | Risk | Prevention |
|---------|------|------------|
| Committing storageState files | Exposes ChatGPT session tokens, account compromise | Add to .gitignore, use environment-specific paths |
| Storing OpenAI credentials in code | Account theft, unauthorized usage | Use environment variables, secure credential storage |
| Running automation with admin privileges | System compromise if browser exploited | Use minimal permissions, sandboxed browser profiles |
| No session isolation between runs | Session leakage, cross-contamination | Use fresh browser contexts, clear state between runs |
| Logging full ChatGPT responses | Exposes sensitive conversation data | Sanitize logs, log only metadata (timestamps, success/failure) |
| Sharing browser profiles across users | Account mixing, privacy violations | One profile per user/project, isolated storage |
| No timeout on browser processes | Resource exhaustion, zombie processes | Set process timeouts, implement cleanup on exit |

---

## UX Pitfalls

Common user experience mistakes in this domain.

| Pitfall | User Impact | Better Approach |
|---------|-------------|-----------------|
| No visibility into automation progress | User doesn't know if it's working or stuck | Real-time logging to console, progress indicators, estimated time remaining |
| No way to intervene during execution | Can't stop runaway automation, wasted resources | Implement pause/resume, graceful shutdown on Ctrl+C |
| Cryptic error messages | User can't diagnose or fix issues | User-friendly errors with suggested actions ("Session expired - please re-login") |
| No preview before committing | User discovers issues after hours of generation | Show sample output early, allow validation before full run |
| Lost work on crashes | Frustration, wasted time | Auto-save progress, resume from last checkpoint |
| No way to validate ChatGPT responses | Garbage in, garbage out | Show responses to user, allow correction/regeneration |
| All-or-nothing execution | Can't generate partial trees | Support subtree generation, incremental builds |
| No dry-run mode | Can't test without consuming API quota | Implement mock mode for testing |

---

## "Looks Done But Isn't" Checklist

Things that appear complete but are missing critical pieces.

- [ ] **Browser Automation:** Often missing anti-detection measures — verify works against Cloudflare-protected sites
- [ ] **Session Management:** Often missing expiration handling — verify automation recovers from session timeout
- [ ] **Selector Strategy:** Often missing fallback selectors — verify works after ChatGPT UI update
- [ ] **Wait Conditions:** Often missing streaming completion check — verify captures full responses, not partial
- [ ] **Error Handling:** Often missing retry logic — verify recovers from transient network failures
- [ ] **State Persistence:** Often missing checkpointing — verify can resume after crash
- [ ] **Rate Limiting:** Often missing adaptive throttling — verify doesn't trigger rate limits over 50+ messages
- [ ] **Context Management:** Often missing sub-agent strategy — verify maintains reliability over 30+ turn conversations
- [ ] **Session Isolation:** Often missing session-to-context mapping — verify doesn't mix up multi-session conversations
- [ ] **Logging:** Often missing structured logs — verify can debug production failures from logs alone
- [ ] **Cleanup:** Often missing browser process termination — verify no zombie processes after exit
- [ ] **Security:** Often missing credential protection — verify no secrets in code or logs

---

## Recovery Strategies

When pitfalls occur despite prevention, how to recover.

| Pitfall | Recovery Cost | Recovery Steps |
|---------|---------------|----------------|
| Bot detection triggered | MEDIUM | Switch to persistent context with real browser profile, add stealth plugins, increase delays |
| Session expired | LOW | Detect expiration, reload storageState, re-authenticate if needed, resume from last checkpoint |
| Context overflow | MEDIUM | Spawn new sub-agent with fresh context, load only essential state from files |
| Selector broken | LOW | Update to semantic locator, add fallback selector chain, test against current UI |
| Race condition | LOW | Add explicit wait for condition, increase timeout, verify element state before action |
| Rate limited | LOW | Implement exponential backoff, reduce request rate, wait for limit reset |
| No error recovery | HIGH | Requires architecture change - add checkpointing, state externalization, retry logic |
| Session confusion | MEDIUM | Add session registry, include context in prompts, validate session before sending |
| Flaky automation | MEDIUM | Replace fixed delays with condition waits, add retry logic, improve selectors |
| Lost conversation state | HIGH | Requires checkpointing - if not implemented, must restart from beginning |

---

## Pitfall-to-Phase Mapping

How roadmap phases should address these pitfalls.

| Pitfall | Prevention Phase | Verification |
|---------|------------------|--------------|
| Bot Detection | Phase 2 (Browser Automation) | Successfully interact with ChatGPT without Cloudflare challenges |
| Session Expiration | Phase 2 (Browser Automation) | Automation recovers from 2-hour idle session timeout |
| Context Overflow | Phase 5 (Sub-Agent Architecture) | Maintain reliability over 50+ turn conversation across sub-agents |
| Selector Brittleness | Phase 2 (Browser Automation) | Selectors work across ChatGPT UI versions (test with Plus and Free) |
| Race Conditions | Phase 2 (Browser Automation) | 100% success rate over 20 consecutive runs |
| Rate Limiting | Phase 3 (Question Generator) | Complete 50-message session without triggering rate limits |
| No Error Recovery | Phase 6 (Error Handling) | Resume from checkpoint after simulated crash |
| Session Confusion | Phase 4 (Multi-Session Management) | Correctly route questions to appropriate sessions |
| Performance Degradation | Phase 8 (Testing & Optimization) | Maintain <5s response time over 100+ interactions |
| Security Issues | Phase 2 (Browser Automation) | No credentials in code, storageState in .gitignore |

---

## Sources

**Browser Automation & Anti-Bot:**
- [Playwright Best Practices 2026](https://www.browserstack.com/guide/playwright-best-practices)
- [Playwright Bot Detection Guide](https://browserstack.wpengine.com/guide/playwright-bot-detection)
- [Cloudflare Bypass 2026](https://roundproxies.com/blog/bypass-cloudflare/)
- [Playwright Anti-Bot Bypass](https://blog.hashscraper.com/posts/playwright-crawling-complete-guide-2026-from-installation-to-anti-bot-bypass-1)
- [Headless Browser Detection](https://www.nstbrowser.io/wiki/headless-browsers-anti-fingerprint-guide)

**Flaky Tests & Race Conditions:**
- [Avoiding Flaky Playwright Tests](https://betterstack.com/community/guides/testing/avoid-flaky-playwright-tests/)
- [Playwright Flaky Tests Detection](https://testdino.com/blog/playwright-flaky-tests/)
- [Handling Race Conditions](https://testautomationu.applitools.com/selenium-webdriver-python-tutorial/chapter8.html)

**Session Management:**
- [Playwright Authentication State](https://roundproxies.com/blog/authentication-playwright/)
- [Playwright Storage State](https://www.browserstack.com/guide/playwright-storage-state)
- [Persistent Context in Playwright](https://medium.com/@anandpak108/using-persistent-context-in-playwright-for-browser-sessions-c639d9a5113d)

**ChatGPT Issues:**
- [ChatGPT Session Problems](https://community.openai.com/t/chatgpt-absurdly-slow-im-paying-for-this-people-you-had-one-job/1134615)
- [ChatGPT Agent Issues](https://scalevise.com/resources/chatgpt-agent-not-working-heres-how-to-fix-common-issues)

**Multi-Turn Conversation:**
- [LLMs Get Lost in Multi-Turn](https://ownyourai.com/llms-get-lost-in-multi-turn-conversation/)
- [Why LLMs Fail Multi-Turn](https://www.prompthub.us/blog/why-llms-fail-in-multi-turn-conversations-and-how-to-fix-it)
- [Multi-Turn AI Conversations](https://www.eesel.ai/blog/multi-turn-ai-conversations)

**Context Window Management:**
- [Context Window Management](https://arunbaby.com/ai-agents/0012-context-window-management/)
- [AI Agent Memory Context](https://particula.tech/blog/ai-agent-memory-context-management)
- [Avoiding Context Rot](https://claudecodefornoncoders.substack.com/p/week-11-how-to-avoid-agentic-context)

**Error Handling & Recovery:**
- [Error Handling and Recovery](https://arunbaby.com/ai-agents/0033-error-handling-recovery/)
- [Multi-Agent Failure Recovery](https://galileo.ai/blog/multi-agent-ai-system-failure-recovery)
- [State Management and Checkpoints](https://arunbaby.com/ai-agents/0032-state-management-checkpoints/)

**Selector Strategies:**
- [Playwright DOM Selection Best Practices](https://www.webscrapinghq.com/blog/playwright-dom-selection-best-practices)
- [Selector Brittleness](https://www.technetexperts.com/robust-scraper-pagination-heuristics/)
- [Strengthen Selectors in Playwright](https://www.browsercat.com/post/strengthen-selectors-and-locators-in-playwright)

**Rate Limiting:**
- [Web Scraping Rate Limit](https://scrape.do/blog/web-scraping-rate-limit/)
- [Adaptive Throttling](https://scrapingant.com/blog/adaptive-throttling-using-live-telemetry-to-keep-scrapers)
- [Smart Throttling Algorithms](https://scrapingant.com/blog/smart-throttling-algorithms-balancing-speed-cost-and-block)

---
*Pitfalls research for: Browser Automation + AI Chat Control (Playwright + ChatGPT)*
*Researched: 2026-03-15*
*Confidence: HIGH - Based on current 2025-2026 sources and production experience reports*
