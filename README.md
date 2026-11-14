<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/githublogowhite.png">
  <source media="(prefers-color-scheme: light)" srcset="images/githublogodark.png">
  <img alt="PSPresence" src="images/githublogodark.png" width="420">
</picture>

<br>

A small macOS menu bar app that shows what you're working on as your Discord status.

<br>

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-only-000000?logo=apple&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-Rich_Presence-5865F2?logo=discord&logoColor=white)
![Status](https://img.shields.io/badge/status-early_WIP-orange)

</div>

<br>

<!-- Add a screenshot of the Discord status + menu bar here, e.g.:
<p align="center"><img src="images/screenshot.png" width="640" alt="PSPresence in action"></p>
-->

## What it does

Most Discord presence tools only cover games and Spotify. I wanted one that shows the stuff I'm actually working on, so friends can see what I'm up to.

- Checks your active app and window with AppleScript. No screen recording or extra permissions needed.
- Cleans up messy window titles, so you see `Editing main.py` instead of a giant editor title.
- Only updates Discord when something actually changes, and reconnects by itself if Discord restarts.
- Sits in the menu bar with a status line, a pause button, and an About window.

| Menu item | What it does |
| --- | --- |
| Status line | Shows what's being shared right now |
| Pause / Resume sharing | Clears your Discord status right away and stops updating until you resume |
| About | Opens the About window |
| Quit | Clears your status, then closes the app |

## How it works

```mermaid
flowchart LR
    A["Active window<br/>(AppleScript via System Events)"] --> B["par.py<br/>parse title"]
    B --> C["pypresence<br/>Discord IPC"]
    C --> D["Discord profile"]
    E["menubar.py<br/>rumps timer + menu"] -. polls every 2s .-> A
    E -. pause / resume .-> C
```

| File | What it does |
| --- | --- |
| `presence.py` | Finds the active window and connects to Discord (you can also run it by itself in the terminal) |
| `par.py` | Turns app names and window titles into the two lines shown on Discord |
| `menubar.py` | The menu bar app that ties it all together |

**Built with:** Python 3.14, [uv](https://docs.astral.sh/uv/), [pypresence](https://github.com/qwertyquerty/pypresence), [rumps](https://github.com/jaredks/rumps), and AppleScript run through `subprocess`.

## Getting started

**You'll need**

- A Mac
- The Discord desktop app, open and running
- Python 3.14 and [uv](https://docs.astral.sh/uv/)
- Accessibility permission for your terminal (System Settings → Privacy & Security → Accessibility). Without it, window titles come back empty.

**Run it**

```bash
git clone https://github.com/EastExtra/PSpresence.git
cd PSpresence
uv sync
uv run menubar.py
```

You should see an icon show up in your menu bar, and your Discord status will start updating. If you don't want the menu bar, run `uv run presence.py` instead and stop it with Ctrl+C.

**Want to use your own Discord app?** Make one in the Discord Developer Portal and swap out `CLIENT_ID` in `presence.py`. The client ID isn't a secret, so it's fine to have it in the code.

## Privacy

> [!WARNING]
> Your window titles show up **publicly** on your Discord profile. That includes browser tabs, email subjects, and chat names. Hit **Pause sharing** before you open anything private. This is why app allowlisting and title redaction are at the top of my to-do list.

## Some notes on how I built it

- **AppleScript instead of a cross-platform library.** PyGetWindow barely supports macOS, so I just ask System Events for the frontmost app and its window title.
- **Only updates when something changes.** It doesn't push to Discord on every poll, just when the window is different.
- **Handles Discord going away.** If Discord isn't running yet or the connection drops, the app tries again on the next tick instead of crashing.
- **Doesn't freeze the menu.** Polling runs on a `rumps` timer instead of a sleep loop, so the menu stays responsive.
- **Split into small files.** Detection, title parsing, and the UI are separate, so each one is easy to test or swap out.

## Roadmap

- [x] Active app and window detection
- [x] Discord Rich Presence with auto-reconnect
- [x] Readable title parsing
- [x] Menu bar app with pause / resume
- [ ] App allowlist and title redaction
- [ ] Better filename detection in browsers
- [ ] Throttle updates to stay under Discord's rate limit
- [ ] Music and video detection (I have a working terminal prototype for video)
- [ ] Idle detection
- [ ] Packaged `.app` with launch at login

**Known issues:** filename detection can get confused by browser titles with version numbers in them, and for now window titles are sent as-is with no filtering (see Privacy).

## Author

Made by [@EastExtra](https://github.com/EastExtra).