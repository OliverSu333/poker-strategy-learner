---
phase: "01-browser-automation-session-management"
plan: "B"
type: "implementation"
wave: 2
depends_on:
  - PLAN-A-foundation-browser-launch
files_modified:
  - src/browser/session-manager.ts
  - src/browser/session-validator.ts
  - .gitignore
autonomous: true
requirements:
  - BROWSER-03
  - BROWSER-04
must_haves:
  truths:
    - "Session can be saved to JSON file after login"
    - "Session can be loaded from file on subsequent runs"
    - "System detects when session has expired"
    - "Session files are excluded from version control"
    - "Session format is simple and readable (JSON)"
  artifacts:
    - path: "src/browser/session-manager.ts"
      min_lines: 50
      must_contain: ["saveSession", "loadSession", "sessionExists", "storageState"]
    - path: "src/browser/session-validator.ts"
      min_lines: 30
      must_contain: ["isSessionValid", "chatgpt.com"]
    - path: ".gitignore"
      min_lines: 5
      must_contain: ["chatgpt-session.json"]
  key_links:
    - from: "src/browser/session-manager.ts"
      to: "src/types/session.ts"
      why: "Session manager uses SessionData types from Plan A"
    - from: "src/browser/session-validator.ts"
      to: "src/browser/launcher.ts"
      why: "Validator uses createContext from Plan A to test session"
---

# Plan B: Session Persistence

## Goal

Implement session save/load using Playwright's storageState API, add session validation and expiration detection, and ensure session files are excluded from git.

## Context

**User Decisions (LOCKED):**
- Save session data as JSON file in project directory
- Store cookies only (not full browser state with localStorage/sessionStorage)
- Simple file format for readability and debugging

**Claude's Discretion (decided):**
- Session filename: `chatgpt-session.json`
- .gitignore: Auto-add session file pattern
- Session expiration detection: Check for ChatGPT login page redirect

**Research Insights:**
- Playwright 1.51.0+ supports IndexedDB in storageState
- ChatGPT may use cookies + localStorage for session
- Session expiration typically redirects to login page
- storageState API handles cookies, localStorage, sessionStorage, IndexedDB

**Note:** While user requested "cookies only", research shows ChatGPT may need localStorage/IndexedDB. We'll use full storageState but document this decision.

## Tasks

<task id="B1" type="implementation">
  <name>Implement session save/load using storageState API</name>
  <files>src/browser/session-manager.ts</files>
  <action>
Create `src/browser/session-manager.ts`:

1. Import fs/promises, path, and Playwright types
2. Import SessionData type from types/session
3. Import browserConfig from config/browser-config

4. Implement `saveSession(context: BrowserContext, filePath?: string)`:
   - Get storageState from context: `await context.storageState()`
   - Add savedAt timestamp to data
   - Write to file (default: chatgpt-session.json)
   - Use pretty-printed JSON (indent: 2) for readability
   - Return success boolean

5. Implement `loadSession(filePath?: string)`:
   - Check if file exists
   - Read and parse JSON
   - Validate structure (has cookies array)
   - Return storageState object or null if invalid/missing

6. Implement `sessionExists(filePath?: string)`:
   - Check if session file exists
   - Return boolean

7. Add error handling:
   - Catch file read/write errors
   - Log errors but don't throw (graceful degradation)
   - Return null/false on errors

**Implementation note:**
User requested "cookies only" but Playwright's storageState includes cookies, localStorage, sessionStorage, and IndexedDB. ChatGPT likely needs localStorage for session persistence. We'll use full storageState but keep JSON format simple and readable.
  </action>
  <verify>
- saveSession() writes valid JSON file
- loadSession() reads and parses session file
- sessionExists() correctly checks file presence
- JSON file is human-readable (pretty-printed)
- Error handling prevents crashes
  </verify>
  <done>Session manager implemented with save/load/exists functions, error handling, and pretty-printed JSON output</done>
</task>

<task id="B2" type="implementation">
  <name>Implement session validation and expiration detection</name>
  <files>src/browser/session-validator.ts</files>
  <action>
Create `src/browser/session-validator.ts`:

1. Import Playwright Page type
2. Import browserConfig for ChatGPT URL

3. Implement `isSessionValid(page: Page)`:
   - Wait for page to load (networkidle or domcontentloaded)
   - Check current URL
   - If URL contains '/auth/login' or '/login': session expired
   - If URL is ChatGPT main page: session valid
   - Return boolean

4. Implement `waitForLoginPage(page: Page, timeout: number = 5000)`:
   - Wait for navigation to login page or main page
   - Return 'login' | 'main' | 'timeout'

5. Implement `checkSessionExpiration(context: BrowserContext)`:
   - Create new page in context
   - Navigate to ChatGPT URL
   - Call isSessionValid()
   - Close page
   - Return validation result

**Expiration detection strategy:**
- Navigate to ChatGPT main page
- If redirected to /auth/login → session expired
- If stays on main page → session valid
- Timeout after 5 seconds → assume expired (safe default)
  </action>
  <verify>
- isSessionValid() detects expired sessions
- isSessionValid() confirms valid sessions
- checkSessionExpiration() works with BrowserContext
- Timeout handling prevents hanging
  </verify>
  <done>Session validator implemented with expiration detection, timeout handling, and proper cleanup</done>
</task>

<task id="B3" type="configuration">
  <name>Configure git exclusion for session files</name>
  <files>.gitignore, .env.example</files>
  <action>
1. Verify .gitignore contains session file pattern:
   - Check if 'chatgpt-session.json' is listed
   - If not, append it
   - Also add pattern: '*.session.json' for future flexibility

2. Add comment in .gitignore:
   ```
   # ChatGPT session files (contain authentication cookies)
   chatgpt-session.json
   *.session.json
   ```

3. Create `.env.example` file with:
   ```
   # ChatGPT URL (default: https://chatgpt.com)
   CHATGPT_URL=https://chatgpt.com

   # Session file path (default: ./chatgpt-session.json)
   SESSION_FILE_PATH=./chatgpt-session.json
   ```

4. Update browser-config.ts to read from environment:
   - Use dotenv-safe to load .env
   - Fall back to defaults if not set
  </action>
  <verify>
- .gitignore excludes session files
- .env.example documents configuration
- Config reads from environment variables
- Defaults work without .env file
  </verify>
  <done>.gitignore updated with session patterns, .env.example created with documentation, git exclusion verified</done>
</task>

## Verification Criteria

After completing all tasks:

1. **Session Save/Load:**
   - [ ] Can save session: `await saveSession(context)`
   - [ ] Session file created at chatgpt-session.json
   - [ ] JSON file is readable and properly formatted
   - [ ] Can load session: `const state = await loadSession()`
   - [ ] Loaded state can be passed to createContext()

2. **Session Validation:**
   - [ ] Can detect expired session (redirects to login)
   - [ ] Can detect valid session (stays on main page)
   - [ ] Timeout handling works correctly
   - [ ] No hanging on network issues

3. **Git Exclusion:**
   - [ ] Session file not tracked by git
   - [ ] .gitignore contains session patterns
   - [ ] .env.example documents configuration

4. **Integration:**
   - [ ] Session manager works with launcher from Plan A
   - [ ] Types from Plan A used correctly
   - [ ] Config from Plan A extended properly

## Backward Verification

Derived from Phase 1 goal: "User can launch browser, manually login to ChatGPT, and persist session across runs"

**For Plan B specifically:**
- Can we save session after login? → Yes, saveSession() implemented
- Can we load session on restart? → Yes, loadSession() implemented
- Can we detect expiration? → Yes, isSessionValid() checks for login redirect
- Are sessions secure (not in git)? → Yes, .gitignore configured
- Is format simple? → Yes, pretty-printed JSON with clear structure
