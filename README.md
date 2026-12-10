<div align="center">

<img src="assets/bench-hero.svg" width="100%" alt="BENCH-OS // Arham Rehan's Digital Workbench"/>

<br/>

<img src="assets/ticker.svg" width="100%" alt="Signal Bus Ticker"/>

<br/><br/>

<table>
  <tr>
    <td align="center" width="280">
      <img src="assets/chip0-pet.gif" alt="CHIP-0 Pixel Mascot"/>
      <br/>
      <sub><code>CHIP-0</code> — lives on my workbench, runs on chai &amp; 66MHz curiosity.</sub>
    </td>
    <td align="left">
      <b>Hey, I'm Arham Rehan</b> — a Computer Science student at <b>GCUF</b> (Faisalabad) who likes opening the black box.<br/><br/>
      I'm not here to pretend I know everything. I'm studying how software and machines actually talk to each other — from oxidized DDR4 pins and <code>fork()</code> syscalls up to React UIs, databases, and AI tools.<br/><br/>
      <blockquote><i>"I build apps, and I fix the machines they run on."</i></blockquote>
    </td>
  </tr>
</table>

</div>

---

## `01 //` MY COMPUTER SCIENCE JOURNEY

> *"Downloading a tool is not the same as understanding it."* — a rule I wrote into my own study tracker.

<div align="center">
  <img src="assets/journey-map.svg" width="100%" alt="CS Journey Map: Learning, Exploring, Building, Figured Out"/>
</div>

<br/>

### 📚 What I'm Learning
The core CS subjects, languages, and tools I'm actively studying right now:
- **Operating Systems & Low-Level Mechanics** — processes vs. threads, `fork()` parent/child trees, POSIX threads (`pthreads`), memory boundaries, and file/device permissions.
- **C & C++ Foundations** — object-oriented design, deterministic memory thinking, and writing small systems programs without hiding behind abstractions.
- **Computer Architecture & Hardware Diagnostics** — why a machine fails POST, memory channel behavior, storage controllers, and power states.
- **Mobile & Database Engineering (`CSI-513`)** — React Native with Expo Router, and comparing local vs. cloud storage (`AsyncStorage`, `SQLite`, `Supabase`, `Firestore`).

### 🔭 What I'm Exploring
Ideas I experiment with outside my normal coursework:
- **AI & LLMs as Engineering Primitives** — how model APIs, tool calling, and structured outputs fit into real software rather than hype wrappers.
- **Creative Coding & Retro Computing** — motion physics (`GSAP`, `Lenis`), WebGL (`OGL`), animated SVG circuits, and tactile late-90s OS interfaces.
- **Linux & Terminal Workflows** — getting comfortable living in the shell, reading system telemetry, and automating small repetitive tasks.
- **System Design Trade-offs** — how apps behave when networks drop, caches go stale, or state splits between client and server.

### 🛠️ What I'm Building
Real projects, university coursework, and small lab experiments:
- **[Tech Atlas (`Personal-Tech-journey-Tracker`)](https://github.com/arham-fn/Personal-Tech-journey-Tracker)** — a React + TypeScript study cockpit tracking 142 CS/tech topics across 10 domains.
- **[Beige Box OS (`Protfolio`)](https://github.com/arham-fn/Protfolio)** — an interactive late-90s desktop OS portfolio with a simulated POST memory fault and PCB background.
- **[Campus Cafe (`campuscafe`)](https://github.com/arham-fn/campuscafe)** — an Expo Router mobile ordering app paired with written database outage architecture notes.
- **OS & C++ Coursework Labs** — hands-on experiments with multi-process `fork()`, `pthreads`, and console programs.

### 💡 What I've Figured Out
Real lessons from breaking code and opening laptops:
- **A black screen with spinning fans isn't always a dead motherboard.** On a friend's laptop with zero beep codes, oxidized DDR4 SO-DIMM contacts were blocking the early BIOS memory handshake. Cleaning the pins with 99% isopropyl alcohol and re-seating brought it right back to POST.
- **Sleep battery drains leave footprints in the OS.** Caught an overnight 100% → 15% modern-standby drain by auditing `powercfg /requests` — an old audio driver was holding an execution override.
- **Offline caching is a consistency decision, not just a toggle.** While designing [`campuscafe`](https://github.com/arham-fn/campuscafe/blob/main/Q5_decisions.md) for a 1-hour internet outage, I realized the menu can live in an offline cache (Firestore) with slightly stale prices, while confirmed orders *must* stay strict online SQL (Supabase) so staff never miss an order.

### 🗂️ My Learning Archive
Notes, study tools, and artifacts I actually revisit:
- [`tech_atlas_raw.csv`](https://github.com/arham-fn/Personal-Tech-journey-Tracker/blob/main/tech_atlas_raw.csv) — my 142-item map across 10 CS domains separating *"concept only"* from *"install + practice"*.
- [`Q4_databases.md`](https://github.com/arham-fn/campuscafe/blob/main/Q4_databases.md) — side-by-side matrix comparing `AsyncStorage`, `SQLite`, `Supabase`, and `Firestore`.
- [`Q5_decisions.md`](https://github.com/arham-fn/campuscafe/blob/main/Q5_decisions.md) — data placement decisions and failure-mode analysis for a campus cafe app.
- [`repairs.ts`](https://github.com/arham-fn/Protfolio/blob/main/src/lib/repairs.ts) — documented hardware troubleshooting tickets (RAM oxidation, `MemTest86`, read-only M.2 SSD lockouts).

---

## `02 //` CREATIONS & EXPERIMENTS

Each project below is a real public repository — no filler, no fake metrics.

<br/>

<div align="center">
  <a href="https://github.com/arham-fn/Personal-Tech-journey-Tracker">
    <img src="assets/proj-tech-atlas.svg" width="96%" alt="Exhibit 01: Tech Atlas 2026"/>
  </a>
</div>

- **What it is:** A React 19 + TypeScript learning dashboard that parses a 142-topic CSV curriculum across 10 domains (Foundations, Web, Databases, AI, Systems/DevOps, Security, Testing, Mobile, Embedded, Productivity) into interactive views (`Overview`, `Roadmap`, `WeeklyPlan`, `Sessions`, `Revision`, `InstallQueue`, `Goals`).
- **Why I built it:** Trying to learn low-level CS, web dev, and AI at the same time felt chaotic. I wanted a system that tracks genuine understanding (*"Can I explain it?"*) instead of mistaking tool installs for progress.
- **What I learned:** Turning raw spreadsheet data into typed domain models (`parseAtlas.js` → `techAtlasData.ts`), React Router v6 multi-view state, and persistent browser storage (`storage.ts`).
- **Interesting technical decisions:** Modeled `"Installed / tried?"` separately from `"Progress"` so downloading a tool never falsely marks a topic complete, and bundled SheetJS (`xlsx`) for spreadsheet portability.
- **Technologies used:** `React 19` · `TypeScript` · `Vite` · `React Router` · `SheetJS (xlsx)` · `Oxlint`
- **What I'd improve next:** Sync study sessions to a lightweight backend instead of local storage alone, and add spaced-repetition prompts for OS and C++ notes.
- **Links:** [Repository](https://github.com/arham-fn/Personal-Tech-journey-Tracker) · [Live App (Vercel)](https://personal-tech-journey-tracker.vercel.app)

---

<div align="center">
  <a href="https://github.com/arham-fn/Protfolio">
    <img src="assets/proj-beige-box.svg" width="96%" alt="Exhibit 02: Beige Box OS"/>
  </a>
</div>

- **What it is:** A late-90s desktop OS website (`ARHAM-OS v1998`) featuring an interactive Beige Tower PC, a POST memory fault you fix by dragging RAM into its slot, floppy-cartridge project windows, a hidden BIOS setup, and a cursor-reactive PCB via-hole background.
- **Why I built it:** Standard dark-mode developer sites felt lifeless and disconnected from who I actually am — someone who genuinely enjoys fixing old hardware and tinkering under the hood.
- **What I learned:** Choreographing `GSAP` + `ScrollTrigger` + `Lenis` smooth scrolling in Next.js, managing multi-window state with `Zustand`, respecting `prefers-reduced-motion`, and running automated Playwright interaction audits.
- **Interesting technical decisions:** Built a hardware-inspired token system (`#D8D2BE` putty, `#F2541B` power LED, `#1E3FA0` BIOS blue), dynamically loaded the cursor follower with `ssr: false`, and wrote button/interaction verification scripts (`scripts/verify-all.mjs`, `tests/interactive.spec.ts`).
- **Technologies used:** `Next.js 14` · `React 18` · `TypeScript` · `Tailwind CSS` · `GSAP` · `Lenis` · `OGL` · `Zustand` · `Playwright`
- **What I'd improve next:** Strip out the early placeholder entries and old commercial contact copy in `src/lib/projects.ts` and `Contact.tsx` so it reflects my pure student work 100%.
- **Links:** [Repository](https://github.com/arham-fn/Protfolio) · [Live Site (Vercel)](https://protfolio-ten-umber.vercel.app)

---

<div align="center">
  <a href="https://github.com/arham-fn/campuscafe">
    <img src="assets/proj-campus-cafe.svg" width="96%" alt="Exhibit 03: Campus Cafe"/>
  </a>
</div>

- **What it is:** A React Native + Expo Router mobile app (`Arham's Cafe`) built for `CSI-513 Mobile Application Development`, paired with architectural decision docs analyzing local and cloud databases.
- **Why I built it:** To build a clean mobile list/state flow from scratch (`FlatList` + reusable `MenuCard` + running total) and force myself to reason rigorously about where each piece of app data should live.
- **What I learned:** Functional state updates (`setCount(c => c + 1)`), defensive UI fallbacks (`ListEmptyComponent`, optional `details`), and how offline failures split read-heavy data from transactional writes.
- **Interesting technical decisions:** Evaluated `AsyncStorage`, `SQLite`, `Supabase`, and `Firestore` across 5 entities (menu, favorites, cart, confirmed orders, login token), then redesigned menu storage around offline caching while keeping confirmed orders strictly server-backed.
- **Technologies used:** `React Native` · `Expo` · `Expo Router` · `JavaScript` · `Markdown Architecture Docs`
- **What I'd improve next:** Wire the hardcoded `MENU` array to an actual SQLite/Firestore offline cache and support quantity decrements per menu item.
- **Links:** [Repository](https://github.com/arham-fn/campuscafe) · [Database Matrix (`Q4`)](https://github.com/arham-fn/campuscafe/blob/main/Q4_databases.md) · [Outage Design (`Q5`)](https://github.com/arham-fn/campuscafe/blob/main/Q5_decisions.md)

---

## `03 //` SILICON TOPOLOGY

Instead of pretending every icon is equal mastery, here is an honest map separating what I've **built real projects with**, what I'm **actively studying**, and what I **want to explore next**:

<div align="center">
  <img src="assets/silicon-stack.svg" width="100%" alt="Silicon Topology: Used in Projects vs Actively Learning vs On the Horizon"/>
</div>

---

## `04 //` BENCH NOTES & EASTER EGGS

<details>
<summary><b>🔧 [OPEN_DRAWER_01] Field Notes from Fixing Friends' Machines ("For the love of the game")</b></summary>

<br/>

| Symptom | Root Cause Found | How I Fixed It |
|---|---|---|
| Laptop powers on, fan at 100%, black screen, 0 beeps | Oxidized DDR4 SO-DIMM pins breaking early BIOS memory handshake | Treated contacts with 99% isopropyl alcohol and re-seated in Slot 0 |
| Overnight battery drain `100% → 15%` in modern standby | Stuck audio driver service holding an active sleep override | Audited `powercfg /requests`, cleared override via `powercfg -requestsoverride`, updated INF |
| Intermittent `MEMORY_MANAGEMENT` BSODs | Degraded secondary RAM stick failing at higher addresses | Isolated faulty DIMM with `MemTest86` and swapped matched replacement |
| Freeze on OEM splash: `"No Bootable Device Found"` | SATA M.2 SSD controller entered read-only firmware lock | Pulled user data onto staging drive, replaced with NVMe PCIe SSD, re-imaged OS |

</details>

<details>
<summary><b>👾 [OPEN_DRAWER_02] Inside CHIP-0's Memory (Student Operating Principles)</b></summary>

<br/>

```text
  +-------------------------------------------------------+
  |  ARHAM-BENCH // C:\STUDENTS\ARHAM\RULES.TXT           |
  +-------------------------------------------------------+
  |  [1] Read the error before restarting the machine.    |
  |  [2] Understand why a framework works, not just API.  |
  |  [3] Every broken laptop is a free architecture lab.  |
  |  [4] Keep the stack honest. Keep the curiosity loud.  |
  +-------------------------------------------------------+
```

</details>

---

## `05 //` LIVE GITHUB TELEMETRY

Commit counts aren't the point — learning and building are. Still, it's fun to watch the workbench pulse over time using real GitHub API data (refreshed automatically via GitHub Actions):

<div align="center">
  <img src="assets/telemetry.svg" width="100%" alt="Live GitHub Telemetry for arham-fn"/>
</div>

<br/>

<div align="center">
  <img src="https://raw.githubusercontent.com/arham-fn/arham-fn/output/snake-dark.svg" width="100%" alt="Contribution Snake"/>
</div>

---

## `06 //` SERIAL PORT

Want to talk about Computer Science, weird bugs, retro OS aesthetics, or compare notes on a project?

- **GitHub:** [github.com/arham-fn](https://github.com/arham-fn)
- **Interactive Portfolio (`Beige Box OS`):** [protfolio-ten-umber.vercel.app](https://protfolio-ten-umber.vercel.app)
- **Study Cockpit (`Tech Atlas`):** [personal-tech-journey-tracker.vercel.app](https://personal-tech-journey-tracker.vercel.app)
- **Email:** [code.arham@gmail.com](mailto:code.arham@gmail.com)

<br/>

<div align="center">
  <img src="assets/footer-bench.svg" width="100%" alt="EOF // Still learning, still building, still fixing"/>
</div>
