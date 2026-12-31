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

I wanted a Discord status that just shows what I'm actually doing on my computer. Most presence tools only cover games and Spotify, which is the stuff people pick to show off. This one is meant to be more honest than that. It's not a productivity tracker or anything like it, and it isn't trying to make me look busy.

PSPresence checks which app and window you have open (using AppleScript, so no screen recording) and turns that into a Discord status. It also cleans up the window title a bit, so you get `Editing main.py` instead of some huge editor title.

It only updates Discord when the window changes, and if Discord restarts it just reconnects. It sits in your menu bar, where you can see what it's currently sharing, pause it, open the About window, or quit. Pausing and quitting both clear your status right away.

| Menu item | What it does |
| --- | --- |
| Status line | Shows what's being shared right now |
| Pause / Resume sharing | Clears your Discord status right away and stops updating until you resume |
| About | Opens the About window |
| Quit | Clears your status, then closes the app |



**Built with:** Python 3.14, [uv](https://docs.astral.sh/uv/), [pypresence](https://github.com/qwertyquerty/pypresence), [rumps](https://github.com/jaredks/rumps), and AppleScript run through `subprocess`.

## Getting started

**You'll need**

- A Mac (or virutal mac enviroment) 
- The Discord desktop app, open and running
- Python 3.14 and [uv](https://docs.astral.sh/uv/)


**Run it**

```bash
git clone https://github.com/EastExtra/PSpresence.git
cd PSpresence
uv sync
clang -dynamiclib -O2 -Wall -o native/libpsidle.dylib native/idle.c -framework ApplicationServices
uv run menubar.py
```

You should see an icon show up in your menu bar, and your Discord status will start updating. If you don't want the menu bar, run `uv run presence.py` instead and stop it with Ctrl+C.

**Want to use your own Discord app?** Make one in the Discord Developer Portal and swap out `CLIENT_ID` in `presence.py`. The client ID isn't a secret, so it's fine to have it in the code.

## Privacy

> [!WARNING]
> The window titles show up **publicly** on the Discord profile. That includes browser tabs, email subjects, and chat names. Hit **Pause sharing** before you open anything private. This is why app allowlisting and title redaction are at the top of my to-do list.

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