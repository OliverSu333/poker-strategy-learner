# Phase 1: Browser Automation & Session Management - Context

**Gathered:** 2026-03-15
**Status:** Ready for planning

<domain>
## Phase Boundary

Launch Playwright browser for ChatGPT access, enable manual user login, and persist session cookies across runs. Session expiration detection and re-login prompting are included. Automated ChatGPT interaction is a separate phase.

</domain>

<decisions>
## Implementation Decisions

### Session storage & security
- Save session data as JSON file in project directory
- Store full browser state using Playwright's storageState API (cookies + localStorage + sessionStorage + IndexedDB)
  - **Technical rationale:** Research shows ChatGPT requires localStorage/IndexedDB for proper session persistence. Cookies-only approach would likely fail.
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

### Claude's Discretion
- Session filename (e.g., chatgpt-session.json, cookies.json)
- .gitignore management approach (auto-add or manual)
- Exact stealth flags to use
- Timeout behavior details (prompt vs exit)
- Session expiration detection mechanism

</decisions>

<specifics>
## Specific Ideas

No specific requirements — open to standard approaches

</specifics>

<deferred>
## Deferred Ideas

None — discussion stayed within phase scope

</deferred>

---

*Phase: 01-browser-automation-session-management*
*Context gathered: 2026-03-15*
