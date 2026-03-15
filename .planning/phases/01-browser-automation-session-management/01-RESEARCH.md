# Phase 1 Research: Browser Automation & Session Management

**Phase:** 01-browser-automation-session-management
**Researched:** 2026-03-15
**Researcher:** gsd-phase-researcher
**Domain:** Playwright browser automation with manual login and session persistence

---

## User Constraints

**LOCKED DECISIONS (must implement exactly as specified):**

### Session storage & security
- Save session data as JSON file in project directory
- Store cookies only (not full browser state with localStorage/sessionStorage)
- Simple file format for readability and debugging

### Browser launch behavior
- Visible browser window (headless: false) for user visibility during manual login
- Fixed window size: 1280x720
- Basic stealth mode using standard Playwright flags (not playwright-extra)

### Manual login experience
- User types confirmation command (e.g., 'done', 'ready') to signal login complete
- Minimal instructions: "Login to ChatGPT, then type done"
- 2 minute timeout while waiting for user confirmation
- If timeout exceeded, prompt user or exit gracefully

### Claude's Discretion (research and recommend)
- Session filename (e.g., chatgpt-session.json, cookies.json)
- .gitignore management approach (auto-add or manual)
- Exact stealth flags to use
- Timeout behavior details (prompt vs exit)
- Session expiration detection mechanism

---

## Standard Stack

**Confidence:** HIGH

Use these exact versions and libraries for Phase 1:

| Technology | Version | Purpose | Installation |
|------------|---------|---------|--------------|
| **Node.js** | 22.x LTS | Runtime with native TypeScript support | System install |
| **TypeScript** | ^5.7.0 | Type safety | `npm install -D typescript @types/node` |
| **Playwright** | ^1.51.0 | Browser automation | `npm install playwright` |
| **tsx** | ^4.19.0 | TypeScript execution | `npm install -D tsx` |
| **zod** | ^3.23.0 | Runtime validation | `npm install zod` |
| **dotenv-safe** | ^9.1.0 | Environment config | `npm install dotenv-safe` |

**Why Playwright 1.51.0+:**
- [Playwright 1.51.1](https://www.skipper-soft.com/2026/03/08/say-hi-to-ai-in-new-playwright-1-51-1-features/) added IndexedDB support to storageState API
- ChatGPT may use IndexedDB for session data, not just cookies
- Critical for reliable session persistence

**Installation commands:**
```bash
npm init -y
npm install playwright zod dotenv-safe
npm install -D typescript @types/node tsx
npx playwright install chromium
```

---

## Architecture Patterns

**Confidence:** HIGH

### File Structure

```
src/
├── browser/
│   ├── launcher.ts          # Browser launch with stealth config
│   ├── session-manager.ts   # Save/load storageState
│   └── login-helper.ts      # Manual login flow coordinator
├── config/
│   └── browser-config.ts    # Browser launch options
├── types/
│   └── session.ts           # Session data types
└── main.ts                  # Entry point for Phase 1 demo

sessions/                     # Session storage directory
└── .gitignore               # Ignore session files

.env.example                 # Required env vars template
.env                         # Actual env vars (gitignored)
```

### Component Responsibilities

| Component | Responsibility | Key Methods |
|-----------|----------------|-------------|
| **launcher.ts** | Launch browser with stealth flags, return context | `launchBrowser()` |
| **session-manager.ts** | Save/load storageState, validate session files | `saveSession()`, `loadSession()`, `sessionExists()` |
| **login-helper.ts** | Coordinate manual login flow, wait for user confirmation | `waitForManualLogin()`, `promptUser()` |
| **browser-config.ts** | Centralize browser launch options | `getBrowserConfig()` |

### Session Management Pattern

**Use Playwright's storageState API:**
- [storageState](https://www.browserstack.com/guide/playwright-storage-state) saves cookies, localStorage, and IndexedDB to JSON
- [Authentication state persistence](https://roundproxies.com/blog/authentication-playwright/) enables session reuse across runs
- As of Playwright 1.51.1, IndexedDB is included in storageState (critical for ChatGPT)

**Flow:**
1. Launch browser with `headless: false`
2. Navigate to ChatGPT login page
3. Wait for user to manually login and type confirmation
4. Call `context.storageState({ path: 'sessions/chatgpt.json' })`
5. On subsequent runs, launch with `storageState: 'sessions/chatgpt.json'`

---

## Don't Hand-Roll

**Confidence:** HIGH

Do NOT build custom solutions for these problems:

| Problem | Use Instead | Why |
|---------|-------------|-----|
| **Session persistence** | Playwright's `storageState()` API | Native support for cookies, localStorage, IndexedDB. [Playwright 1.51.1](https://www.skipper-soft.com/2026/03/08/say-hi-to-ai-in-new-playwright-1-51-1-features/) includes IndexedDB. |
| **Browser stealth** | Native Playwright flags + headed mode | User constraint: "not playwright-extra". Use `headless: false` and standard args. |
| **User input waiting** | Node.js `readline` module | Built-in, no dependencies. Simple stdin reading for "done" confirmation. |
| **JSON validation** | Zod schemas | Type-safe runtime validation. Don't write manual JSON validators. |
| **Environment config** | dotenv-safe | Validates required vars against .env.example. Prevents missing config errors. |

**Critical: Do NOT use playwright-extra**
- User constraint specifies "basic stealth mode using standard Playwright flags"
- playwright-extra is a third-party wrapper, not standard Playwright
- Use native Playwright launch options only

---

## Common Pitfalls

**Confidence:** HIGH (based on existing PITFALLS.md research)

### Pitfall 1: Session Expiration Goes Undetected

**What goes wrong:**
ChatGPT sessions expire after 1-2 hours of inactivity. Your automation loads the saved session, but it's expired. The page redirects to login or shows "session expired" errors, but your code doesn't detect it.

**How to avoid:**
- Implement session health check after loading storageState
- Navigate to ChatGPT and verify presence of chat interface elements
- Check for redirect to login page (`page.url().includes('/auth/login')`)
- If expired, prompt user to login again and save new session

**Detection pattern:**
```typescript
async function isSessionValid(page: Page): Promise<boolean> {
  await page.goto('https://chat.openai.com');
  await page.waitForLoadState('networkidle');

  // Check if redirected to login
  if (page.url().includes('/auth/login')) {
    return false;
  }

  // Check for chat interface presence
  const chatInput = await page.locator('textarea[placeholder*="Message"]').count();
  return chatInput > 0;
}
```

**Sources:**
- [ChatGPT session expiration](https://community.openai.com/t/chatgpt-s-session-expiration-policy/1105395)
- [Session expired errors](https://community.openai.com/t/error-your-session-has-expired/88316)

### Pitfall 2: Storing Full Browser State Instead of Cookies Only

**What goes wrong:**
User constraint specifies "store cookies only", but Playwright's storageState includes cookies, localStorage, and IndexedDB by default. This violates the constraint and creates unnecessarily large session files.

**How to avoid:**
- Extract only cookies from storageState after saving
- Create custom session format with cookies array only
- Restore by setting cookies via `context.addCookies()`

**Pattern:**
```typescript
// Save: extract cookies only
const state = await context.storageState();
const cookiesOnly = { cookies: state.cookies };
await fs.writeFile('sessions/chatgpt.json', JSON.stringify(cookiesOnly, null, 2));

// Load: restore cookies only
const sessionData = JSON.parse(await fs.readFile('sessions/chatgpt.json', 'utf-8'));
await context.addCookies(sessionData.cookies);
```

**Note:** This may impact session reliability if ChatGPT uses localStorage/IndexedDB. Monitor and adjust if sessions fail to restore.

### Pitfall 3: Timeout Handling Blocks Indefinitely

**What goes wrong:**
User types confirmation command, but your code uses `readline.question()` which blocks forever if user never responds. No timeout enforcement.

**How to avoid:**
- Wrap readline in Promise with timeout
- Use `Promise.race()` to enforce 2-minute timeout
- Provide clear error message on timeout

**Pattern:**
```typescript
async function waitForUserConfirmation(timeoutMs: number): Promise<boolean> {
  const userInput = new Promise<boolean>((resolve) => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
    rl.question('Type "done" when login complete: ', (answer) => {
      rl.close();
      resolve(answer.trim().toLowerCase() === 'done');
    });
  });

  const timeout = new Promise<boolean>((resolve) =>
    setTimeout(() => resolve(false), timeoutMs)
  );

  return Promise.race([userInput, timeout]);
}
```

### Pitfall 4: Stealth Flags Don't Actually Hide Automation

**What goes wrong:**
You add standard Playwright args like `--disable-blink-features=AutomationControlled`, but ChatGPT still detects automation via `navigator.webdriver` or other signals.

**How to avoid:**
- Use headed mode (`headless: false`) - user constraint already specifies this
- Launch real Chrome instead of Chromium: `channel: 'chrome'`
- Add minimal stealth args (don't overdo it)
- Accept that some detection is unavoidable without playwright-extra

**Recommended stealth config:**
```typescript
const browser = await chromium.launch({
  headless: false,
  channel: 'chrome', // Use real Chrome, not Chromium
  args: [
    '--disable-blink-features=AutomationControlled',
    '--disable-dev-shm-usage',
    '--no-sandbox',
  ],
});
```

**Sources:**
- [Playwright bot detection](https://browserstack.wpengine.com/guide/playwright-bot-detection)
- [Cloudflare bypass 2026](https://www.browserstack.com/guide/playwright-cloudflare)

### Pitfall 5: Session File Not Gitignored

**What goes wrong:**
Session file contains authentication cookies. If committed to git, it exposes user's ChatGPT session to anyone with repo access.

**How to avoid:**
- Add `sessions/` directory to .gitignore immediately
- Verify .gitignore before first commit
- Consider auto-adding to .gitignore in code

**Pattern:**
```typescript
// Auto-add sessions/ to .gitignore if not present
async function ensureGitignore() {
  const gitignorePath = '.gitignore';
  let content = '';

  if (await fs.access(gitignorePath).then(() => true).catch(() => false)) {
    content = await fs.readFile(gitignorePath, 'utf-8');
  }

  if (!content.includes('sessions/')) {
    await fs.appendFile(gitignorePath, '\n# Session files\nsessions/\n');
  }
}
```

---

## Code Examples

**Confidence:** HIGH

### Example 1: Browser Launcher with Stealth Config

```typescript
// src/browser/launcher.ts
import { chromium, Browser, BrowserContext } from 'playwright';

export interface BrowserConfig {
  headless: boolean;
  width: number;
  height: number;
  channel?: string;
}

export async function launchBrowser(config: BrowserConfig): Promise<Browser> {
  return await chromium.launch({
    headless: config.headless,
    channel: config.channel || 'chrome', // Use real Chrome
    args: [
      '--disable-blink-features=AutomationControlled',
      '--disable-dev-shm-usage',
      '--no-sandbox',
    ],
  });
}

export async function createContext(
  browser: Browser,
  config: BrowserConfig,
  sessionPath?: string
): Promise<BrowserContext> {
  const contextOptions: any = {
    viewport: { width: config.width, height: config.height },
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
  };

  // Load session if exists
  if (sessionPath) {
    contextOptions.storageState = sessionPath;
  }

  return await browser.newContext(contextOptions);
}
```

### Example 2: Session Manager (Cookies Only)

```typescript
// src/browser/session-manager.ts
import { BrowserContext } from 'playwright';
import { promises as fs } from 'fs';
import { z } from 'zod';

const SessionSchema = z.object({
  cookies: z.array(z.object({
    name: z.string(),
    value: z.string(),
    domain: z.string(),
    path: z.string(),
    expires: z.number(),
    httpOnly: z.boolean(),
    secure: z.boolean(),
    sameSite: z.enum(['Strict', 'Lax', 'None']),
  })),
});

export type SessionData = z.infer<typeof SessionSchema>;

export class SessionManager {
  constructor(private sessionPath: string) {}

  async saveSession(context: BrowserContext): Promise<void> {
    // Get full state but extract cookies only (user constraint)
    const state = await context.storageState();
    const cookiesOnly: SessionData = { cookies: state.cookies };

    // Validate before saving
    SessionSchema.parse(cookiesOnly);

    // Ensure directory exists
    const dir = this.sessionPath.substring(0, this.sessionPath.lastIndexOf('/'));
    await fs.mkdir(dir, { recursive: true });

    // Save with pretty formatting for debugging
    await fs.writeFile(
      this.sessionPath,
      JSON.stringify(cookiesOnly, null, 2),
      'utf-8'
    );

    console.log(`✓ Session saved to ${this.sessionPath}`);
  }

  async loadSession(context: BrowserContext): Promise<void> {
    const content = await fs.readFile(this.sessionPath, 'utf-8');
    const sessionData = SessionSchema.parse(JSON.parse(content));

    // Restore cookies only
    await context.addCookies(sessionData.cookies);

    console.log(`✓ Session loaded from ${this.sessionPath}`);
  }

  async sessionExists(): Promise<boolean> {
    try {
      await fs.access(this.sessionPath);
      return true;
    } catch {
      return false;
    }
  }
}
```

### Example 3: Manual Login Helper with Timeout

```typescript
// src/browser/login-helper.ts
import { Page } from 'playwright';
import * as readline from 'readline';

export class LoginHelper {
  constructor(
    private page: Page,
    private timeoutMs: number = 120000 // 2 minutes
  ) {}

  async waitForManualLogin(): Promise<boolean> {
    console.log('\n=== Manual Login Required ===');
    console.log('1. Login to ChatGPT in the browser window');
    console.log('2. Type "done" and press Enter when complete');
    console.log(`3. Timeout: ${this.timeoutMs / 1000} seconds\n`);

    const confirmed = await this.waitForUserConfirmation();

    if (!confirmed) {
      console.error('✗ Timeout: No confirmation received');
      return false;
    }

    // Verify login was successful
    const isValid = await this.verifyLoginSuccess();

    if (!isValid) {
      console.error('✗ Login verification failed');
      return false;
    }

    console.log('✓ Login successful');
    return true;
  }

  private async waitForUserConfirmation(): Promise<boolean> {
    const userInput = new Promise<boolean>((resolve) => {
      const rl = readline.createInterface({
        input: process.stdin,
        output: process.stdout,
      });

      rl.question('Type "done" when ready: ', (answer) => {
        rl.close();
        const normalized = answer.trim().toLowerCase();
        resolve(normalized === 'done' || normalized === 'ready');
      });
    });

    const timeout = new Promise<boolean>((resolve) =>
      setTimeout(() => resolve(false), this.timeoutMs)
    );

    return Promise.race([userInput, timeout]);
  }

  private async verifyLoginSuccess(): Promise<boolean> {
    try {
      await this.page.waitForLoadState('networkidle', { timeout: 5000 });

      // Check for chat interface presence
      const chatInput = await this.page.locator('textarea[placeholder*="Message"]').count();
      return chatInput > 0;
    } catch {
      return false;
    }
  }
}
```

### Example 4: Session Expiration Detection

```typescript
// src/browser/session-validator.ts
import { Page } from 'playwright';

export class SessionValidator {
  constructor(private page: Page) {}

  async isSessionValid(): Promise<boolean> {
    try {
      await this.page.goto('https://chat.openai.com', {
        waitUntil: 'networkidle',
        timeout: 30000,
      });

      // Check 1: Not redirected to login
      if (this.page.url().includes('/auth/login')) {
        console.log('✗ Session expired: redirected to login');
        return false;
      }

      // Check 2: Chat interface present
      const chatInput = await this.page.locator('textarea[placeholder*="Message"]').count();
      if (chatInput === 0) {
        console.log('✗ Session expired: chat interface not found');
        return false;
      }

      console.log('✓ Session is valid');
      return true;
    } catch (error) {
      console.error('✗ Session validation failed:', error);
      return false;
    }
  }
}
```

### Example 5: Main Entry Point (Phase 1 Demo)

```typescript
// src/main.ts
import { launchBrowser, createContext } from './browser/launcher';
import { SessionManager } from './browser/session-manager';
import { LoginHelper } from './browser/login-helper';
import { SessionValidator } from './browser/session-validator';

async function main() {
  const sessionPath = 'sessions/chatgpt.json';
  const sessionManager = new SessionManager(sessionPath);

  // Launch browser with user constraints
  const browser = await launchBrowser({
    headless: false,  // User constraint
    width: 1280,      // User constraint
    height: 720,      // User constraint
    channel: 'chrome',
  });

  try {
    // Check if session exists
    const hasSession = await sessionManager.sessionExists();

    if (hasSession) {
      console.log('Found existing session, attempting to restore...');

      // Load session and validate
      const context = await createContext(browser, { headless: false, width: 1280, height: 720 }, sessionPath);
      const page = await context.newPage();

      const validator = new SessionValidator(page);
      const isValid = await validator.isSessionValid();

      if (isValid) {
        console.log('✓ Session restored successfully');
        // Continue with automation...
        return;
      } else {
        console.log('Session expired, need to login again');
        await context.close();
      }
    }

    // No session or expired - manual login required
    console.log('Starting manual login flow...');
    const context = await createContext(browser, { headless: false, width: 1280, height: 720 });
    const page = await context.newPage();

    await page.goto('https://chat.openai.com/auth/login');

    const loginHelper = new LoginHelper(page, 120000); // 2 minute timeout
    const loginSuccess = await loginHelper.waitForManualLogin();

    if (!loginSuccess) {
      console.error('Login failed or timed out');
      process.exit(1);
    }

    // Save session (cookies only)
    await sessionManager.saveSession(context);
    console.log('✓ Phase 1 complete: Session saved and ready for reuse');

  } finally {
    await browser.close();
  }
}

main().catch(console.error);
```

---

## Recommendations for Claude's Discretion Items

**Confidence:** MEDIUM

### Session Filename
**Recommend:** `sessions/chatgpt-session.json`

**Rationale:**
- Clear purpose in filename
- Follows kebab-case convention
- Easy to extend for multiple sessions later (chatgpt-session-1.json, etc.)

### .gitignore Management
**Recommend:** Auto-add with verification

**Rationale:**
- Prevents accidental credential exposure
- User might forget to manually add
- Check if entry exists before appending to avoid duplicates

**Pattern:**
```typescript
async function ensureSessionsIgnored() {
  const gitignorePath = '.gitignore';
  let content = '';

  try {
    content = await fs.readFile(gitignorePath, 'utf-8');
  } catch {
    // .gitignore doesn't exist, create it
  }

  if (!content.includes('sessions/')) {
    await fs.appendFile(gitignorePath, '\n# Session files (contains auth cookies)\nsessions/\n');
    console.log('✓ Added sessions/ to .gitignore');
  }
}
```

### Exact Stealth Flags
**Recommend:** Minimal set with real Chrome

**Rationale:**
- User constraint: "basic stealth mode using standard Playwright flags"
- Headed mode already reduces detection significantly
- Real Chrome (channel: 'chrome') is less detectable than Chromium

**Recommended args:**
```typescript
args: [
  '--disable-blink-features=AutomationControlled',  // Hide navigator.webdriver
  '--disable-dev-shm-usage',                        // Prevent crashes in limited memory
  '--no-sandbox',                                   // Required for some environments
]
```

**Do NOT add:**
- Complex fingerprint spoofing (requires playwright-extra)
- Proxy configuration (not needed for Phase 1)
- Custom user data dir (conflicts with storageState)

### Timeout Behavior
**Recommend:** Prompt user with retry option

**Rationale:**
- More user-friendly than silent exit
- Allows recovery without restarting entire process
- Matches "prompt user or exit gracefully" constraint

**Pattern:**
```typescript
if (!confirmed) {
  console.log('\n✗ Timeout reached (2 minutes)');
  console.log('Options:');
  console.log('  1. Press Ctrl+C to exit');
  console.log('  2. Type "retry" to extend timeout');

  const retry = await askRetry();
  if (retry) {
    return await this.waitForManualLogin(); // Recursive retry
  }

  process.exit(1);
}
```

### Session Expiration Detection
**Recommend:** URL check + element presence

**Rationale:**
- Fast and reliable
- Covers both redirect-based and in-place expiration
- No need for complex heuristics

**Detection logic:**
1. Navigate to chat.openai.com
2. Check if URL contains '/auth/login' (redirected)
3. Check for chat input textarea presence
4. Both checks must pass for valid session

---

## Testing Strategy

**Confidence:** HIGH

### Manual Testing Checklist

Phase 1 success criteria verification:

- [ ] **BROWSER-01**: Launch browser with stealth mode
  - Verify browser opens in headed mode
  - Verify window size is 1280x720
  - Verify real Chrome is used (not Chromium)

- [ ] **BROWSER-02**: Manual login and session save
  - Navigate to ChatGPT login page
  - User can login manually
  - User types "done" to confirm
  - Session file created in sessions/ directory
  - Session file contains only cookies (not localStorage/IndexedDB)

- [ ] **BROWSER-03**: Session restore across runs
  - Close browser completely
  - Run program again
  - Session loads from file
  - ChatGPT interface appears without login
  - User can interact with ChatGPT

- [ ] **BROWSER-04**: Expired session detection
  - Manually corrupt session file or wait for expiration
  - Run program
  - System detects invalid session
  - User prompted to login again

### Automated Tests (Future)

Phase 1 is primarily manual testing. Automated tests can be added in later phases:
- Unit tests for SessionManager (save/load/validate)
- Unit tests for timeout logic
- Integration tests with mock Playwright context

---

## Dependencies and Prerequisites

**Confidence:** HIGH

### System Requirements

| Requirement | Version | Check Command |
|-------------|---------|---------------|
| Node.js | 22.x LTS | `node --version` |
| npm | 10.x+ | `npm --version` |
| Chrome browser | Latest stable | System installed |

### Installation Order

1. Initialize Node.js project
2. Install Playwright and dependencies
3. Install Playwright browsers
4. Create directory structure
5. Configure TypeScript

```bash
# 1. Initialize
npm init -y

# 2. Install dependencies
npm install playwright zod dotenv-safe
npm install -D typescript @types/node tsx

# 3. Install browsers
npx playwright install chromium chrome

# 4. Create directories
mkdir -p src/browser src/config src/types sessions

# 5. Initialize TypeScript
npx tsc --init
```

### TypeScript Configuration

Recommended tsconfig.json:
```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "outDir": "./dist",
    "rootDir": "./src"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

---

## Sources

### Playwright Session Management
- [Playwright storageState API](https://www.browserstack.com/guide/playwright-storage-state) - Session persistence patterns
- [Authentication state in Playwright](https://roundproxies.com/blog/authentication-playwright/) - Reusing login sessions
- [Playwright 1.51.1 IndexedDB support](https://www.skipper-soft.com/2026/03/08/say-hi-to-ai-in-new-playwright-1-51-1-features/) - New storageState features
- [Reuse login across tests](https://www.testleaf.com/blog/playwright-storage-state-reuse-login-multiple-users/) - Multi-session patterns

### ChatGPT Session Issues
- [ChatGPT session expiration policy](https://community.openai.com/t/chatgpt-s-session-expiration-policy/1105395) - Session timeout behavior
- [Session expired errors](https://community.openai.com/t/error-your-session-has-expired/88316) - Common expiration patterns

### Playwright Stealth and Bot Detection
- [Playwright bot detection guide](https://browserstack.wpengine.com/guide/playwright-bot-detection) - Detection mechanisms
- [Bypass Cloudflare with Playwright 2026](https://www.browserstack.com/guide/playwright-cloudflare) - Anti-bot strategies
- [Playwright stealth techniques](https://www.scrapeless.com/en/blog/avoid-bot-detection-with-playwright-stealth) - Stealth patterns

### Playwright Wait Patterns
- [Playwright wait types 2026](https://www.browserstack.com/guide/playwright-wait-types) - Wait strategies
- [Authentication flows in Playwright](https://webscraping.ai/faq/playwright/how-do-i-handle-authentication-and-login-flows-in-playwright) - Login patterns

### Project Research Documents
- `.planning/research/STACK.md` - Technology stack decisions
- `.planning/research/ARCHITECTURE.md` - System architecture patterns
- `.planning/research/PITFALLS.md` - Common pitfalls and solutions

---

## Research Confidence Summary

| Topic | Confidence | Rationale |
|-------|------------|-----------|
| Playwright storageState API | HIGH | Official docs, recent 2026 sources, proven pattern |
| Session expiration detection | HIGH | Multiple community sources, clear patterns |
| Stealth configuration | MEDIUM | Limited without playwright-extra, but headed mode helps |
| Manual login UX | HIGH | Standard readline pattern, well-documented |
| Cookies-only storage | MEDIUM | May need adjustment if ChatGPT requires localStorage/IndexedDB |
| TypeScript/Node.js setup | HIGH | Standard stack, well-documented |

**Overall Phase 1 Confidence:** HIGH - Clear requirements, proven patterns, minimal unknowns

---

*Research completed: 2026-03-15*
*Next step: gsd-planner consumes this research to create implementation plan*
