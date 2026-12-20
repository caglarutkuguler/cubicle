# Cubicle

**A live pixel-art office for your AI agents.** Works with [Paperclip](https://github.com/paperclipai/paperclip), [Claude Code](https://claude.com/claude-code), or any tool that can write a small JSON file.

<p align="center"><a href="https://caglarutkuguler.github.io/cubicle/?lang=en"><img src="docs/demo-button.svg" alt="▶ Try the live demo" width="380"></a></p>

[![npm](https://img.shields.io/npm/v/@caglarutkuguler/cubicle)](https://www.npmjs.com/package/@caglarutkuguler/cubicle) [![CI](https://github.com/caglarutkuguler/cubicle/actions/workflows/ci.yml/badge.svg)](https://github.com/caglarutkuguler/cubicle/actions/workflows/ci.yml) ![zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen) [![MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Your agents get a desk. When one starts working it walks over, sits down and starts typing, with its current task floating above its head. When it needs you, it raises a hand. When it finishes it goes back to the lounge for a coffee. If it hits an error, its screen flashes red.

[![Cubicle: agents at their desks, a chat in the lounge, a raised hand, an error and the agent panel](docs/hero.gif)](https://caglarutkuguler.github.io/cubicle/?lang=en)

- **Zero dependencies.** One small Node.js file plus one HTML page. No build step, no image assets.
- **Read-only by design.** Cubicle only ever makes `GET` requests, and only to a short allowlist. It cannot change anything in your agent system.
- **Not tied to one platform.** Paperclip, Claude Code, Codex CLI and Gemini CLI are built in; anything else plugs in through a [tiny JSON feed](docs/FEED.md).
- **GitHub Copilot** Desktop and CLI sessions can join the office through the [local exporter and hook examples](examples/github-copilot/).
- **Runs anywhere Node runs.** `npx`, a clone, a systemd unit, or a browser tab pointed at the hosted demo.
- **Themes.** The classic pixel office, or HD rooms: a holding HQ, a plaza office, a warehouse, a factory, a space base and a military operations room. Pick one from the ⚙ menu; a theme is one file anyone can add.
- **A building, not just a room.** Switch on ⚙ → *Building* and every project gets its own floor, with a lift: a lift for arrivals and departures, a room per department, a meeting room on every floor, a street with faded neighbours. Experimental, off by default.
- **Your people, your brand.** Give any agent a real face from a photo (a wizard crops the head), a hairstyle, a skirt or heels; put your logo on the wall.
- **Tells you when you're needed.** Optional desktop notification and sound when an agent raises its hand, and a 30-second video recording of the office for sharing.
- **Act on what you see.** Answer an agent that is waiting for you, chat with it, open its task or its failed run, all from a panel beside it, without leaving the office.
- **A KPI board** for the tasks you gave: progress from subtasks, start dates and durations, the full subtask tree, expected finish times, what each one waits on, and 💡 speed-up advice measured from the task's own data that can become a Paperclip task.
- **Your own desk**, where agents that need you line up, and an optional **Telegram bot** that pings your phone and takes your answer.
- **English, Turkish, German, Spanish, French, Chinese and Arabic UI** (right to left), picked from your browser language, the ⚙ menu or `?lang=xx`; words on the walls of the HD themes follow it.

## Quick start

Requires Node.js 18+.

**Paperclip** (default; expects Paperclip at `http://127.0.0.1:3100`):

```bash
npx @caglarutkuguler/cubicle
```

**Inside Paperclip** — as a plugin, with its own menu entry and no separate server:

```bash
npx paperclipai plugin install @caglarutkuguler/cubicle
```

Open **Cubicle** in Paperclip's sidebar. Details in [Inside Paperclip](#inside-paperclip).

**Claude Code, as a Claude plugin** (easiest; in a terminal or the Claude desktop app's Code tab):

```
/plugin marketplace add caglarutkuguler/cubicle
/plugin install cubicle@cubicle
/cubicle
```

No terminal? In the Claude desktop app's **Code** tab, ask Claude: *Install the Cubicle plugin from caglarutkuguler/cubicle*, and click **Allow** when it asks to run the command. Then start a new session and say *Open Cubicle*. Node.js 18 or newer is needed.

The plugin brings the hooks (every session, subagent and background task becomes a character) and a `/cubicle` skill that starts the office if it is not running, gives you its address and changes its settings when you ask: *turn on autostart* starts Cubicle by itself whenever a Claude session starts, kept up to date with `--auto-update`. Each release also carries the plugin as `cubicle.plugin`. Details in [`plugin/`](plugin/README.md).

**Claude Code, by hand** (one character per session, driven by Claude Code's own hooks; details in [`examples/claude-code/`](examples/claude-code/)):

```bash
npx @caglarutkuguler/cubicle install-hooks      # once; backs up ~/.claude/settings.json first
npx @caglarutkuguler/cubicle --source claude-code
```

Each session is named after its folder. When the editor is open on one project but the session edits files in (or `cd`s into) a sibling one, as with a portfolio of modules or packages under one folder, the card takes that project's name instead: the nearest folder with `.git`, `package.json`, `composer.json`, `config.xml` or a `<folder>.php`, else the first folder below the one they share. A window opened on the folder that holds the projects (one with no project file of its own, not home) is named after the project inside it being worked on. Reading another project, temporary folders and the home folder do not count, and work back in its own folder brings the name back. No Paperclip needed. Scripts that run Claude Code unattended (cron, CI, issue bots) can name their character and link it to a ticket with `CUBICLE_NAME`, `CUBICLE_TASK_URL` and `CUBICLE_LINGER`; see [Headless workers](examples/claude-code/README.md#headless-workers-cron-ci-issue-bots).

**Both in one office** — Paperclip agents on the first rows, Claude Code sessions after them:

```bash
npx @caglarutkuguler/cubicle --source paperclip,claude-code
```

**Anything else** — a JSON file or URL in the [feed format](docs/FEED.md):

```bash
npx @caglarutkuguler/cubicle --source ./agents.json
npx @caglarutkuguler/cubicle --source http://localhost:8080/agents
```

Then open <http://127.0.0.1:3200>. Nothing running yet? Open <http://127.0.0.1:3200/?demo>, or the [hosted demo](https://caglarutkuguler.github.io/cubicle/?lang=en).

Or from a clone:

```bash
git clone https://github.com/caglarutkuguler/cubicle.git
cd cubicle
node bin/cubicle.js            # add --source … as above
```

## Options

| Flag | Environment variable | Default |
| --- | --- | --- |
| `--port` | `CUBICLE_PORT` | `3200` |
| `--host` | `CUBICLE_HOST` | `127.0.0.1` |
| `--source` | `CUBICLE_SOURCE` | `paperclip` — or `claude-code`, `codex`, `gemini`, `replay:FILE.jsonl`, a `.json` file, an `http(s)://` URL, or several of these comma-separated |
| `--paperclip` | `PAPERCLIP_URL` | `http://127.0.0.1:3100` |
| `--token-file` | `PAPERCLIP_TOKEN` / `PAPERCLIP_TOKEN_FILE` | none — API key for an authenticated Paperclip |
| `--redact` | `CUBICLE_REDACT=1` | off — strip task titles, commands and error text on the server; the office shows only ids, tool names and statuses |
| `--record FILE.jsonl` | | off — append everything the office shows to a file, only when it changes |
| `--appearance FILE` | `CUBICLE_APPEARANCE` | `~/.cubicle/appearance.json` — where agent looks, photo heads and the logo are saved |
| `--speed N` | `CUBICLE_SPEED` | `60` — replay speed for `--source replay:FILE.jsonl` (60 = an hour a minute) |

URL parameters:

- `?company=PREFIX` opens a specific Paperclip company (for example `?company=MEG`). With several companies, a picker also appears in the header.
- `?layout=auto` (default), `side` or `stack`: `auto` makes the whole office as large as fits both the page's width and the window's height, with the cards below it; `side` fits the office to the window's height and puts the cards beside it; `stack` is the classic narrower page. Also in the ⚙ menu. A big office on a wide screen grows sideways, adding desk wings instead of rows, so it keeps the window's shape.
- `?demo=20` shows a bigger demo office (up to 48 agents).
- `?lang=en`, `tr`, `de`, `es`, `fr`, `zh` or `ar` sets the language (the ⚙ menu's **Language** does the same and is remembered per browser).
- `?demo` shows fake agents.
- `?theme=military&branch=land` picks a theme and its options (listed in [`public/themes/index.json`](public/themes/index.json)). The same choices are in the ⚙ menu, which remembers them per browser and copies a link that carries them, so a kiosk always opens the same way.
- `?kiosk` fills the screen with the office for a TV or a second monitor (run the server with `--redact` if that screen is shared): cards and footer hidden, names and bubbles scale with the screen, cursor hidden. Combined with the auto-updater, a wall display picks up new versions by itself.

## What the office shows

| Status | In the office |
| --- | --- |
| `running` | Sits at its desk, monitor on, typing; bubble shows the task |
| `waiting` | Sits at its desk with a hand up, amber screen — it needs your input or approval. With Paperclip this comes from issues whose review is waiting on the board (for example pending ask-user questions); a busy agent keeps typing but its bubble flashes the issue id, and the header counts how many need you |
| `idle` | Wanders the lounge; says "✓ done" right after finishing a run |
| `error` | Slumped at its desk, red screen, error text on its card |
| `paused` | "zZ" |

## Building

[![Building mode: one floor per project; an agent arrives by the lift, another leaves by it](docs/building.gif)](https://caglarutkuguler.github.io/cubicle/?lang=en&demo=14&building=on)

With **⚙ → Building: a floor per project** (or `?building=on`) the office becomes a building: one floor per project, stacked, each with a name plaque and a lift, standing in a street with faded blocks on either side, under the sky of the real hour, with the company's name on the roof.

- **Lift.** A new session steps out of it; a finished one walks back to it and goes down. The lamp above each door shows the floor at a glance: green while somebody works, amber for a raised hand, red and blinking for an error.
- **Departments.** When the agents of a floor belong to two or more departments, each department gets its own room (four desks; three rooms to a floor; a big department takes several) with its name on the wall and a door by the corridor. One department, or none, stays an open floor.
- **Meeting room.** Every floor has a glass meeting room in the lower right; when a task changes hands, the two agents walk in, talk, and walk out.
- Subagents stay on their parent's floor; a floor holds twelve agents, then the project gets another floor.

The floor comes from the agent's `project` (the Claude Code hook sets it to the session folder's name) and the room from its `department` (`CUBICLE_DEPARTMENT` in the hook's environment); any [feed](docs/FEED.md) can send both. Agents without a project fall back to their source's name; with fewer than two projects there is nothing to stack and the office stays a single room. It is not shown with *Your desk* turned on yet. [Try it](https://caglarutkuguler.github.io/cubicle/?lang=en&demo=14&building=on). The GIF is recorded by [`scripts/record-building.py`](scripts/README.md).

## Themes

[![Cubicle: the same office in six themes](docs/tour.gif)](https://caglarutkuguler.github.io/cubicle/?lang=en&theme=plaza)

[![HD themes: holding, plaza, warehouse, factory, space](docs/themes-hd.png)](https://caglarutkuguler.github.io/cubicle/?lang=en&theme=plaza)

[![Military theme: land, air, naval and joint](docs/theme-military.png)](https://caglarutkuguler.github.io/cubicle/?lang=en&theme=military&branch=joint)

| Theme | What you get |
| --- | --- |
| `pixel` (default) | The classic 16-px pixel-art office |
| `holding` | Walnut-panelled headquarters with the company name on the wall, a boardroom and a city or sea view; suits, skirts and heels |
| `plaza` | A high floor of a glass tower: window wall with a skyline or sea view, white desks, a coffee bar and sofa in the lounge; smart casual, some in skirts and heels |
| `warehouse` | Loading-bay doors, a conveyor that runs faster the more agents work, pallet racks and a forklift; hi-vis vests and hard hats |
| `factory` | A production line (car bodies with robot arms, or bottling) that runs while agents work, an andon tower that shows the office state, coveralls |
| `space` | A base in orbit or on Mars: viewports, holographic consoles, mission clock, a hydroponics garden; mission jumpsuits |
| `military` | HD operations room drawn at 4× resolution. **Land**: olive walls, tactical map with a marker per working agent. **Air**: hangar windows with a passing jet, radar scope, runway safety line. **Naval**: riveted steel deck, portholes, sonar. **Joint**: video wall with all three plus local and UTC clocks, and every agent in the uniform of one service. Rank follows the agent's role (a star for CEO/lead/director, chevrons otherwise); a red beacon turns on while any agent is in error. |

Themes change only how the office is drawn; movement, bubbles, cards and the data the server sends are the same for every theme. A theme is one file in `public/themes/` plus a line in `index.json`, loaded only when chosen; a shared kit draws people, desks, windows and furniture, so a new room is mostly a palette and an outfit. How to write one: [docs/THEMES.md](docs/THEMES.md).

Each card below the office links to the agent's current task when the source provides a link (Paperclip issues do), and shows the agent's spend this month when Paperclip reports one (amber from 80 % of the budget, red at 100 %).

When a Paperclip issue moves from one agent to another, both walk to the lounge table for a few seconds and the one handing over says which issue it passes on.

## Watching closely

[![The agent panel: an agent waiting for your answer, with Answer, Chat and Look & name buttons](docs/panel.png)](docs/panel.png)

- **Click an agent** (or its name on a card) to follow it: the office zooms in, keeps it in the middle, and a panel beside it shows its task, spend and last steps, with buttons for what you can do: ✋ answer, 📄 open the task, ⚠ open the failed run's log, ✎ look and name. The panel stays next to that agent (never on top of it) while you zoom, scroll or drag, and hides while the agent is out of view. Scroll or use the + and − buttons to zoom, drag to look around, double-click or Esc to go back.
- **💬 Chat with an agent** without giving it a task ("how much is left on MEG-12?"): the panel's Chat button opens Paperclip's Agent Chat with that agent over the office. Paperclip ships it as an experiment; turn it on once in Paperclip → Instance settings → Experimental.
- **Errors you can read.** When an agent's last Paperclip run failed, its card and panel show why: the error, its code, the end of the run's stderr and when it happened (with `--redact`, only the code). Issue ids open in the same dialog over the office.
- **Your own names.** The ✎ dialog also takes a name for the agent in Cubicle ("Ayşe from QA" instead of `qa-agent-2`); the card shows the original next to it, and Paperclip keeps its own. Inside Paperclip, a link opens the agent's page to rename it there for real.
- **Read what it asks.** When a Paperclip agent asks you questions (Paperclip's ask-user interactions), it raises its hand; click it and the question opens in a window with its options and their descriptions (the panel's ❓ button opens it again). An approval it asks the board for (a linked approval) opens the same way, with what is asked and its risks, and its ✋ **Approve / reject** button opens Paperclip's own approval page. The office and the cards stay uncluttered.
- **Stuck agents raise their hand too.** Work that Paperclip lists in its blocked inbox (a blocker chain that stopped, a blocker nobody owns, one left in the backlog or cancelled, a review nobody is doing, a decision waiting on the board) puts the agent's hand up with ⛔: its card says in a few words what it waits on, and clicking it shows since when, the task to look at (⛔ **Open the blocker** opens it in Paperclip) and the agent's other stuck tasks. Telegram sends the same, with a link to that task; a reply becomes a comment, which wakes the agent. A decision waiting on you comes first, then the most severe, then the oldest.
- **On a phone** names and bubbles shrink with the office and step aside instead of piling up (who needs you and errors always stay), agents that need you come first among the cards, and the panel opens as a sheet at the bottom.
- **Answer without leaving the office.** When a Paperclip agent is waiting for you or asks the board a question, its card and panel get a ✋ **Answer** button. It opens the issue on Paperclip's own page in a dialog over the office; you answer there as usual, close it, and the office picks up the change. Cubicle itself sends nothing (see [Security notes](#security-notes)). Permission prompts of Claude Code, Codex and Gemini CLI are answered in their terminal.
- **Icons in the bubbles** say what kind of step it is: ✏️ editing, 📖 reading, ▶ running a command, 🔎 searching, 🌐 on the web, 👥 starting a subagent.
- **Last steps.** For Claude Code, Codex and Gemini CLI, each card lists the last few tool calls with how long ago and how long they took.
- **Envelopes** fly from desk to desk when a Paperclip issue changes hands or a session starts a subagent.
- People **walk around desks** and through the doorway instead of through the furniture.
- **Conversations.** Two agents on a break sometimes walk up to each other, stand side by side facing each other and take turns talking about the office itself: work one of them just finished, what the other has next, who is waiting for the board or has just failed, how busy the desks are.
- After an update, a small note links to what changed.

## Tasks you gave: the KPI board

[![The KPI board: open tasks, average progress, done in 7 days, typical time, and each task's progress and expected finish](docs/kpi.png)](https://caglarutkuguler.github.io/cubicle/?lang=en&demo&kpi)

**📊 KPI** in the header opens a board of the tasks a person created in Paperclip (not the ones agents open for each other):

- how many are open, their average progress, how many were finished in the last 7 days (with a 14-day bar chart), the usual time a task takes here, and how many are blocked;
- for each task: who has it, its progress and when it should be done. Progress comes from its subtasks (a task an agent split into five subtasks, three done, is about 60%), or from its status when it has none. The expected time follows the pace so far, or, without subtasks, the usual time a task takes in this company; a task past that time says so.

- when each task started and how long it took, or how long it has been running so far (long ones stand out);
- ▸ opens a task into its subtasks, and each subtask into its own, as a tree with the same columns.

An agent working at its desk shows its task code and when the task should be done (⏱), and the same on its card; hovering the code shows the task's name. The time comes from the task's subtasks (the pace so far) or from how long this agent's finished tasks took.

**💡 Speed-up advice.** The bulb next to an open task reads that task's tree, Paperclip's last thousand runs and its cost summary, and lists what is measurably slowing it down, most pressing first: tasks waiting for your answer or approval, failed runs grouped by cause (the AI provider's usage limit, prompts too large for the system (`E2BIG`), turns that broke off, lost processes), blockers that have themselves stopped, open work nobody is on or nothing has happened to for a day, one agent holding the queue while others are free, subtasks open far longer than similar ones, tasks with many runs that are still open, and a queue in review. Each line names the tasks it is about and what to do.

**Turning advice into a task.** With *Let Cubicle create these tasks in Paperclip* switched on (under the advice; off by default, and switched on only from the computer Cubicle runs on), each piece of advice, or all of it together, can be made into a subtask of the slow task in Paperclip: you pick the agent and priority and can edit the title and text first. It is the second thing Cubicle can write to Paperclip, after Telegram replies, and only when you ask for it. Advice already made into a task shows that task instead of the button while it is open; once the task is done its result (the task's last comment) is shown, and if the problem still shows in the data it can be made into a task again. Advice tasks whose problem no longer shows are listed under *Earlier advice* with their result.

It reads the issues Paperclip already has (every page of them, so a company with more than a thousand issues is counted in full); `?kpi` in a link opens the board directly.

**Without Paperclip.** When Cubicle does not read Paperclip and the CEO task box is on, the board shows the tasks you gave the CEO instead, kept in `~/.cubicle/kpi.json`: each task, and under it the GitHub issues its run opened, with their state from `gh` (queued, a worker on it, a PR in review, waiting for you, closed). A task is done when its issues are closed. Paperclip's tasks can be copied in once, so the history stays: `npx @caglarutkuguler/cubicle kpi-import` (Paperclip running at `http://127.0.0.1:3100`, or give its address).

## Your desk: agents queue for you

[![Your desk in the plaza office: three agents that need you wait in line in front of it](docs/human-desk.png)](docs/human-desk.png)

⚙ **Your desk** (`?human=1`) puts you in the office, at the first desk. An agent that needs you no longer raises its hand at its own desk: it walks over and joins the line in front of yours, so the length of the line is how much is waiting for you. Click yourself to open the first one in line, or, when nobody is waiting, to change your own look (a photo works too).

## Faces, looks and your logo

Every card has a ✎ button. It opens the appearance dialog for that agent:

- **Photo head.** Choose, drop or paste any picture. Drag and zoom it until the face fills the circle (in Chrome with face detection turned on, the circle finds the face by itself). The office then shows that face instead of the drawn head, in every theme.
- **Looks.** Hairstyle and colour, skin, the agent's colour, trousers or a skirt, flat shoes or heels. The HD themes dress people for the room (suits, hi-vis, flight suits); these choices apply on top.

**Pets** (optional, off by default). ⚙ → *Pets* adds a cat 🐈, a dog 🐕, a rabbit 🐇 and/or a robot vacuum 🤖 to the office, one of each you pick, in every theme. They walk around the desks like the agents do and keep to their habits: the cat naps (more at night) or sits by someone who is working, the dog goes and sits by an agent who needs you or trots after one who walks by, the rabbit hops about and nibbles, the robot vacuum cleans its rounds and stops to charge. Click one to say hello. The choice is kept per browser; `?pets=cat,dog` sets it in a link (a kiosk or TV link, or *Copy link* in the ⚙ menu).

The ⚙ menu uploads a **company logo**, which each theme hangs where its wall has room, and exports or imports all of it as one file.

Where it is kept: with the standalone server, in `~/.cubicle/appearance.json` on the machine running Cubicle, so every screen of the office (a TV, a laptop) shows the same faces. Only a browser on that machine can change it. Inside Paperclip, in the browser. Photos are resized to 160 px and never sent anywhere else; ask people before putting their face on a shared screen.

## Alerts, frame rate and video

The ⚙ menu also has:

- **Desktop notification** when an agent starts needing you (a permission prompt, a board question), shown when the Cubicle tab is not in front.
- **Sound**: a short chime when an agent needs you, or also when one finishes or fails. Off by default; browsers only play it after you have clicked the page once.
- **Voice (agents speak)**: the agents say out loud what happens, each in its own voice and pitch. Five switches: *Needs me* ("WebDev needs you: …"), *Starts work* (with the task), *Work done*, *Errors* and *Chats* (what agents say on their break). It uses the browser's own speech (Web Speech API): free, nothing to install, nothing sent by Cubicle. Women speak with a woman's voice and men with a man's: the office goes by what it draws (a skirt, heels, long hair, a bun or a ponytail), and ✎ → *Voice* sets it for an agent; *Women / men* can also make it mixed (every other agent) or everyone the same, and *Woman's voice* / *Man's voice* pick the voices, with ▶ *Try* to hear them. Chrome on Windows offers only the voices Windows has (for Turkish just Tolga, a man's voice) and does not change their pitch; the menu then has *Open in Edge*, which opens the office in Microsoft Edge with the same choices, where natural voices such as Emel (woman) and Ahmet (man) are built in. To keep Chrome, the open-source [NaturalVoiceSAPIAdapter](https://github.com/gexgd0419/NaturalVoiceSAPIAdapter) makes those voices available to every Windows program. When the browser has no voice of that sex for the language, the pitch moves the one it has. A run that comes in already working (a headless worker, a new session) is announced as starting, and one that finishes by leaving, or with a new completion time from the feed, as done. *Speaking voice* picks one voice for all instead. Microsoft Edge has natural voices for many languages, Turkish included; on Windows a language pack adds a voice to every browser. Off by default; kept per browser; `?voice=wait,start,done,err,chat` (or `?voice=all`) sets it in a kiosk link. Some browsers speak only after one click on the page.
- **Frame rate**: automatic (60 fps; 30 on a kiosk with an HD theme; 15 when the system asks for reduced motion), 30 or 15. `?fps=15` sets it in a kiosk link. Drawing an HD office takes about 1.3 to 2.2 ms of script per frame on a laptop; hidden tabs draw nothing.
- **Record a 30 s video**: an MP4 (or WebM) of the office with names and bubbles, ready for a post. Combine it with a [replay](#sources) to get a whole day in 30 seconds.
- **Office animation** and **Agent cards** turn either part of the page off (`?anim=0`, `?cards=0` in a link). With the animation off, nothing moves and the cards become desks: each agent sits at its desk in the current theme, drawn once per update, with the card's details below. Handy on a slow machine or a busy screen.

[![With the animation off, each card shows the agent at its desk: working, or with a hand up when it needs you](docs/desk-cards.png)](docs/desk-cards.png)

## On Telegram (optional)

<img src="docs/telegram.png" alt="The Telegram dialog: bot connected, a QR code to link your phone, the /start code, and one button to open the office on your phone with Tailscale" width="420" align="right">

The standalone server can run a Telegram bot for your office. It tells you when an agent starts needing you, a run fails or work completes, with a link that opens Cubicle on that agent and one to the issue in Paperclip when available, and it answers `/status`, `/waiting`, `/kpi` and `/office`. A *finished* message says what was done: the task with its link, how long the run took, what it said last (its summary or answer), the main task it is part of and how far that has come (e.g. 1 of 3 pieces done, 1 working, 1 queued), and who else is working or waiting.

Setting it up takes three steps, all on the page (⚙ → **📨 Telegram…**, on the computer Cubicle runs on):

1. **Create a bot.** In Telegram, open @BotFather, go to *My Bots* and press *Create a New Bot*. Give it a name and a username ending in `bot`. BotFather sends you a token, a long line like `123456789:AAH…`.
2. **Paste the token** into the box and press Save. Cubicle checks it with Telegram, keeps it in `~/.cubicle/telegram-settings.json` (readable only by you) and starts the bot right away.
3. **Link your chat.** Scan the QR code with your phone, or open the bot in the Telegram app or Telegram Web, and press *Start*. (The *Start Bot* button on a t.me page in the browser does nothing unless the Telegram app is installed on that computer.) Sending the bot the six digits shown, e.g. `/start 123456`, works too. That chat is now linked; the page shows it. Only linked chats get messages or answers. The code stays the same across restarts.

**Choose who can use the bot.** In ⚙ → **📨 Telegram…**, **Allow everyone** is checked by default: anyone with the pairing code can link a chat, just as before. Uncheck it to add or remove people by their numeric Telegram user ID (not their `@username`). Previously linked private chats are also available to add. Only listed users can pair, use commands or receive notifications, and only in private chats; groups are blocked in this mode. An empty list blocks everyone. Changes apply immediately and survive restarts, including when the bot token comes from the environment. Checking **Allow everyone** again keeps the list for later. These settings can only be managed from the computer running Cubicle.

**On your phone.** Links in the messages open on the computer Cubicle runs on until it has an address your phone can reach. Step 5 of the dialog sets that up with [Tailscale](https://tailscale.com) (free), which keeps the office private to your own devices:

1. On the computer, install Tailscale from [tailscale.com/download](https://tailscale.com/download) and sign in (Google, Microsoft or Apple account).
2. On the phone, install *Tailscale* from the App Store or Google Play, sign in with the same account and allow the VPN.
3. In the dialog press **Check again**, then **Open the office on my phone**. Cubicle finds the computer's Tailscale name itself, runs `tailscale serve --bg --http 3200 http://127.0.0.1:3200` once, and from then on the links use `http://<computer>.<tailnet>.ts.net:3200`. The dialog shows the address and a QR code to try it.

Cubicle stays bound to 127.0.0.1. Requests that come through such a proxy are never treated as "this machine": the phone sees the office, not the settings or the pairing code. While Paperclip runs on 127.0.0.1 only, it cannot open on the phone: messages and the office page there leave out the Paperclip links and buttons (instead of opening blank pages), and you answer by replying in Telegram. To open Paperclip on the phone too, it must accept the Tailscale name (`npx paperclipai allowed-hostname <computer>.<tailnet>.ts.net`) and be served the same way; Cubicle then takes its address from `--paperclip-public-url`. In Paperclip's default `local_trusted` mode anyone who can reach it acts as the board, so do this only on a tailnet with your own devices. `--public-url` sets the address from the command line instead. For a server without a browser, the token can also come from the environment: `CUBICLE_TELEGRAM_TOKEN=…`; Cubicle then prints a `/start 123456` line to send to the bot.

**Turn notifications off and on.** ⚙ → 🛠 Cubicle settings → *Telegram* → **Send notifications to Telegram** (`telegram.notify: false` in `~/.cubicle/settings.json`) stops everything the bot sends by itself: agents waiting for you, failures, completed work, decisions from the task box and GitHub, new versions. The linked chats get one message saying so, and another when it is turned back on; nothing missed meanwhile is replayed (`/waiting` shows who is waiting). The bot keeps answering commands, and `/status` says notifications are off.

**Choose what reaches you.** `/mute WebDev` stops alerts for one agent (`/unmute WebDev` brings them back, `/mute` lists who is muted); `/alerts questions` sends only agents that need you, `/alerts failures` only failed runs and errors, `/alerts all` includes both plus completed work (or just `/questions`, `/errors`, `/all`). Each linked chat keeps its own choice; new chats default to all alerts.

**Completed work.** Successful Paperclip runs and new feed `completedAt` timestamps produce one completion alert. Feeds without that field use an observed running-to-idle transition. Existing completions are not announced at startup, and changing a chat's filter or unmuting an agent does not replay completions it skipped. Completion alerts follow the same per-chat filters, muted agents and access restrictions as other alerts.

**One at a time.** With replies on, agents waiting for you come one by one: only the first is sent, and each of its questions arrives as its own message. Just write your answer (the option's number or your own words); when the issue's last question is answered, all answers go to Paperclip as one comment and the next agent comes. `/skip` moves on, `/waiting` lines up everyone waiting now. The queue survives restarts, and something answered in Paperclip meanwhile drops out of it.

**Questions in the message.** When the agent asks questions, the message carries them with numbered options; reply with a number to pick that option, or write your own answer. An approval the agent asks for comes with its summary, its risks and a link to approve or reject it in Paperclip.

**Answering from Telegram.** With the last switch in the dialog (or `--telegram-replies`), replying to a "needs you" message (or `/answer MEG-12 your text`) posts your text as a comment on that Paperclip issue, with the Paperclip key or as the board in Paperclip's local mode. It is the one thing Cubicle can write to Paperclip, and it is off unless you turn it on. For full conversations and Paperclip's own question forms on Telegram, Paperclip has a Telegram connection of its own (Connectors → Chat); give it a separate bot, because a bot's messages can be read by one program only.
<br clear="right">

## Sources

**Paperclip.** Cubicle proxies a few read-only endpoints (`/api/health`, `/api/companies`, `/api/companies/:id/agents|issues|heartbeat-runs`; for runs only the latest 60, and only their status, error code, error text and the end of stderr) and maps Paperclip's agent status and open issues onto the office. Any adapter Paperclip supports — Claude Code, Codex, Cursor, HTTP agents — shows up, because the status comes from Paperclip itself.

The default `local_trusted` mode needs no key. For an authenticated or remote Paperclip, give Cubicle an API key; it is sent as `Authorization: Bearer …` on the forwarded requests only:

```bash
PAPERCLIP_URL=https://paperclip.example.com PAPERCLIP_TOKEN=pcp_… npx @caglarutkuguler/cubicle
# or keep it in a file only you can read
npx @caglarutkuguler/cubicle --paperclip https://paperclip.example.com --token-file ~/.config/cubicle/paperclip-token
```

Use a board API key with the narrowest read-only scope Paperclip lets you create; an agent key also works but only sees that agent's company. There is no `--token` flag on purpose, because command-line flags are visible in the process list. With systemd, put `PAPERCLIP_TOKEN=…` in a `chmod 600` file and point `EnvironmentFile=` at it (see `examples/systemd/cubicle.service`).

**Claude Code.** A hook script ([`bin/cubicle-hook.js`](bin/cubicle-hook.js)) runs on Claude Code's own hook events and rewrites `~/.cubicle/claude-code.json`. Tool calls put the character at its desk, permission prompts raise its hand, `Stop` sends it to the lounge. Subagents started with the Agent (Task) tool get their own character next to the session (thanks @omeruyanik03). Setup and privacy notes: [`examples/claude-code/README.md`](examples/claude-code/README.md).

**Codex CLI and Gemini CLI.** The same hook, installed with `install-hooks codex` or `install-hooks gemini`, writes `~/.cubicle/codex.json` or `~/.cubicle/gemini.json`; read them with `--source codex` or `--source gemini`. Codex uses Claude Code's hook events (trust them once with `/hooks` in Codex); Gemini's are mapped onto them. Both were checked end to end with the real CLIs (Codex 0.159, Gemini CLI 0.61). See [`examples/codex/`](examples/codex/) and [`examples/gemini/`](examples/gemini/).

**GitHub Copilot.** [`examples/github-copilot/`](examples/github-copilot/) includes a read-only Desktop session exporter (`github-copilot-desktop.json`) and a terminal CLI hook (`github-copilot.json`). Both write under `~/.cubicle/`, one character per local session. Point `--source` at the appropriate file, or include its full path alongside other sources. Existing offices must also add that source to their running service or feed collector. See the example README for setup and limitations.

**Replay.** `--record day.jsonl` saves what the office shows whenever it changes. `--source replay:day.jsonl --speed 60` plays it back an hour a minute, looping, with the replayed time in the header: a whole working day in a few minutes, for a demo or a wall screen.

**Codex Desktop and existing CLI sessions.** The optional
[session-file observer](examples/codex-sessions/) exports local JSONL histories
without installing hooks. It labels Desktop and CLI separately; see its README
for the limits of inferring status from logs.

**Several at once.** `--source paperclip,claude-code,./other.json` puts every source in the same office. Each source keeps its own block of desks, so agents don't shuffle when a session starts or ends, and if one source goes down the others keep showing while the header names the one that is unreachable.

**Grok CLI.** A passive hook example handles Grok's event fields, cancellations and
permission notifications. Setup and limitations: [`examples/grok/`](examples/grok/).

**Feed.** Any process can write `{ "company": "…", "agents": [{ "id", "name", "role", "status", "task", "error" }] }` to a file or serve it over HTTP. Full spec with status aliases: [`docs/FEED.md`](docs/FEED.md). A sample is in [`examples/feed.json`](examples/feed.json).

**Antigravity Desktop and CLI (agy).** A passive [hook example](examples/agy/)
writes a shared local feed, labels Desktop and CLI conversations separately, and
tracks invocation, stop, failure and background-work events. See its README for
setup, privacy and permission-detection limits.

## Inside Paperclip

[![Cubicle as a Paperclip plugin](docs/paperclip-plugin.png)](docs/paperclip-plugin.png)

The same npm package is also a Paperclip plugin. Install it once and every company gets a **Cubicle** entry in the sidebar:

```bash
npx paperclipai plugin install @caglarutkuguler/cubicle
```

- Nothing else to run: Paperclip serves the office page from the plugin, and the page reads the same three endpoints as the standalone proxy (companies, agents, open issues), on Paperclip's own origin with your own session. It only ever sends `GET` requests. The plugin asks Paperclip for three capabilities, all UI only (`ui.sidebar.register`, `ui.page.register`, `ui.dashboardWidget.register`); its worker answers Paperclip's lifecycle calls and nothing else.
- Themes, the ⚙ menu, faces and "needs you" work the same. Task ids link to the issue inside Paperclip.
- A **dashboard widget** puts a small live office on Paperclip's dashboard; clicking it opens the page.
- **New tab** (top right of the page) opens the whole office, cards and ⚙ menu included, in a browser tab of its own; issue links there open in another tab so the office stays put.
- **Kiosk / TV** next to it opens the office full screen at a Paperclip URL, so a wall display needs only a browser signed in to Paperclip.
- Update to the latest version with Paperclip's upgrade endpoint (instance admins; no key needed in the default `local_trusted` mode): `curl -X POST http://127.0.0.1:3100/api/plugins/caglarutkuguler.cubicle/upgrade`. When a version asks for a new capability (0.11 adds the dashboard widget), Paperclip refuses the upgrade; install it again instead, which keeps the plugin's id and your kiosk links: `npx paperclipai plugin uninstall caglarutkuguler.cubicle && npx paperclipai plugin install @caglarutkuguler/cubicle`. Remove with `npx paperclipai plugin uninstall caglarutkuguler.cubicle`.
- Hacking on it: `npx paperclipai plugin install /path/to/your/cubicle/clone` installs from a checkout.

Differences from the standalone server: `--redact` and the proxy's field filtering don't apply (the page talks to Paperclip directly, as the signed-in user, who can already see everything it shows), and Claude Code sessions or feeds are not mixed in; run the standalone server for those.

## How it compares

Cubicle is one of several pixel offices for AI agents, all inspired by [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents). They optimise for different things:

| | Cubicle | [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents) | [Agent Pixels](https://github.com/gcampton/Agent-Pixels) | [agents-in-the-office](https://github.com/gukosowa/agents-in-the-office) |
| --- | --- | --- | --- | --- |
| Works with | Paperclip, Claude Code, Codex CLI, Gemini CLI, any JSON feed | Claude Code | Paperclip | Claude Code, Gemini CLI |
| Runs as | Paperclip plugin, or standalone page (`npx`, systemd, kiosk) | VS Code extension or `npx` browser app | Paperclip plugin | Standalone app |
| Setup | One command, nothing to build (also as a plugin) | Marketplace install; build from source to hack on it | Build against the Paperclip plugin SDK | See its README |
| Access to your agents | Read-only by design (GET allowlist) | Watches local Claude Code sessions | Inside Paperclip | Watches local sessions |
| Shows "needs you" | Yes: permission prompts, board questions | Yes: waiting for approval | Not listed | Yes: approval alerts |
| Office editor, art | Fixed room, programmer art | Layout editor, furniture and character assets, pets | 80+ characters, multi-room views | Tile map editor, sound packs |

**Pick Cubicle** if you want something you can trust to run next to production agents (it can only read), that starts in seconds with no build, or that shows Paperclip and Claude Code in one place. **Pick another one** if you want to design your office, richer art, or tighter editor integration.

## Staying up to date

- **You hear about new versions.** The standalone server asks npm for the latest version about 20 seconds after it starts and every 6 hours. When there is a newer one, the page shows it in the corner with a *What's new* link and the command that updates this install (`npx @caglarutkuguler/cubicle@latest`, `npm install -g @caglarutkuguler/cubicle@latest`, or `git pull` for a clone), and a linked Telegram chat gets one message per version. After an update the page and Telegram say so once. The request is a plain `GET` of the package's version from registry.npmjs.org, carrying nothing about your office; `--no-update-check` (or `CUBICLE_UPDATE_CHECK=0`) turns it off.
- **Install it with one click.** On the computer Cubicle runs on, the box has **⬆ Update now**: Cubicle gets the new version (a fast-forward `git pull` in a clone, `npm install -g` for a global install, or `npx` otherwise), lets go of its port and starts again on it, and the page reloads. Run as a service (systemd, launchd), it steps aside and the service starts the new version. From Telegram, send `/update`. If it cannot update from here, it shows the command instead.
- **Or let it update itself.** Start it with `--auto-update` (e.g. `npx @caglarutkuguler/cubicle --auto-update`): Cubicle then runs under a small supervisor that, when a new version is out, starts it (through `npx`, or after a fast-forward `git pull` in a clone) in place of the old one; open pages reload themselves. If the new version cannot start, it goes back to the one that ran before. A clone with local edits is left alone.
- **As a Paperclip plugin**, the office page checks npm at most twice a day and offers **⬆ Update now**, which runs Paperclip's own plugin upgrade (it needs an instance admin, and runs only when you click it). If Paperclip refuses (not an admin, or the new version asks for a new capability), the box shows the command to run instead: `npx paperclipai plugin upgrade caglarutkuguler.cubicle`.

## Settings

**⚙ → 🛠 Cubicle settings**, on the computer Cubicle runs on, changes `~/.cubicle/settings.json` (or `CUBICLE_SETTINGS`): the language of alerts and messages, starting Cubicle with every Claude session (`autostart`, with the `port` and `sources` it starts on), the Paperclip links, agents and advice tasks, and the CEO task box (`dispatch`: folder, model, budget, allowed tools, instructions). With the task box on, the CEO is also the **first responder**: an agent that stops with an error is handed to it with the error, its task and last steps; it retries, relaunches or fixes the work, and only when it cannot does it ask you (a decision on the page and in Telegram, whose failure message says the CEO is on it). Each failure goes to it once, at most twice per agent in 6 hours and 6 times an hour; the CEO's own failures come to you. Turn it off with *When an agent fails, the CEO tries to fix it first* (`dispatch.fixFailures: false`). It also shows what this Cubicle runs with: version, address, sources and how it updates. Changes apply at once; autostart applies from the next Claude session. The address, the sources it watches now and the update mode come from its command line or service. Telegram notifications are switched off and on here (*Send notifications to Telegram*, `telegram.notify`); setting up the bot has its own dialog (⚙ → 📨 Telegram…); looks, theme, layout, language and sounds are per browser in the ⚙ menu.

## The work queue on GitHub

If your agents work from GitHub issues labelled `agent:ready`, `agent:working`, `agent:review`, `agent:blocked-human` and `agent:failed` (as the worker scripts in `~/agents` do), Cubicle reads them with the `gh` CLI signed in on this computer, from the repos in ⚙ → 🛠 Cubicle settings → GitHub (`github.repos`, or by default those in `~/agents/repos.conf`). The header shows **📥 n**: the work that waits for you (a decision, a failure, a PR to review); when no agent is working while work waits for you it turns into **💤 n waiting for you**, and Telegram says so too, at most every 4 hours. A click lists everything, grouped, with links to the issues and PRs and their CI. Telegram also tells you when an issue becomes blocked on you or fails.

With **The CEO reviews PRs whose CI passed and merges them** (`github.autoMerge`, needs the task box), each PR in review goes to the CEO once per commit: a green one to review (with the code- and security-review subagents) and merge, a red or conflicting one to send back to a worker with what to fix. Anything risky or unclear comes to you as a decision; a PR without CI stays with you.

A decision waiting on GitHub (`agent:blocked-human`) need not send you to GitHub: with the task box on, the CEO reads the issue and prepares it (what it is about, what to do step by step, with any command in a code block, its recommendation, and the question with its options). In the 📥 list the item gets **✋ Decide**, which opens it in Cubicle; your answer goes back to the CEO, which carries it out on GitHub (`github.briefs: false` turns this off).

## Run it as a service (Linux / WSL)

systemd user units are in [`examples/systemd/`](examples/systemd/): `cubicle.service` (Paperclip, port 3200), `cubicle-claude.service` (Claude Code, port 3201), and an optional updater.

```bash
git clone https://github.com/caglarutkuguler/cubicle.git ~/cubicle
mkdir -p ~/.config/systemd/user
cp ~/cubicle/examples/systemd/*.service ~/cubicle/examples/systemd/*.timer ~/.config/systemd/user/
# edit ExecStart in cubicle*.service to point at your node binary (`command -v node`)
systemctl --user daemon-reload
systemctl --user enable --now cubicle.service cubicle-claude.service
```

**Stay up to date automatically.** `cubicle-update.timer` fast-forwards the clone every 10 minutes and restarts the running Cubicle services when something changed; open browser tabs reload themselves within a minute. It never touches a clone with local edits.

```bash
# link instead of copying, so updates to these two units arrive with the clone
systemctl --user link ~/cubicle/examples/systemd/cubicle-update.service ~/cubicle/examples/systemd/cubicle-update.timer
systemctl --user enable --now cubicle-update.timer
journalctl --user -u cubicle-update.service   # what it did
```

For automatic startup at macOS login, see the [LaunchAgent example](examples/launchd/).

## Security notes

- Cubicle binds to `127.0.0.1` by default. Keep it that way unless you put it behind your own authentication, because anyone who can reach it can see your agent names, statuses and task titles.
- Telegram is off unless a bot token is set; the token is read only from the environment or a file. With `--telegram-replies`, a reply from a linked chat becomes a comment on a Paperclip issue, only when asked for.
- Turning KPI advice into a task is off unless switched on from the machine Cubicle runs on (it is saved in `~/.cubicle/settings.json`). Then `POST /api/cubicle/tasks` creates one subtask under an existing issue, for an agent of the same company, and nothing else; it takes JSON with the Cubicle header and no foreign `Origin` only, and is refused with `--redact`. These two (Telegram replies and advice tasks) are the only writes to Paperclip Cubicle can make.
- Apart from those two, only `GET` and `HEAD` are accepted, with one more exception: `PUT /api/appearance` saves the office's own appearance file (looks, photo heads, logo). It is accepted only from the machine Cubicle runs on, only as JSON with a Cubicle header and no foreign `Origin`, so another website or another computer on the network cannot change it. Everything else gets `405`; nothing ever writes to your agent system. The ✋ **Answer** dialog is Paperclip's own issue page in a frame, loaded with your own Paperclip sign-in: an answer written there is sent by Paperclip's page, exactly as in a separate tab, never by Cubicle or its proxy. In Paperclip mode only the endpoints above are forwarded and any other `/api/` path gets `403`. In feed mode the only upstream request is a `GET` to the configured file or URL.
- Only the fields the page draws leave the server: Paperclip descriptions, adapter and workspace settings, run logs and closed issues are dropped by the proxy. With `--redact`, task titles, commands, error text and stderr are dropped too, so a kiosk on a shared screen (or anyone who can reach its port) sees issue ids, tool names and statuses only.
- A Paperclip API key is added by the proxy and never sent to the browser. The browser's own cookies and `Authorization` header are never forwarded upstream. If you bind to anything other than loopback while a key is set, Cubicle prints a warning at startup: everyone who can reach the port can read what the key can read.
- Update checks are one `GET` to registry.npmjs.org for Cubicle's latest version (off with `--no-update-check`). As a Paperclip plugin, **⬆ Update now** calls Paperclip's plugin upgrade, only when clicked and only for an instance admin.
- The Claude Code hook never touches the network and stores only session id, directory name, status and a short summary of the current tool call.

## How it works

`bin/cubicle.js` serves `public/index.html` and either proxies the allowed Paperclip endpoints or serves the feed at `/api/feed`. The page polls every 4 seconds and draws everything, including characters, furniture and the day/night windows, on a canvas 22 tiles wide (352 office pixels, taller when there are more agents) with plain shapes. HD themes draw the same office on a canvas 4× larger.

## Contributing

Issues and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) for the few ground rules (zero dependencies, read-only). Look for issues labelled [good first issue](https://github.com/caglarutkuguler/cubicle/labels/good%20first%20issue). Ideas: new themes (one file each; see [docs/THEMES.md](docs/THEMES.md)), more UI languages, adapters for other agent runtimes (write a feed, send a PR with an example), optional sound cues, a company logo on the wall, and per-agent appearance.

## Releasing

Versions are published to npm by [`.github/workflows/release.yml`](.github/workflows/release.yml) with npm trusted publishing, so no npm token exists anywhere and every version carries a provenance attestation.

```bash
npm version patch            # or minor / major: bumps package.json, commits, tags vX.Y.Z
node scripts/sync-plugin.js  # the Claude plugin gets the same hook and version (the tests check it)
git push --follow-tags       # CI tests, publishes to npm, creates the GitHub release with cubicle.plugin
```

## Credits

Inspired by the idea behind [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents) by Pablo De Lucca. Cubicle is an independent implementation and uses no code or assets from it.

Cubicle is a community project and is not affiliated with or endorsed by Paperclip Labs or Anthropic.

## License

[MIT](LICENSE)

---

### Türkçe

**[▶ Canlı demoyu deneyin](https://caglarutkuguler.github.io/cubicle/?lang=tr)**: kurulum gerekmez, tarayıcıda sahte ajanlarla çalışır.

**Cubicle**, AI ajanlarınızı canlı bir pixel ofiste gösterir: [Paperclip](https://github.com/paperclipai/paperclip) ve Claude Code hazır gelir; başka sistemler küçük bir [JSON feed](docs/FEED.md) ile bağlanır. Çalışan ajan masasına oturup yazar ve başının üstünde görevi görünür; sizi bekleyen ajan elini kaldırır; işi biten ajan dinlenme alanına döner; hata alan ajanın ekranı kırmızı yanar.

Paperclip içinde eklenti olarak: `npx paperclipai plugin install @caglarutkuguler/cubicle` komutundan sonra Paperclip menüsünde **Cubicle** sayfası açılır; ayrı bir sunucu gerekmez. Bağımsız kurulum: `npx @caglarutkuguler/cubicle` (Paperclip) veya `npx @caglarutkuguler/cubicle --source claude-code` (Claude Code) çalıştırın ve <http://127.0.0.1:3200> adresini açın. Kurmadan denemek için: [canlı demo](https://caglarutkuguler.github.io/cubicle/?lang=tr). Ofis varsayılan olarak hem sayfa genişliğine hem pencere yüksekliğine sığacak en büyük boyutta görünür, kartlar altında durur (⚙ menüsünde **Yerleşim**: otomatik, yan yana ya da kartlar altta); çok ajanlı ofis geniş ekranda yana doğru büyür, sıra eklemek yerine yeni masa kanatları açar. Arayüz tarayıcı diline göre Türkçe açılır; dil ⚙ menüsündeki **Dil** seçeneğinden ya da `?lang=tr` ile değiştirilir, HD temalardaki duvar yazıları da bu dile uyar. ⚙ menüsünden klasik piksel ofis ya da HD temalar seçilebilir: holding, plaza ofisi, depo, fabrika, uzay üssü ve askerî (Kara, Hava, Deniz veya Müşterek Kuvvetler); aynı seçim `?theme=military&branch=land` gibi bir linkle de yapılır. Her ajan kartındaki ✎ düğmesiyle ajana bir fotoğraftan kesilen gerçek bir yüz, saç modeli, etek ya da topuklu ayakkabı verilebilir; ⚙ menüsünden şirket logosu yüklenir, bir ajan sizi beklediğinde masaüstü bildirimi ve ses açılabilir, ofisin 30 saniyelik videosu kaydedilebilir. Claude Code için en kolay kurulum Claude eklentisi: Claude Code'da (terminal ya da Claude masaüstü uygulamasının Code sekmesi) `/plugin marketplace add caglarutkuguler/cubicle`, ardından `/plugin install cubicle@cubicle` yazılır (terminal kullanmadan: Code sekmesinde Claude'a *caglarutkuguler/cubicle adresindeki Cubicle eklentisini kur* deyip komuta izin verin, yeni bir oturumda *Cubicle'ı aç* deyin; Node.js 18+ gerekir); `/cubicle` ofisi açar, çalışmıyorsa başlatır, istenirse her Claude oturumunda kendiliğinden başlamasını (autostart) açar. Yeni sürüm çıkınca sayfanın köşesinde ve Telegram'da haber verilir, bu kurulumu güncelleyen komutla birlikte; Cubicle'ın çalıştığı bilgisayarda kutudaki ⬆ **Şimdi güncelle** yeni sürümü tek tıkla kurup Cubicle'ı yeniden başlatır, Telegram'dan `/update` da aynısını yapar; `--auto-update` ile başlatılan Cubicle yeni sürüme kendisi geçer (`--no-update-check` kontrolü kapatır), Paperclip eklentisinde ⬆ **Şimdi güncelle** Paperclip'in kendi eklenti güncellemesini çalıştırır. Takılan işler de görünür: Paperclip'in engellenen işler kutusundaki bir iş (beklediği zincir durmuş, engelleyen işin sahibi yok, iş beklemede ya da iptal edilmiş, inceleyen yok, yönetimin kararı bekleniyor) ajanın elini ⛔ ile kaldırır; kartında neyi beklediği yazar, tıklayınca ne zamandır durduğu, bakılacak iş (⛔ **Engeli aç** onu Paperclip'te açar) ve ajanın takılı diğer işleri görünür; Telegram da aynısını bağlantısıyla gönderir. Sizi bekleyen ya da yönetime soru soran bir Paperclip ajanının kartında ✋ **Yanıtla** düğmesi çıkar: Paperclip'in kendi iş sayfası ofisin üstünde bir pencerede açılır, yanıt oradan verilir; Cubicle kendisi hiçbir şey göndermez. Ajan yönetimden onay istiyorsa (bağlı onay) ajana tıklayınca istenen şey ve riskleri bir pencerede görünür; ✋ **Onayla / reddet** düğmesi Paperclip'in kendi onay sayfasını açar. Telegram mesajı da onayın özetini, risklerini ve onay sayfasının bağlantısını içerir. Bir ajana tıklayınca açılan panel ajanın hep yanında durur; yapılabilecekler düğme olarak görünür (Yanıtla, İşi aç, Çalıştırma kaydını aç, Görünüm ve ad). Son çalıştırması başarısız olan ajanın kartında hata mesajı, kodu ve çıktının sonu gösterilir. ✎ penceresinden ajana yalnızca Cubicle'da görünen bir ad verilebilir. Panelin 💬 **Sohbet** düğmesi, görev vermeden ajanla konuşmak için Paperclip'in Agent Chat'ini ofisin üstünde açar (Paperclip → Instance settings → Experimental'dan bir kez açılmalı). Başlıktaki **Paperclip ↗** Paperclip'i kendi sekmesinde açar; **📊 KPI**, bir kişinin verdiği görevlerin ilerlemesini (alt görevlerden), başlangıç tarihlerini, ne kadar sürdüklerini ya da ne zamandır sürdüklerini, tahmini bitiş zamanlarını, 7 günde bitenleri ve tipik bitirme süresini gösterir; ▸ ile her görev alt görevlerine ağaç olarak açılır. Açık görevin yanındaki 💡 görevi yavaşlatan ölçülebilir nedenleri sıralar (sizi bekleyen onay ve sorular, sağlayıcı kullanım sınırı ya da çok büyük istem (E2BIG) gibi tekrar eden hatalar, durmuş blokajlar, sahipsiz ya da hareketsiz işler, tek ajana yığılan iş, uzun süren ve çok çalıştırılan alt görevler) ve ne yapılacağını yazar. Tavsiyenin altındaki *Cubicle bu görevleri Paperclip’te açabilsin* seçeneği (varsayılan kapalı, yalnızca Cubicle’ın çalıştığı bilgisayardan açılır) açılınca her tavsiye ya da hepsi birlikte, ajanı ve önceliği seçilerek yavaş görevin alt görevi olarak Paperclip’te açılabilir; açık görevi olan tavsiyede düğme yerine o görev görünür, görev tamamlanınca sonucu (son yorumu) yazılır, sorunu kalmayan tavsiyeler *Önceki tavsiyeler* altına iner. Masasında çalışan ajanın üzerinde görev kodu ve tahmini bitiş saati (⏱) görünür; kodun üzerine gelince görevin adı çıkar. ⚙ menüsündeki **Seslendirme** ile ajanlar olanları sesli söyler, her biri kendi sesi ve tonuyla; *Bekleyenler*, *İşe başlayanlar*, *İşi bitenler*, *Hatalar* ve *Sohbetler* ayrı ayrı açılır. Kadın ajanlar kadın, erkek ajanlar erkek sesiyle konuşur (ofisteki görünüşe göre ya da ✎ → *Ses* ile seçilir; ⚙ → *Kadın / erkek* ile karışık ya da herkes aynı da yapılabilir, *Kadın sesi* / *Erkek sesi* ile ses seçilir, ▶ *Dene* ile dinlenir; Chrome'da Türkçe kadın sesi yoktur, menüdeki *Edge'de aç* ofisi aynı ayarlarla Edge'de açar, orada Emel vardır). Tarayıcının kendi ses motoru (Web Speech API) kullanılır: ücretsizdir, kurulum gerektirmez, Cubicle hiçbir yere bir şey göndermez. Doğal Türkçe sesler Microsoft Edge'de var; Windows'ta Türkçe dil paketi de bir ses ekler. Linkte `?voice=wait,start,done` ya da `?voice=all` ile de açılır. ⚙ menüsündeki **Evcil hayvan** satırından ofise isteğe bağlı bir kedi 🐈, köpek 🐕, tavşan 🐇 ya da robot süpürge 🤖 eklenir (her temada): kedi uyuklar ya da çalışan birinin yanına oturur, köpek sizi bekleyen ajanın yanına gidip oturur ya da yürüyen birinin peşine takılır, tavşan zıplayıp ot kemirir, robot süpürge tur atıp şarja girer; üstlerine tıklayınca selam verirler. Seçim tarayıcıda saklanır, `?pets=cat,dog` ile linke de yazılır. Paperclip kullanılmıyorsa ve görev kutusu açıksa **📊 KPI**, CEO'ya verdiğiniz görevleri ve her birinin GitHub'da açtığı işleri (durumlarıyla) gösterir; `~/.cubicle/kpi.json` dosyasında tutulur, Paperclip'teki eski görevler `npx @caglarutkuguler/cubicle kpi-import` ile bir kez aktarılır. ⚙ menüsündeki **İnsan masası** açılırsa siz ilk masada oturursunuz ve sizi bekleyen ajanlar el kaldırmak yerine masanızın önünde sıraya girer. İsteğe bağlı Telegram botu ⚙ → **📨 Telegram…** penceresinden üç adımda kurulur: @BotFather'da *My Bots → Create a New Bot* ile bot oluşturulur, verdiği token pencereye yapıştırılır, penceredeki QR kodu telefonla okutulur (ya da bot Telegram uygulamasında veya Telegram Web'de açılır) ve *Başlat*'a basılır; olmazsa bota penceredeki `/start 123456` mesajı gönderilir. Bağlantıların telefonda da açılması için bilgisayara (tailscale.com/download) ve telefona (App Store / Google Play) ücretsiz Tailscale kurulup aynı hesapla girilir; pencerenin 5. adımındaki **Ofisi telefonumda aç** düğmesi bilgisayarın Tailscale adresini kendisi bulur ve bağlantıları o adrese çevirir. Bot bir ajan sizi beklediğinde ya da çalıştırma hata verdiğinde Cubicle ve Paperclip bağlantılarıyla mesaj atar, `/status`, `/waiting`, `/kpi` komutlarını yanıtlar; `--telegram-replies` açıksa mesaja verdiğiniz yanıt Paperclip'teki işe yorum olarak yazılır. Bildirimler ⚙ → 🛠 **Cubicle ayarları** → *Telegram* bölümündeki **Telegram’a bildirim gönder** ile kapatılıp açılır: kapalıyken bot kendiliğinden mesaj göndermez (bekleyen ajanlar, hatalar, biten işler, kararlar, yeni sürümler), bağlı sohbetlere bir kez haber verilir; komutlar (`/status`, `/waiting`) çalışmaya devam eder, yeniden açılınca kaçanlar tekrar gönderilmez. GitHub'daki iş kuyruğu (`agent:ready/working/review/blocked-human/failed` etiketleri, `gh` ile okunur) başlıkta **📥 n** olarak görünür: sizi bekleyen kararlar, hatalar ve incelenecek PR'lar; hiçbir ajan çalışmazken iş sizi bekliyorsa **💤 n iş sizi bekliyor** olur ve Telegram'dan da haber verilir. *CEO, CI'ı geçen PR'ları inceleyip birleştirsin* açıksa yeşil PR'ları CEO inceleyip birleştirir, kırmızı ya da çakışanları düzeltilmek üzere bir işçiye geri gönderir. Karar bekleyen bir iş (`agent:blocked-human`) için CEO işi okuyup kararı hazırlar: ne olduğu, adım adım yapılacaklar, önerisi ve seçenekleriyle soru. 📥 listesindeki **✋ Karar ver** bunu Cubicle'da açar; cevabınızı CEO GitHub'da uygular. ⚙ → 🛠 **Cubicle ayarları** (yalnızca Cubicle'ın çalıştığı bilgisayarda) `~/.cubicle/settings.json` dosyasını sayfadan değiştirir: bildirim ve mesajların dili, her Claude oturumuyla otomatik başlatma (port ve izlenecek kaynaklarla), Paperclip bağlantıları, ajanları ve tavsiye görevleri, CEO görev kutusu (klasör, model, bütçe, izinli araçlar, talimatlar; görev kutusu açıkken hata verip duran bir ajan önce CEO'ya gider, CEO işi yeniden dener ya da düzeltir, çözemezse karar size sorulur, Telegram'daki hata mesajı da CEO'nun müdahale ettiğini söyler); çalışan Cubicle'ın sürümünü, adresini, kaynaklarını ve güncelleme biçimini de gösterir. ⚙ menüsündeki **Ofis animasyonu** ve **Ajan kartları** seçenekleriyle iki bölümden biri kapatılabilir; animasyon kapalıyken kartlar, her ajanı temaya uygun masasında oturur hâlde gösteren sabit masa kartlarına dönüşür.
