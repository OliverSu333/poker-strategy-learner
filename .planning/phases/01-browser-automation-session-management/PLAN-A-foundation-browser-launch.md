---
phase: "01-browser-automation-session-management"
plan: "A"
type: "implementation"
wave: 1
depends_on: []
files_modified:
  - package.json
  - tsconfig.json
  - .gitignore
  - src/config/browser-config.ts
  - src/browser/launcher.ts
  - src/types/session.ts
autonomous: true
requirements:
  - BROWSER-01
must_haves:
  truths:
    - "Playwright browser launches successfully"
    - "Browser window is visible at 1280x720 resolution"
    - "Stealth mode prevents automation detection"
    - "TypeScript project compiles without errors"
  artifacts:
    - path: "package.json"
      min_lines: 20
      must_contain: ["playwright", "typescript", "tsx"]
    - path: "src/browser/launcher.ts"
      min_lines: 30
      must_contain: ["launchBrowser", "createContext", "headless: false"]
    - path: "src/config/browser-config.ts"
      min_lines: 15
      must_contain: ["viewport", "1280", "720"]
    - path: "src/types/session.ts"
      min_lines: 10
      must_contain: ["SessionData", "cookies"]
  key_links:
    - from: "src/browser/launcher.ts"
      to: "src/config/browser-config.ts"
      why: "Launcher imports config for browser options"
    - from: "src/browser/launcher.ts"
      to: "src/types/session.ts"
      why: "Launcher uses SessionData types for storageState"
---

# Plan A: Foundation & Browser Launch

## Goal

Initialize Node.js project with TypeScript and Playwright, then implement browser launcher with stealth configuration that opens a visible 1280x720 window.

## Context

**User Decisions (LOCKED):**
- Visible browser window (headless: false) for user visibility during manual login
- Fixed window size: 1280x720
- Basic stealth mode using standard Playwright flags (not playwright-extra)

**Research Recommendations:**
- Node.js 22.x LTS with native TypeScript support
- TypeScript ^5.7.0
- Playwright ^1.51.0 (has IndexedDB support in storageState API)
- tsx ^4.19.0 for TypeScript execution
- zod ^3.23.0 for runtime validation
- dotenv-safe ^9.1.0 for environment config

**Architecture:**
```
src/
├── browser/
│   └── launcher.ts          # Browser launch with stealth config
├── config/
│   └── browser-config.ts    # Browser launch options
└── types/
    └── session.ts           # Session data types
```

## Tasks

<task id="A1" type="setup">
  <name>Initialize Node.js project with TypeScript and Playwright</name>
  <files>package.json, tsconfig.json, .gitignore, src/browser/, src/config/, src/types/</files>
  <action>
1. Run `npm init -y` to create package.json
2. Install dependencies:
   ```bash
   npm install playwright zod dotenv-safe
   npm install -D typescript @types/node tsx
   ```
3. Install Playwright browsers: `npx playwright install chromium`
4. Create tsconfig.json with:
   - target: ES2022
   - module: NodeNext
   - moduleResolution: NodeNext
   - strict: true
   - outDir: dist
   - rootDir: src
5. Add npm scripts to package.json:
   - "build": "tsc"
   - "dev": "tsx src/index.ts"
   - "start": "node dist/index.js"
6. Create src/ directory structure:
   - src/browser/
   - src/config/
   - src/types/
7. Update .gitignore to exclude:
   - node_modules/
   - dist/
   - .env
   - chatgpt-session.json (session file - decided by Claude)
  </action>
  <verify>
- `npm install` completes without errors
- `npx playwright --version` shows 1.51.0+
- `tsc --version` shows 5.7.0+
- All directories created
- .gitignore contains session file pattern
  </verify>
  <done>Project initialized with TypeScript, Playwright installed, directory structure created, .gitignore configured</done>
</task>

<task id="A2" type="implementation">
  <name>Implement browser launcher with stealth configuration</name>
  <files>src/browser/launcher.ts</files>
  <action>
Create `src/browser/launcher.ts`:

1. Import playwright chromium browser
2. Define `launchBrowser()` async function that:
   - Launches chromium with these options:
     - headless: false (LOCKED DECISION)
     - viewport: { width: 1280, height: 720 } (LOCKED DECISION)
     - args: [
       '--disable-blink-features=AutomationControlled',
       '--disable-dev-shm-usage',
       '--no-sandbox'
     ]
   - Returns Browser instance
3. Define `createContext()` async function that:
   - Takes Browser and optional storageState path
   - Creates BrowserContext with:
     - viewport: { width: 1280, height: 720 }
     - userAgent: realistic Chrome user agent
     - storageState: loaded from file if provided
   - Returns BrowserContext
4. Export both functions

**Stealth flags rationale:**
- `--disable-blink-features=AutomationControlled`: Removes navigator.webdriver flag
- `--disable-dev-shm-usage`: Prevents crashes in limited memory environments
- `--no-sandbox`: Required for some Linux environments (WSL2)
  </action>
  <verify>
- launcher.ts compiles without errors
- launchBrowser() returns Browser instance
- createContext() returns BrowserContext
- Browser window opens at 1280x720
- Browser is visible (not headless)
  </verify>
  <done>Browser launcher implemented with stealth mode, both functions exported and tested</done>
</task>

<task id="A3" type="implementation">
  <name>Create configuration management</name>
  <files>src/config/browser-config.ts, src/types/session.ts</files>
  <action>
Create `src/config/browser-config.ts`:

1. Define BrowserConfig interface:
   - headless: boolean
   - viewport: { width: number, height: number }
   - sessionFilePath: string
   - chatgptUrl: string
2. Export default config object:
   - headless: false
   - viewport: { width: 1280, height: 720 }
   - sessionFilePath: './chatgpt-session.json'
   - chatgptUrl: 'https://chatgpt.com'

Create `src/types/session.ts`:

1. Define SessionData interface:
   - cookies: Array<Cookie>
   - origins: Array<Origin> (for localStorage/sessionStorage if needed)
   - savedAt: string (ISO timestamp)
2. Define Cookie type (matching Playwright's cookie structure)
3. Define Origin type (matching Playwright's origin structure)
4. Export all types
  </action>
  <verify>
- browser-config.ts exports valid config
- session.ts defines all required types
- Types match Playwright's storageState format
- Config values match locked decisions (1280x720, headless: false)
  </verify>
  <done>Configuration and type definitions created, exported, and validated against Playwright API</done>
</task>

## Verification Criteria

After completing all tasks:

1. **Project Setup:**
   - [ ] `npm install` runs successfully
   - [ ] TypeScript compiles without errors: `npm run build`
   - [ ] All dependencies installed at correct versions

2. **Browser Launch:**
   - [ ] Can launch browser: `import { launchBrowser } from './browser/launcher'`
   - [ ] Browser window appears at 1280x720 resolution
   - [ ] Browser is visible (not headless)
   - [ ] No automation detection warnings in console

3. **Configuration:**
   - [ ] Config exports valid browser options
   - [ ] Session types match Playwright storageState format
   - [ ] .gitignore excludes session file

4. **Code Quality:**
   - [ ] All files use TypeScript strict mode
   - [ ] No TypeScript errors
   - [ ] Imports use correct module resolution

## Backward Verification

Derived from Phase 1 goal: "User can launch browser, manually login to ChatGPT, and persist session across runs"

**For Plan A specifically:**
- Can we launch a browser? → Yes, launchBrowser() implemented
- Is stealth mode configured? → Yes, automation flags disabled
- Is window visible at correct size? → Yes, headless: false, 1280x720 viewport
- Can we build on this foundation? → Yes, TypeScript project with proper structure
- Are session types ready for Plan B? → Yes, SessionData interface defined
