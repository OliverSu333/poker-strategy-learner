# Stack Research

**Domain:** Browser Automation + AI Chat Automation + Markdown Documentation Generation
**Researched:** 2026-03-15
**Confidence:** HIGH

## Recommended Stack

### Core Technologies

| Technology | Version | Purpose | Why Recommended |
|------------|---------|---------|-----------------|
| **Node.js** | 22.x LTS | Runtime environment | LTS with native TypeScript support (22.6.0+), stable until 2027. [Node.js 22.18.0 LTS](https://nodejs.org/en/blog/release/v22.18.0) provides type stripping without transpilation. |
| **TypeScript** | ^5.7.0 | Type safety | Latest stable with improved type inference and performance. Native execution in Node.js 22.6.0+ eliminates build step for development. [Angular/Node/TS compatibility](https://marmo.dev/angular-typescript-node) confirms 5.7-5.8 range is current. |
| **Playwright** | ^1.49.0 | Browser automation | Industry standard for cross-browser automation. [Version 1.49-1.52](https://gist.github.com/siddharth-7634/7fe73621f22dc814c9b3cf3b94184105) includes persistent context, storageState for session management, and new accessibility testing features. Microsoft-backed with active development. |
| **markdown-it** | ^14.1.0 | Markdown generation | [CommonMark compliant](https://npm-compare.com/markdown-it,marked) with extensive plugin ecosystem. More extensible than marked.js for complex documentation needs. Supports tables, footnotes, custom syntax via plugins. |

### Supporting Libraries

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| **dotenv-safe** | ^9.1.0 | Environment config | [Validates required env vars](https://npm-compare.com/config,dotenv,dotenv-safe,env-cmd) against .env.example. Prevents runtime errors from missing configuration. Use over plain dotenv for safety. |
| **zod** | ^3.23.0 | Runtime validation | Type-safe schema validation for ChatGPT responses, user input, and configuration. Integrates seamlessly with TypeScript. |
| **winston** | ^3.15.0 | Structured logging | Production-grade logging with multiple transports. Better than console.log for tracking automation flows and debugging ChatGPT interactions. |
| **markdown-it-attrs** | ^4.2.0 | Markdown extensions | Add custom attributes to markdown elements (classes, IDs). Useful for styling decision tree nodes. |
| **markdown-it-anchor** | ^9.2.0 | Markdown extensions | Auto-generate heading anchors for navigation within large decision tree documents. |
| **@types/node** | ^22.10.0 | TypeScript types | Type definitions for Node.js APIs. Match major version with Node.js runtime. |
| **@types/markdown-it** | ^14.1.0 | TypeScript types | Type definitions for markdown-it. Essential for type-safe markdown generation. |

### Development Tools

| Tool | Purpose | Notes |
|------|---------|-------|
| **tsx** | TypeScript execution | [Modern TS runner](https://poschuler.com/blog/pragmatic-nodejs-api-setup-nodejs-express-typescript-project) with hot-reload. Replaces ts-node. Use for development: `tsx watch src/main.ts` |
| **vitest** | Unit testing | [10-20x faster than Jest](https://generalistprogrammer.com/comparisons/vitest-vs-jest) with native ESM and TypeScript support. Modern choice for 2025. |
| **@playwright/test** | E2E testing | Built-in test runner for Playwright. Includes trace viewer, auto-waiting, and parallel execution. |
| **eslint** | Code linting | Standard linter with TypeScript support via @typescript-eslint. |
| **prettier** | Code formatting | Opinionated formatter. Integrates with ESLint via eslint-config-prettier. |

## Installation

```bash
# Core dependencies
npm install playwright markdown-it dotenv-safe zod winston

# Markdown plugins
npm install markdown-it-attrs markdown-it-anchor

# Development dependencies
npm install -D typescript @types/node @types/markdown-it tsx vitest @playwright/test eslint prettier @typescript-eslint/parser @typescript-eslint/eslint-plugin eslint-config-prettier

# Install Playwright browsers
npx playwright install chromium
```

## Alternatives Considered

| Recommended | Alternative | When to Use Alternative |
|-------------|-------------|-------------------------|
| **markdown-it** | marked.js | Use marked.js if you need maximum parsing speed and don't need plugins. [Marked is faster](https://npm-compare.com/markdown-it,marked,remark,showdown) but less extensible. |
| **Node.js 22 LTS** | Node.js 20 LTS | Use Node.js 20 if you need maximum stability (supported until 2026-04-30). Node.js 22 is newer LTS (until 2027-04-30). |
| **vitest** | jest | Use Jest if you have existing Jest infrastructure or need specific Jest plugins. [Vitest wins for modern projects](https://betterstack.com/community/guides/scaling-nodejs/vitest-vs-jest/) with Vite/ESM. |
| **winston** | pino | Use pino if you need absolute maximum logging performance. Winston has better ecosystem and easier configuration. |
| **dotenv-safe** | Native Node.js .env | Node.js 20.6.0+ has [native .env support](https://infisical.com/blog/stop-using-dotenv-in-nodejs-v20.6.0+), but lacks validation. Use dotenv-safe for safety checks. |

## What NOT to Use

| Avoid | Why | Use Instead |
|-------|-----|-------------|
| **fs-extra** | [Modern Node.js fs/promises](https://e18e.dev/docs/replacements/fs-extra) covers most use cases. Adds unnecessary dependency. | Native `fs/promises` API |
| **ts-node** | Slower than tsx, doesn't support latest TypeScript features well. | **tsx** for development |
| **puppeteer** | Playwright has better API, cross-browser support, and auto-waiting. Puppeteer is Chrome-only by default. | **Playwright** |
| **showdown** | Outdated markdown parser. Not CommonMark compliant. | **markdown-it** or **marked** |
| **dotenv** (alone) | No validation of required variables. Can cause runtime errors. | **dotenv-safe** |

## Stack Patterns by Variant

**If building for production deployment:**
- Add **helmet** for security headers
- Add **rate-limiter-flexible** to prevent ChatGPT API abuse
- Use **pm2** for process management
- Consider **pino** over winston for performance

**If ChatGPT requires authentication:**
- Use Playwright's [persistent context](https://www.browserstack.com/guide/playwright-persistent-context) with `userDataDir`
- Save authentication state with [storageState](https://www.browserstack.com/guide/playwright-storage-state)
- Implement session refresh logic to handle expired tokens

**If generating large documentation trees:**
- Add **markdown-it-table-of-contents** plugin
- Consider **gray-matter** for frontmatter in markdown files
- Use **fast-glob** for efficient file system traversal

**If real-time user interaction needed:**
- Add **socket.io** for WebSocket communication
- Use **express** for HTTP server
- Consider **react** or **vue** for UI (out of scope for Phase 1)

## Version Compatibility

| Package A | Compatible With | Notes |
|-----------|-----------------|-------|
| Node.js 22.x | TypeScript 5.5-5.8 | [Compatibility matrix](https://marmo.dev/angular-typescript-node) confirms range. Native TS support in 22.6.0+. |
| Playwright 1.49+ | Node.js 18+ | Requires Node.js 18 minimum. Works with 20.x and 22.x. |
| markdown-it 14.x | @types/markdown-it 14.x | Major versions must match for type safety. |
| vitest 2.x | Node.js 18+ | Requires Node.js 18+. Full ESM support. |
| tsx 4.x | TypeScript 5.x | Compatible with all TypeScript 5.x versions. |

## Architecture Recommendations

### Project Structure
```
poker/
├── src/
│   ├── automation/          # Playwright browser automation
│   │   ├── browser.ts       # Browser lifecycle management
│   │   ├── chatgpt.ts       # ChatGPT interaction logic
│   │   └── session.ts       # Session persistence
│   ├── generator/           # Question generation
│   │   ├── preflop.ts
│   │   ├── flop.ts
│   │   ├── turn.ts
│   │   └── river.ts
│   ├── markdown/            # Markdown generation
│   │   ├── writer.ts        # Markdown-it wrapper
│   │   ├── templates.ts     # Document templates
│   │   └── tree.ts          # Decision tree structure
│   ├── orchestrator/        # Main coordination logic
│   │   └── workflow.ts
│   └── main.ts              # Entry point
├── tests/
│   ├── unit/
│   └── e2e/
├── output/                  # Generated decision trees
├── .env.example             # Required environment variables
├── .env                     # Actual secrets (gitignored)
├── tsconfig.json
├── vitest.config.ts
└── package.json
```

### Session Management Pattern
```typescript
// Use Playwright persistent context for ChatGPT sessions
const context = await browser.launchPersistentContext('./user-data', {
  headless: false,  // Allow manual login first time
  viewport: { width: 1280, height: 720 }
});

// Save authentication state after manual login
await context.storageState({ path: './auth.json' });

// Reuse in future sessions
const context = await browser.newContext({
  storageState: './auth.json'
});
```

### Markdown Generation Pattern
```typescript
import MarkdownIt from 'markdown-it';
import attrs from 'markdown-it-attrs';
import anchor from 'markdown-it-anchor';

const md = new MarkdownIt()
  .use(attrs)
  .use(anchor);

// Generate structured decision tree
const content = md.render(`
# BTN vs BB Open Pot

## Preflop Ranges
- BTN: Top 40% (AA-22, AKo-A2o, KQo-K9o, ...)
- BB: Defend 45% (AA-22, AKo-A5o, ...)

## Flop: Dry Low (K72r)
...
`);
```

## Sources

- [Playwright Best Practices 2026](https://browserstack.wpengine.com/guide/playwright-best-practices) — Browser automation patterns
- [Playwright Persistent Context](https://www.browserstack.com/guide/playwright-persistent-context) — Session management
- [Playwright storageState](https://www.browserstack.com/guide/playwright-storage-state) — Authentication persistence
- [Playwright Releases 1.49-1.52](https://gist.github.com/siddharth-7634/7fe73621f22dc814c9b3cf3b94184105) — Version features
- [marked vs markdown-it comparison](https://npm-compare.com/markdown-it,marked) — Markdown library comparison
- [Vitest vs Jest 2025](https://generalistprogrammer.com/comparisons/vitest-vs-jest) — Testing framework comparison
- [Node.js 22.18.0 LTS](https://nodejs.org/en/blog/release/v22.18.0) — Native TypeScript support
- [TypeScript/Node compatibility](https://marmo.dev/angular-typescript-node) — Version matrix
- [fs-extra replacements](https://e18e.dev/docs/replacements/fs-extra) — Native fs/promises usage
- [dotenv-safe comparison](https://npm-compare.com/config,dotenv,dotenv-safe,env-cmd) — Environment validation
- [Node.js native .env support](https://infisical.com/blog/stop-using-dotenv-in-nodejs-v20.6.0+) — Built-in features

---
*Stack research for: Browser Automation + AI Chat + Markdown Generation*
*Researched: 2026-03-15*
*Confidence: HIGH - All versions verified from 2025-2026 sources*
