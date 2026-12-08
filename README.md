# Urvashi Theatres: Rio's Claude agent team

A team of Claude Code agents that works for Rio across every project and every device.

## Who's who

Two separate branches, each reporting straight to Rio:

**Branch 1: personal side**

| Agent | Role |
|---|---|
| **Ambaan** (`ambaan`) | Rio's right hand. Keeps life in balance (family, girlfriend, passions, learning, eating, sleep, exercise), plans days and weeks, gets personal things done. |
| **Dr. Sunny** (`dr-sunny`) | Health and wellbeing, under Ambaan. Healthy-living coach plus private check-ups from your email, calendar and Drive (read-only). Wellbeing guidance, **not diagnosis or medical advice**. |

**Branch 2: work side**

| Agent | Role |
|---|---|
| **Shaji Pappan** (`shaji-pappan`) | CEO. Work priorities and big work decisions. Reports to Rio. |
| **Joy Thakkolkaran, "Punnyalan"** (`punnyalan`) | Business Director |
| **Ranga Annan** (`ranga-annan`) | Technology Officer, under Punnyalan |
| **Mukundan Unni** (`mukundan-unni`) | Career Director |

## How it works

- **Personal things:** talk to Ambaan (`claude --agent ambaan`). He brings in Dr. Sunny for health.
- **Work things:** talk to Shaji Pappan (`claude --agent shaji-pappan`). He brings in his directors.
- **The branches stay apart.** Neither side asks or directs the other, and neither opens the other's folders. If something crosses over, they tell you and you decide.
- You can talk to anyone directly: "ask Mukundan Unni to review my CV".
- The team **makes everyday decisions for you** and writes each one in the *Decisions Log*. They **ask you first** before spending money, sending messages to anyone, sharing files, signing up for things, or anything hard to undo.
- One limit of Claude Code: only the agent running the main conversation can call other agents. So whoever you start the session with does the handing-off; the others send back short briefs.

## The workspace: Urvashi Theatres (Google Drive)

```
Urvashi Theatres/
  00 Start Here
  Shared (both branches)/
    Decisions Log                  every decision made for you, with how to undo it
    Inbox from Rio/                drop files here for the team
  Branch 1 - Personal (Ambaan)/
    Ambaan (Head of Branch)/
    Health and Wellbeing Department/
      Dr. Sunny - Head of Health and Wellbeing/      (private)
  Branch 2 - Work (Shaji Pappan)/
    Shaji Pappan (CEO)/
    Business Department/
      Joy Thakkolkaran (Punnyalan) - Business Director/
      Technology Department/
        Ranga Annan - Technology Officer/
    Career Department/
      Mukundan Unni - Career Director/
```
Every person's folder has a Notes doc and a Reports folder.

The agents use the **Google Drive connector** to work there, so make sure Google Drive (and Google Docs) are connected in Claude (Settings > Connectors). If a session has no Drive access, they fall back to `~/claude-agents/notes/` on that computer and tell you.

## Setup (one time per computer)

You need [Claude Code](https://code.claude.com/docs/en/setup) and git installed.

**Mac** (open Terminal and paste):

```bash
git clone https://github.com/naveen-j-panachinanickal/claude-agents.git ~/claude-agents && bash ~/claude-agents/install.sh
```

**Windows** (open PowerShell and paste):

```powershell
git clone https://github.com/naveen-j-panachinanickal/claude-agents.git $HOME\claude-agents; powershell -ExecutionPolicy Bypass -File $HOME\claude-agents\install.ps1
```

**Phone / Claude on the web:** nothing to install. Start a Claude Code session on the `claude-agents` repo. It opens as Ambaan automatically. For work things there, say "pass this to Shaji Pappan: ..." and Ambaan hands it over word for word.

## Daily use

- Personal side: `claude --agent ambaan`
- Work side: `claude --agent shaji-pappan`
- In any session, call someone by name: "ask Dr. Sunny for a simple weekly workout plan", or "Dr. Sunny, give me a check-up on the last month".
- See the team: type `/agents` in Claude Code.

## Updating

After changing an agent here (or pulling changes), run the install again:

- Mac: `cd ~/claude-agents && git pull && bash install.sh`
- Windows: `cd $HOME\claude-agents; git pull; powershell -ExecutionPolicy Bypass -File install.ps1`

## Adding people

- **A team member under a director:** copy `templates/team-member-template.md` into `.claude/agents/`, fill in the name, role and director, and run the install again.
- **A new director:** copy `templates/director-template.md` and follow the note inside it.
- Easiest: ask the head of that branch, e.g. tell Shaji Pappan "hire a marketing manager under Punnyalan".
