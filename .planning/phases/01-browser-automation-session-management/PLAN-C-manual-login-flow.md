---
phase: "01-browser-automation-session-management"
plan: "C"
type: "implementation"
wave: 3
depends_on:
  - PLAN-A-foundation-browser-launch
  - PLAN-B-session-persistence
files_modified:
  - src/browser/login-helper.ts
  - src/index.ts
  - README.md
autonomous: true
requirements:
  - BROWSER-02
must_haves:
  truths:
    - "User can manually login to ChatGPT with clear instructions"
    - "System waits for user confirmation with 2-minute timeout"
    - "Session is saved after successful login"
    - "Full workflow coordinates all components from Plans A and B"
    - "Error handling provides clear, actionable feedback"
  artifacts:
    - path: "src/browser/login-helper.ts"
      min_lines: 80
      must_contain: ["waitForUserConfirmation", "performManualLogin", "initializeBrowser", "readline"]
    - path: "src/index.ts"
      min_lines: 20
      must_contain: ["initializeBrowser", "main"]
    - path: "README.md"
      min_lines: 30
      must_contain: ["npm run dev", "manual login", "session"]
  key_links:
    - from: "src/browser/login-helper.ts"
      to: "src/browser/launcher.ts"
      why: "Uses launchBrowser() and createContext() from Plan A"
    - from: "src/browser/login-helper.ts"
      to: "src/browser/session-manager.ts"
      why: "Uses saveSession(), loadSession(), sessionExists() from Plan B"
    - from: "src/browser/login-helper.ts"
      to: "src/browser/session-validator.ts"
      why: "Uses isSessionValid() from Plan B"
    - from: "src/index.ts"
      to: "src/browser/login-helper.ts"
      why: "Main entry point calls initializeBrowser()"
---

# Plan C: Manual Login Flow

## Goal

Implement user confirmation input with timeout, coordinate full login workflow (launch → manual login → save session), and add comprehensive error handling with user prompts.

## Context

**User Decisions (LOCKED):**
- User types confirmation command (e.g., 'done', 'ready') to signal login complete
- Minimal instructions: "Login to ChatGPT, then type done"
- 2 minute timeout while waiting for user confirmation
- If timeout exceeded, prompt user or exit gracefully

**Claude's Discretion (decided):**
- Timeout behavior: Prompt user with options (retry/exit)
- Confirmation commands: 'done', 'ready', 'ok'
- Error messages: Clear, actionable, non-technical

**Integration Points:**
- Uses launchBrowser() and createContext() from Plan A
- Uses saveSession(), loadSession(), isSessionValid() from Plan B
- Coordinates full workflow from start to finish

## Tasks

<task id="C1" type="implementation">
  <name>Implement user confirmation input with timeout</name>
  <files>src/browser/login-helper.ts</files>
  <action>
Create `src/browser/login-helper.ts`:

1. Import readline for user input
2. Import browserConfig for timeout settings

3. Implement `waitForUserConfirmation(timeoutMs: number = 120000)`:
   - Create readline interface
   - Display prompt: "Login to ChatGPT in the browser, then type 'done' and press Enter"
   - Set up timeout (default: 2 minutes = 120000ms)
   - Listen for user input
   - Accept commands: 'done', 'ready', 'ok' (case-insensitive)
   - If timeout: return { confirmed: false, timedOut: true }
   - If confirmed: return { confirmed: true, timedOut: false }
   - Clean up readline interface

4. Implement `promptRetryOrExit()`:
   - Display message: "Timeout waiting for confirmation. Retry or exit? (r/e)"
   - Wait for user input
   - Return 'retry' | 'exit'

5. Add countdown display:
   - Show remaining time every 30 seconds
   - Format: "Time remaining: 90 seconds..."
   - Clear countdown on confirmation
  </action>
  <verify>
- Prompt displays correctly
- Accepts 'done', 'ready', 'ok' commands
- Timeout triggers after 2 minutes
- Countdown shows remaining time
- Readline interface cleans up properly
  </verify>
  <done>User confirmation input implemented with timeout, countdown display, and retry/exit prompt</done>
</task>

<task id="C2" type="implementation">
  <name>Coordinate full login workflow</name>
  <files>src/browser/login-helper.ts</files>
  <action>
Extend `src/browser/login-helper.ts`:

1. Implement `performManualLogin(browser: Browser)`:
   - Create new browser context (no storageState)
   - Open new page
   - Navigate to ChatGPT URL
   - Wait for page load
   - Call waitForUserConfirmation()
   - If confirmed:
     - Validate session with isSessionValid()
     - If valid: save session with saveSession()
     - Return { success: true, context }
   - If timeout:
     - Call promptRetryOrExit()
     - If retry: recursively call performManualLogin()
     - If exit: return { success: false, context: null }
   - Handle errors gracefully

2. Implement `resumeFromSession(browser: Browser, sessionPath: string)`:
   - Load session with loadSession()
   - Create context with storageState
   - Open new page
   - Navigate to ChatGPT URL
   - Check if session valid with isSessionValid()
   - If valid: return { success: true, context }
   - If expired: return { success: false, context: null, reason: 'expired' }

3. Implement main workflow `initializeBrowser()`:
   - Launch browser with launchBrowser()
   - Check if session exists with sessionExists()
   - If exists:
     - Try resumeFromSession()
     - If successful: return context
     - If expired: display "Session expired, please login again"
   - If no session or expired:
     - Call performManualLogin()
     - Return context
   - Handle all errors with user-friendly messages
  </action>
  <verify>
- Full workflow works: launch → login → save
- Session resume works: launch → load → validate
- Expired session triggers re-login
- Retry logic works on timeout
- Error messages are clear and actionable
  </verify>
  <done>Full login workflow implemented with session resume, expiration handling, and retry logic</done>
</task>

<task id="C3" type="implementation">
  <name>Create main entry point and documentation</name>
  <files>src/index.ts, README.md</files>
  <action>
Create `src/index.ts`:

1. Import initializeBrowser from login-helper
2. Implement main() function:
   - Display welcome message
   - Call initializeBrowser()
   - If successful:
     - Display "Browser ready! Session saved."
     - Keep browser open for testing
     - Wait for user to press Enter to close
   - If failed:
     - Display error message
     - Exit with code 1
   - Handle cleanup (close browser)

3. Add error handling:
   - Catch all errors
   - Log to console with context
   - Ensure browser closes on exit

4. Call main() and handle promise rejection

Create/Update `README.md`:

1. Add "Getting Started" section:
   - Prerequisites: Node.js 22.x
   - Installation: `npm install`
   - First run: `npm run dev`
   - What to expect: Browser opens, login prompt appears

2. Add "Usage" section:
   - First time: Manual login required
   - Subsequent runs: Automatic session resume
   - Session expiration: Re-login prompt

3. Add "Configuration" section:
   - Environment variables (.env)
   - Session file location
   - Timeout settings

4. Add "Troubleshooting" section:
   - Session expired: Delete chatgpt-session.json and re-login
   - Browser won't launch: Check Playwright installation
   - Timeout issues: Increase timeout in config
  </action>
  <verify>
- `npm run dev` launches full workflow
- Welcome message displays
- Login prompt appears
- Session saves after login
- Browser stays open for testing
- README documents all features
- Error messages are helpful
  </verify>
  <done>Main entry point created with error handling, README documentation complete with getting started guide</done>
</task>

## Verification Criteria

After completing all tasks:

1. **User Confirmation:**
   - [ ] Prompt displays with clear instructions
   - [ ] Accepts 'done', 'ready', 'ok' commands
   - [ ] Timeout triggers after 2 minutes
   - [ ] Retry/exit prompt works on timeout
   - [ ] Countdown shows remaining time

2. **Full Workflow:**
   - [ ] First run: Browser opens → user logs in → session saves
   - [ ] Second run: Session loads → browser opens with session
   - [ ] Expired session: Detects expiration → prompts re-login
   - [ ] All error cases handled gracefully

3. **Integration:**
   - [ ] Uses launcher from Plan A correctly
   - [ ] Uses session manager from Plan B correctly
   - [ ] All components work together seamlessly

4. **User Experience:**
   - [ ] Instructions are clear and minimal
   - [ ] Error messages are actionable
   - [ ] Timeout behavior is reasonable
   - [ ] README documents everything

5. **End-to-End Test:**
   - [ ] Run `npm run dev` on fresh install
   - [ ] Complete manual login
   - [ ] Verify session file created
   - [ ] Close and restart
   - [ ] Verify session resumes without login
   - [ ] Delete session file
   - [ ] Verify re-login prompt appears

## Backward Verification

Derived from Phase 1 goal: "User can launch browser, manually login to ChatGPT, and persist session across runs"

**For Plan C specifically:**
- Can user login manually? → Yes, browser opens and waits for confirmation
- Is timeout reasonable? → Yes, 2 minutes with countdown
- Does session persist? → Yes, saved after confirmation
- Does everything work together? → Yes, initializeBrowser() coordinates all components
- Is UX good? → Yes, clear prompts, helpful errors, documented in README

**Phase 1 Complete Verification:**
After Plan C, user can:
1. ✓ Launch Playwright browser with stealth mode (Plan A)
2. ✓ Manually login to ChatGPT and save session (Plan C)
3. ✓ Restart system and resume from saved session (Plan B)
4. ✓ Get prompted for re-login when session expires (Plan B + C)

All BROWSER-01 through BROWSER-04 requirements satisfied.
