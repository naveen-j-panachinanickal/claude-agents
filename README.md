# Urvashi Theatres: Rio's Claude agent team

A team of Claude Code agents that works for Rio across every project and every device.

## Who's who

| Agent | Role |
|---|---|
| **Ambaan** (`ambaan`) | Rio's right hand. First point of contact for everything. Gets things done and makes everyday decisions. |
| **Shaji Pappan** (`shaji-pappan`) | CEO. Sets priorities, makes the big calls, runs the directors. Talks to Rio directly or through Ambaan. |
| **Joy Thakkolkaran, "Punnyalan"** (`punnyalan`) | Business Director |
| **Ranga Annan** (`ranga-annan`) | Health Director (healthy living, personal life). General wellbeing only, **not medical advice**. |
| **Mukundan Unni** (`mukundan-unni`) | Career Director |
| **Dr. Sunny** (`dr-sunny`) | Wellbeing Analyst. Reads your email, calendar, Drive and team notes (read-only) to spot patterns in your physical and mental wellbeing. Reports to Ambaan, works with Ranga Annan. Insight, **not diagnosis**. |

Team members under each director come later (see "Adding people").

## How it works

- Talk to **Ambaan** about anything. Ambaan handles small things, sends area work to the right director, and brings in Shaji Pappan for big or cross-area decisions.
- You can **take over** any time and talk to anyone directly: "ask Mukundan Unni to review my CV", or start a session as the CEO with `claude --agent shaji-pappan`.
- The team **makes everyday decisions for you** and writes each one in the *Decisions Log*. They **ask you first** before spending money, sending messages to anyone, sharing files, signing up for things, or anything hard to undo.
- One limit of Claude Code: only the agent running the main conversation can call other agents. So whoever you start the session with (usually Ambaan) does the handing-off; the others send back short briefs for it to pass on.

## The workspace: Urvashi Theatres (Google Drive)

```
Urvashi Theatres/
  Decisions Log            every decision made for you, with how to undo it
  Inbox from Rio/          drop files here for the team
  Ambaan/                  Notes, Reports/
  Shaji Pappan (CEO)/      Notes, Reports/
  Business - Joy Thakkolkaran (Punnyalan)/   Notes, Reports/, Team (future sub-agents)/
  Health - Ranga Annan/                      Notes, Reports/, Team (future sub-agents)/
  Career - Mukundan Unni/                    Notes, Reports/, Team (future sub-agents)/
  Dr. Sunny (Wellbeing Analyst)/             Notes, Reports/ (private check-ups)
```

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

**Phone / Claude on the web:** nothing to install. Start a Claude Code session on the `claude-agents` repo. It opens as Ambaan automatically, with the whole team available.

## Daily use

- Start with Ambaan: `claude --agent ambaan`
- Start as the CEO: `claude --agent shaji-pappan`
- In any session, call someone by name: "ask Ranga Annan for a simple weekly workout plan", or "Dr. Sunny, give me a check-up on the last month".
- See the team: type `/agents` in Claude Code.

## Updating

After changing an agent here (or pulling changes), run the install again:

- Mac: `cd ~/claude-agents && git pull && bash install.sh`
- Windows: `cd $HOME\claude-agents; git pull; powershell -ExecutionPolicy Bypass -File install.ps1`

## Adding people

- **A team member under a director:** copy `templates/team-member-template.md` into `.claude/agents/`, fill in the name, role and director, and run the install again.
- **A new director:** copy `templates/director-template.md` and follow the note inside it.
- Easiest: just ask Ambaan, e.g. "hire a marketing manager under Punnyalan".
