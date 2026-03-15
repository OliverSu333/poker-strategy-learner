# Architecture Research

**Domain:** Browser Automation + AI Chat Control + Document Generation
**Researched:** 2026-03-15
**Confidence:** HIGH

## Standard Architecture

### System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Orchestration Layer (Claude)                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ Main Agent   │  │  Sub-Agent   │  │  Sub-Agent   │              │
│  │ (Orchestr.)  │→ │  (Question)  │  │  (Document)  │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                 │                 │                       │
├─────────┴─────────────────┴─────────────────┴───────────────────────┤
│                    Browser Automation Layer                          │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                    Playwright Controller                     │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │    │
│  │  │ Session  │  │  State   │  │  Action  │  │  Observe │    │    │
│  │  │ Manager  │  │ Tracker  │  │ Executor │  │  (A11y)  │    │    │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘    │    │
│  └─────────────────────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────────────────────┤
│                    Memory & Context Layer                            │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐  │
│  │ Conversation     │  │ Session Store    │  │ Memory Bank      │  │
│  │ History          │  │ (Multi-session)  │  │ (Persistent)     │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘  │
├─────────────────────────────────────────────────────────────────────┤
│                    Document Generation Layer                         │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │              Tree Structure Manager                          │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │    │
│  │  │  Node    │  │ Hierarchy│  │  Export  │  │  Sync    │    │    │
│  │  │ Builder  │  │ Manager  │  │ Generator│  │ Engine   │    │    │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘    │    │
│  └─────────────────────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────────────────────┤
│                         Storage Layer                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ File System  │  │   Database   │  │  Job Queue   │              │
│  │ (Tree Docs)  │  │  (Sessions)  │  │  (Redis)     │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────────────────────┘
```

### Component Responsibilities

| Component | Responsibility | Typical Implementation |
|-----------|----------------|------------------------|
| **Main Orchestrator** | Task decomposition, sub-agent delegation, result aggregation | Claude Opus/Sonnet with agent SDK |
| **Question Sub-Agent** | Generate poker questions, parse ChatGPT responses | Specialized Claude agent with domain context |
| **Document Sub-Agent** | Structure tree nodes, maintain hierarchy consistency | Claude agent with file system access |
| **Playwright Controller** | Browser lifecycle, page navigation, element interaction | Playwright Node.js API |
| **Session Manager** | Multi-session tracking, context isolation, session persistence | Browser context management + file storage |
| **State Tracker** | Observe page state via accessibility tree | Playwright accessibility snapshot API |
| **Action Executor** | Execute browser actions (click, type, navigate) | Playwright action methods |
| **Conversation History** | Store turn-by-turn dialogue with ChatGPT | In-memory + persistent JSON/SQLite |
| **Session Store** | Manage multiple ChatGPT conversations by topic | File-based or database with session metadata |
| **Memory Bank** | Persistent facts, preferences, interaction patterns | Structured storage (JSON/SQLite) |
| **Tree Structure Manager** | Create/update hierarchical document nodes | File system operations + metadata tracking |
| **Node Builder** | Generate README.md content for each decision node | Template-based generation with AI assistance |
| **Hierarchy Manager** | Maintain parent-child relationships, path tracking | Directory structure + metadata files |
| **Export Generator** | Compile final documents from tree structure | Recursive traversal + markdown generation |
| **Sync Engine** | Bidirectional sync between structure and content | Diff detection + AI-assisted propagation |

## Recommended Project Structure

```
src/
├── orchestrator/           # Main orchestration logic
│   ├── main_agent.py      # Primary orchestrator
│   ├── sub_agents/        # Specialized sub-agents
│   │   ├── question_agent.py
│   │   └── document_agent.py
│   └── delegation.py      # Task routing logic
├── browser/               # Browser automation
│   ├── playwright_controller.py
│   ├── session_manager.py
│   ├── state_observer.py
│   └── action_executor.py
├── memory/                # Context & memory management
│   ├── conversation_store.py
│   ├── session_store.py
│   └── memory_bank.py
├── document/              # Document generation
│   ├── tree_manager.py
│   ├── node_builder.py
│   ├── hierarchy.py
│   └── export_generator.py
├── models/                # Data models
│   ├── session.py
│   ├── conversation.py
│   └── tree_node.py
├── utils/                 # Shared utilities
│   ├── config.py
│   └── logger.py
└── main.py               # Entry point

data/
├── sessions/             # Browser session files
├── conversations/        # Conversation history
└── memory/              # Persistent memory store

output/
└── decision_trees/      # Generated tree documents
    └── BTN_vs_BB_openPot/
        ├── README.md
        └── flop_dry_low/
            └── README.md
```

### Structure Rationale

- **orchestrator/:** Separates high-level coordination from execution. Main agent delegates to specialized sub-agents, preventing context overflow and enabling parallel processing.
- **browser/:** Isolates all Playwright-specific code. Session manager handles multi-session complexity, state observer provides clean abstraction over accessibility tree.
- **memory/:** Implements memory-first architecture. Conversation store handles short-term context, memory bank provides long-term persistent knowledge.
- **document/:** Encapsulates tree structure logic. Hierarchy manager maintains consistency, export generator produces final markdown.
- **models/:** Immutable data structures for core entities. Prevents state mutation bugs.

## Architectural Patterns

### Pattern 1: Orchestrator-Subagent Delegation

**What:** Main orchestrator decomposes complex tasks and delegates to specialized sub-agents that execute in parallel or sequence.

**When to use:** When tasks require different expertise domains (poker questions vs. document generation) or when context windows would overflow in a single agent.

**Trade-offs:**
- ✅ Prevents context overflow through isolated agent memory
- ✅ Enables parallel execution of independent subtasks
- ✅ Maintains focused expertise per agent
- ❌ Adds coordination overhead
- ❌ Requires careful state synchronization

**Example:**
```python
class MainOrchestrator:
    def generate_decision_tree(self, scenario):
        # Decompose into subtasks
        tasks = [
            ("question", "Generate flop classification questions"),
            ("browser", "Ask ChatGPT and capture responses"),
            ("document", "Structure responses into tree nodes")
        ]

        # Delegate to specialized agents
        results = {}
        for agent_type, task_desc in tasks:
            agent = self.get_agent(agent_type)
            results[agent_type] = agent.execute(task_desc, context=results)

        return self.aggregate_results(results)
```

### Pattern 2: Memory-First Context Management

**What:** Store conversation history and facts in persistent external memory rather than relying solely on token-based context windows.

**When to use:** Multi-session conversations, long-running interactions, or when context needs to persist across agent restarts.

**Trade-offs:**
- ✅ Avoids context window overflow
- ✅ Enables session continuity across restarts
- ✅ Reduces token costs (retrieve only relevant context)
- ❌ Requires memory retrieval logic
- ❌ Adds storage infrastructure dependency

**Example:**
```python
class MemoryFirstConversation:
    def __init__(self, session_id):
        self.session_id = session_id
        self.memory_bank = MemoryBank()
        self.conversation_store = ConversationStore()

    def send_message(self, message):
        # Retrieve relevant context from memory
        relevant_facts = self.memory_bank.retrieve(message)
        recent_history = self.conversation_store.get_recent(limit=5)

        # Inject into prompt (lightweight context)
        context = {
            "facts": relevant_facts,
            "history": recent_history,
            "message": message
        }

        # Send to ChatGPT via browser automation
        response = self.browser.send_with_context(context)

        # Store interaction
        self.conversation_store.append(message, response)
        self.memory_bank.extract_and_store(response)

        return response
```

### Pattern 3: Observe-Decide-Act Loop

**What:** Browser automation follows a cycle: observe page state → decide action → execute action → observe new state.

**When to use:** Any browser automation where page state determines next action (all ChatGPT interactions).

**Trade-offs:**
- ✅ Robust to dynamic page changes
- ✅ Provides clear debugging points
- ✅ Enables state-based decision making
- ❌ Slower than blind action sequences
- ❌ Requires accessibility tree parsing

**Example:**
```python
class BrowserAutomation:
    def interact_with_chatgpt(self, question):
        while not self.is_goal_achieved():
            # OBSERVE: Capture page state
            state = self.playwright.get_accessibility_snapshot()

            # DECIDE: Determine next action
            action = self.decide_action(state, question)

            # ACT: Execute action
            if action.type == "type":
                self.playwright.fill(action.selector, action.text)
            elif action.type == "click":
                self.playwright.click(action.selector)

            # Wait for state change
            self.playwright.wait_for_load_state()
```

### Pattern 4: Hierarchical Tree Document Generation

**What:** Generate documents as tree structures where parent nodes contain abstractions of children, with bidirectional sync.

**When to use:** Complex decision trees, knowledge bases, or any hierarchical documentation where consistency across levels matters.

**Trade-offs:**
- ✅ Maintains global consistency across document hierarchy
- ✅ Enables high-level edits that propagate down
- ✅ Supports progressive disclosure for readers
- ❌ Requires sync logic between levels
- ❌ More complex than flat document generation

**Example:**
```python
class TreeDocumentGenerator:
    def create_node(self, path, content):
        # Create node with parent context
        parent = self.get_parent_node(path)
        node = {
            "path": path,
            "content": content,
            "parent_summary": parent.summary if parent else None,
            "children": []
        }

        # Generate README.md
        readme = self.generate_readme(node)
        self.write_file(f"{path}/README.md", readme)

        # Update parent summary (bidirectional sync)
        if parent:
            parent.summary = self.regenerate_summary(parent)
            self.update_parent_readme(parent)

        return node

    def generate_readme(self, node):
        return f"""# {node.title}

## Current State
{node.content.state}

## Hero Range
{node.content.hero_range}

## Villain Range
{node.content.villain_range}

## Actions
{node.content.actions}
"""
```

### Pattern 5: Multi-Session Management

**What:** Manage multiple independent ChatGPT conversations, each with isolated context and persistent session state.

**When to use:** When different topics/branches require separate conversation threads to avoid context contamination.

**Trade-offs:**
- ✅ Prevents context mixing between topics
- ✅ Enables parallel conversation threads
- ✅ Allows topic-specific context optimization
- ❌ Requires session lifecycle management
- ❌ Adds complexity to session routing

**Example:**
```python
class MultiSessionManager:
    def __init__(self):
        self.sessions = {}  # topic -> session
        self.browser_contexts = {}  # session_id -> browser_context

    def get_or_create_session(self, topic):
        if topic not in self.sessions:
            # Create new browser context (isolated cookies/storage)
            context = self.playwright.new_context(
                storage_state=f"data/sessions/{topic}.json"
            )
            session = Session(topic=topic, context=context)
            self.sessions[topic] = session
            self.browser_contexts[session.id] = context

        return self.sessions[topic]

    def send_message(self, topic, message):
        session = self.get_or_create_session(topic)
        page = session.context.pages[0]

        # Send message in isolated session
        response = self.interact(page, message)

        # Persist session state
        session.context.storage_state(
            path=f"data/sessions/{topic}.json"
        )

        return response
```

## Data Flow

### Request Flow

```
User Request (Generate BTN vs BB tree)
    ↓
Main Orchestrator
    ↓
┌───────────────┴───────────────┐
│                               │
Question Sub-Agent          Browser Sub-Agent
    ↓                           ↓
Generate Questions          Session Manager
    ↓                           ↓
    └──────────→ Playwright Controller
                    ↓
                State Observer (A11y Tree)
                    ↓
                Action Executor (Type/Click)
                    ↓
                ChatGPT Response
                    ↓
                Conversation Store
                    ↓
                Document Sub-Agent
                    ↓
                Tree Manager
                    ↓
                Node Builder → File System
                    ↓
                README.md (Decision Node)
```

### State Management

```
┌─────────────────────────────────────────┐
│         Orchestrator State              │
│  - Current task                         │
│  - Sub-agent results                    │
│  - Global progress                      │
└────────────┬────────────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼────────┐  ┌────▼──────────┐
│ Sub-Agent  │  │  Sub-Agent    │
│ State      │  │  State        │
│ (Isolated) │  │  (Isolated)   │
└───┬────────┘  └────┬──────────┘
    │                │
    └────────┬───────┘
             ↓
    ┌────────────────┐
    │ Shared Memory  │
    │ - Conversations│
    │ - Sessions     │
    │ - Facts        │
    └────────────────┘
```

### Key Data Flows

1. **Question Generation Flow:** Orchestrator → Question Agent → ChatGPT (via Browser) → Response Parser → Memory Store
2. **Document Generation Flow:** Memory Store → Document Agent → Tree Manager → Node Builder → File System
3. **Session Management Flow:** Topic Request → Session Manager → Browser Context (isolated) → Storage State Persistence
4. **Context Retrieval Flow:** New Message → Memory Bank Query → Relevant Facts → Context Injection → ChatGPT Prompt

## Scaling Considerations

| Scale | Architecture Adjustments |
|-------|--------------------------|
| **Single scenario (MVP)** | Monolithic Python script, single browser instance, file-based storage. Simple and fast to build. |
| **Multiple scenarios (10-50)** | Add job queue (Redis/BullMQ), separate worker processes for browser automation, database for session management. Prevents memory leaks. |
| **Production scale (100+ concurrent)** | Horizontal scaling of worker pool, distributed session storage, load balancing across browser instances, monitoring and auto-recovery. |

### Scaling Priorities

1. **First bottleneck: Browser memory leaks**
   - **What breaks:** Long-running browser instances accumulate memory, eventually crash
   - **How to fix:** Implement fresh browser context per job, strict lifecycle management (launch → execute → close), container-based isolation with memory limits

2. **Second bottleneck: Context window overflow**
   - **What breaks:** Long conversations exceed token limits, responses degrade
   - **How to fix:** Memory-first architecture with selective context retrieval, conversation summarization, multi-session strategy to partition context by topic

3. **Third bottleneck: Sequential processing**
   - **What breaks:** Generating large decision trees takes hours when done sequentially
   - **How to fix:** Parallel sub-agent execution for independent branches, job queue with worker pool, async/await patterns throughout

## Anti-Patterns

### Anti-Pattern 1: Single Monolithic Agent

**What people do:** Use one agent to handle orchestration, question generation, browser control, and document generation.

**Why it's wrong:** Context window fills rapidly with mixed concerns. Agent loses focus, makes mistakes, and eventually hits token limits. Debugging becomes impossible.

**Do this instead:** Orchestrator-subagent pattern with clear delegation boundaries. Each agent has single responsibility and isolated context.

### Anti-Pattern 2: Token-Only Context Management

**What people do:** Rely entirely on conversation history in token context, no external memory.

**Why it's wrong:** Multi-session projects quickly exceed context windows. Every new session starts from scratch. Costs scale linearly with conversation length.

**Do this instead:** Memory-first architecture. Store facts, preferences, and summaries in persistent storage. Retrieve only relevant context for each interaction.

### Anti-Pattern 3: Blind Action Sequences

**What people do:** Execute fixed sequences of browser actions without observing state (e.g., "click button, wait 2 seconds, type text").

**Why it's wrong:** Brittle to page changes, timing issues, dynamic content. Fails silently when page structure changes.

**Do this instead:** Observe-Decide-Act loop. Use accessibility tree to observe state, decide action based on current state, verify state change after action.

### Anti-Pattern 4: Shared Browser Context Across Sessions

**What people do:** Reuse same browser context for multiple ChatGPT conversations to "save resources".

**Why it's wrong:** Context contamination between topics. ChatGPT's memory mixes conversations. Session state leaks between unrelated tasks.

**Do this instead:** Isolated browser contexts per session/topic. Persist storage state to files. Clean lifecycle: create → use → persist → destroy.

### Anti-Pattern 5: Flat Document Structure

**What people do:** Generate all content as flat markdown files without hierarchy or relationships.

**Why it's wrong:** Loses decision tree structure. No way to navigate parent-child relationships. Difficult to maintain consistency across related nodes.

**Do this instead:** Hierarchical tree structure with directories and README.md files. Maintain parent-child metadata. Implement bidirectional sync for consistency.

### Anti-Pattern 6: Synchronous Browser Operations

**What people do:** Block main thread waiting for browser operations to complete.

**Why it's wrong:** Prevents parallel execution. Wastes resources during network/rendering delays. Limits scalability.

**Do this instead:** Async/await patterns throughout. Job queue for background processing. Worker pool for parallel browser instances.

## Integration Points

### External Services

| Service | Integration Pattern | Notes |
|---------|---------------------|-------|
| **ChatGPT Web** | Browser automation via Playwright | Requires manual login (user handles auth), session persistence via storage state files |
| **Playwright** | Direct API integration | Headless mode for production, headed mode for debugging. Use accessibility tree for state observation. |
| **File System** | Direct I/O for tree documents | Hierarchical directory structure mirrors decision tree. Each node = directory + README.md |
| **Redis/BullMQ** | Job queue for async tasks | Optional for scaling. Decouples API from browser workers. Enables retry logic. |
| **SQLite/PostgreSQL** | Session and memory storage | SQLite for MVP, PostgreSQL for production scale. Stores conversation history, session metadata, persistent facts. |

### Internal Boundaries

| Boundary | Communication | Notes |
|----------|---------------|-------|
| **Orchestrator ↔ Sub-Agents** | Function calls with structured data | Pass task specification + context, receive results + metadata. Isolated memory spaces. |
| **Sub-Agent ↔ Browser Controller** | API calls (async) | Sub-agent requests actions, browser controller executes and returns state. Observe-Decide-Act pattern. |
| **Browser Controller ↔ Session Manager** | Context lifecycle management | Session manager provides isolated browser contexts, controller executes within context. |
| **Memory Layer ↔ All Components** | Read/write via repository pattern | All components access memory through consistent interface. Enables swapping storage backends. |
| **Document Generator ↔ File System** | Direct I/O with atomic writes | Use temp files + rename for atomic updates. Prevents partial writes during crashes. |

## Build Order Implications

Based on component dependencies, recommended build order:

### Phase 1: Foundation (Week 1)
1. **Browser Controller** - Core Playwright integration, basic navigation
2. **Session Manager** - Single session management, storage state persistence
3. **State Observer** - Accessibility tree parsing, element detection

**Why first:** All other components depend on browser automation working reliably.

### Phase 2: Orchestration (Week 2)
4. **Main Orchestrator** - Task decomposition, basic delegation
5. **Question Sub-Agent** - Generate poker questions, parse responses
6. **Memory Store** - Conversation history, basic persistence

**Why second:** Enables end-to-end flow for single scenario without document generation.

### Phase 3: Document Generation (Week 3)
7. **Tree Manager** - Directory structure, node creation
8. **Node Builder** - README.md generation from templates
9. **Document Sub-Agent** - Integrate tree generation with orchestrator

**Why third:** Can validate orchestration and browser automation before adding document complexity.

### Phase 4: Scaling (Week 4+)
10. **Multi-Session Manager** - Topic-based session isolation
11. **Memory Bank** - Persistent facts, retrieval logic
12. **Job Queue** - Async processing, worker pool (optional)

**Why last:** Optimization and scaling features. Build after core functionality validated.

## Sources

- [Managing context windows in AI isn't magic. It's architecture.](https://www.f5.com/company/blog/managing-context-windows-in-ai-isnt-magic-its-architecture) - Context management patterns
- [Playwright for Browser Automation in AI Agents](https://bytetunnels.com/posts/playwright-for-browser-automation-in-ai-agents/) - Observe-Decide-Act loop, accessibility tree usage
- [Architecting Scalable Browser Automation Jobs](https://www.technetexperts.com/scalable-browser-automation-queue-architecture/) - Job queuing, process isolation, session management
- [Claude Subagents: The Complete Guide](https://www.cursor-ide.com/blog/claude-subagents) - Orchestrator-subagent delegation patterns
- [Memory-First Conversational Architecture](https://community.openai.com/t/memory-first-conversational-architecture-as-an-alternative-to-long-context-windows/1375640) - Persistent memory patterns
- [AI-Assisted Hierarchical Planning and Writing](https://arxiv.org/html/2601.12740v1) - Tree document generation, bidirectional sync
- [Enterprise Chatbots: The 2026 Guide](https://www.webfuse.com/blog/enterprise-chatbots-the-2026-guide-to-automation-at-scale) - Multi-session management
- [Conversational AI Orchestration](https://onereach.ai/blog/why-ai-orchestration-is-crucial-for-conversational-ai-success/) - Multi-agent coordination

---
*Architecture research for: Browser Automation + AI Chat Control + Document Generation*
*Researched: 2026-03-15*
