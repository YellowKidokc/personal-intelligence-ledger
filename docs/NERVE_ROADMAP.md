# NERVE — Pre-Launch Roadmap
*POF 2828 | June 2026*

## Core Identity
Desktop command center: hotkeys, hotstrings, clipboard manager, TTS, AI chat — all in one Rust binary with WebView2 HTML panels. Fully themeable. Cross-device sync via Cloudflare.

---

## BEFORE LAUNCH

### Clipboard Improvements (clipboard3.html)
- [ ] **Save Position Button** — floppy disk icon, top-right corner
  - Saves window position (x, y), size, and always-on-top state
  - Ctrl+Alt+C always opens at saved position/size
  - Toggle: if on-top is saved, it persists; if unclicked, position saves but not on-top
- [ ] **Thumbtack Pins Row** — 5 thumbtack icons across top of clipboard
  - Drag a thumbtack onto ANY window's title bar → that window becomes always-on-top
  - Implemented via Rust: detect drop target window, call SetWindowPos with HWND_TOPMOST
  - Visual: pin icon appears in target window's corner
  - Click pin again → remove always-on-top, pin returns to clipboard
- [ ] **Quick-Save Hotkey Slots** — 50-99 slots (Ctrl+Alt+1 through Ctrl+Alt+50+)
  - Two slots per row, compact layout
  - Each slot: Title (first line of content) | small Edit | small Save | **big Copy button**
  - Ctrl+Shift+[number] = paste slot content
  - Slots persist across sessions (saved to config.json)
- [ ] **Slot count** — increase render loop from 20 → 99
- [ ] **Bigger draggable pin boxes** at bottom
- [ ] **Clear pins** option

### Theme System
- [ ] **Base theme.css** — single file all pages import
  - CSS variables only: --bg, --surface, --accent, --text, etc.
  - Ship 4 presets: Midnight Green, Ocean Blue, Amber Terminal, Light Mode
  - Users swap one file to reskin everything
- [ ] **Theme selector** in settings.html

### Shortcuts Panel (shortcuts.html) ✅ DONE
- [x] Redesigned to match File Sorter Hub aesthetic
- [x] Stats cards, type badges, filter, green/dark theme

### Repo Presentation (for GitHub launch)
- [ ] **README.md** — rewrite with:
  - One-sentence pitch at top
  - 2-3 dark-mode screenshots (shortcuts panel, clipboard, hub)
  - Shield badges (Rust, Windows, MIT license)
  - Feature list with bold keywords
  - "Fully themeable" highlighted
  - Topic tags: rust, clipboard, hotkeys, tts, desktop, productivity, ai
- [ ] **GIF** of tear-off pin feature (killer demo)
- [ ] **assets/** folder for screenshots

### Code Cleanup
- [x] Remove task-merger dated HTML junk
- [ ] Remove prompt_picker.html if duplicate of prompts.html
- [ ] Review all HTML pages for consistent theme
- [ ] Ensure .gitignore covers all runtime artifacts

---

## POST-LAUNCH / V2

### Tear-Off Floating Pins (Rust)
- [ ] Drag pin out of clipboard → new borderless always-on-top WebView2 window
- [ ] Mini card showing pinned content
- [ ] Draggable, closeable (returns pin to clipboard)
- [ ] Implementation: Tao window with set_always_on_top(true)

### React Component Versions
- [ ] Rewrite key panels as React components
- [ ] Package for Electron or Tauri desktop app distribution
- [ ] Dual output: standalone HTML (current) + React component

### Cloudflare Sync
- [ ] Sync clips, hotstrings, and settings across devices via Cloudflare Workers + R2
- [ ] Real-time push/pull between desktop and laptop
- [ ] Conflict resolution (last-write-wins with timestamp)

### Cross-Platform
- [ ] macOS support (Tao/Wry are cross-platform)
- [ ] Linux support
- [ ] PWA mode for mobile access to clips

---

## Technical Notes
- **Stack:** Rust (Tao + Wry/WebView2) → HTML/CSS/JS panels
- **Config:** JSON at AppData/Local/ClipSync/config/config.json
- **HTML location:** AppData/Local/ClipSync/html/
- **Binary:** nerve.exe (single file, ~1.5MB)
- **Dependencies:** WebView2 runtime (ships with Windows 11, installable on 10)
