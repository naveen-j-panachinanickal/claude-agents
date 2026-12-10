#!/usr/bin/env python3
"""Build app/dist/index.html from app/template.html and the agent files in .claude/agents/.

Run from the repo root:  python3 app/build.py
Re-run after changing any agent file, then republish the artifact.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENTS = ROOT / ".claude" / "agents"

# Display info for the app. Agents not listed here still appear (in the branch named in
# their description) with defaults, so new team members show up after a rebuild.
META = {
    "ambaan": dict(name="Ambaan", short="Ambaan", ini="A", role="Right hand · Head of Personal", branch="personal", lvl=0,
        blurb="Keeps your whole life in balance: plans, family, girlfriend, passions, learning, food, sleep and exercise.",
        starters=["Plan my day", "How am I doing this week?", "What have I been neglecting lately?"]),
    "dr-sunny": dict(name="Dr. Sunny", short="Dr. Sunny", ini="DS", role="Health and Wellbeing", branch="personal", lvl=1,
        blurb="Sleep, food, exercise, stress and habits. Wellbeing guidance, not medical diagnosis.",
        starters=["Give me a wellbeing check-up", "Plan healthy meals for this week", "Help me fit exercise into a busy week"]),
    "shaji-pappan": dict(name="Shaji Pappan", short="Shaji", ini="SP", role="CEO · Head of Work", branch="work", lvl=0,
        blurb="Runs the work side: priorities, big calls, and keeping business, career and tech moving.",
        starters=["What should I focus on at work this week?", "Give me a work status overview", "Help me decide between two options"]),
    "punnyalan": dict(name="Joy Thakkolkaran (Punnyalan)", short="Punnyalan", ini="JT", role="Business Director", branch="work", lvl=1,
        blurb="Business ideas, customers, marketing, pricing and money. Leads Ranga Annan.",
        starters=["How is Pick's validation going?", "Ideas to get my first users", "Help me think about pricing"]),
    "ranga-annan": dict(name="Ranga Annan", short="Ranga Annan", ini="RA", role="Technology Officer", branch="work", lvl=2,
        blurb="Tools, apps, websites, automation, AI, devices and online security.",
        starters=["Which tool should I use for this?", "Help me automate something", "Check my accounts' security basics"]),
    "mukundan-unni": dict(name="Mukundan Unni", short="Mukundan", ini="MU", role="Career Director", branch="work", lvl=1,
        blurb="Job switch, CV, LinkedIn, interviews, salary and learning plans.",
        starters=["Review my CV", "Find roles that fit me in Bengaluru", "Prep me for an interview"]),
}
# "Chat log with Rio" Google Doc in each person's Drive folder (the app appends every message).
LOGS = {'ambaan': '1uC8oh3A2O1WkruDSzNXcp_ZU-lvkg1LbIpx6VdC3S_g', 'dr-sunny': '1ya8MkyawF9Duwpw34gDPh9hYsebXxKG10Vr4QFFyuG4', 'shaji-pappan': '1FYvz478e9EUbdAWdHy_yutSSiz6QhFrpZxU7NCN9uMg', 'punnyalan': '18BOXXI0scsnh6HvN9wbyCC8nOGUl85VFRN_My61Yyp0', 'ranga-annan': '1ZWra_iOrkrkL5x9DA7O_aDhC5dbqYEJ9XKOvWGzFEO4', 'mukundan-unni': '13HW8f5ZKUT9C5OoU_KVStVPgbVWe6whFzJra_rAixn4'}
# Who manages whom (managers see their reports' chats, and their reports' reports).
MANAGER = {"dr-sunny": "ambaan", "punnyalan": "shaji-pappan", "mukundan-unni": "shaji-pappan", "ranga-annan": "punnyalan"}
COLORS = {'ambaan': '#e0912b', 'dr-sunny': '#1f9d74', 'shaji-pappan': '#4f5bd5', 'punnyalan': '#d9534f', 'ranga-annan': '#1b8fc4', 'mukundan-unni': '#9156c9'}
ORDER = ["ambaan", "dr-sunny", "shaji-pappan", "punnyalan", "ranga-annan", "mukundan-unni"]


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    fm, body = (m.group(1), m.group(2)) if m else ("", text)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    return (name.group(1).strip() if name else path.stem), (desc.group(1).strip() if desc else ""), body.strip()


agents = []
files = {p.stem: p for p in AGENTS.glob("*.md")}
for key in ORDER + sorted(k for k in files if k not in ORDER):
    if key not in files:
        continue
    aid, desc, body = parse(files[key])
    meta = META.get(aid) or dict(
        name=aid.replace("-", " ").title(), short=aid.replace("-", " ").title(),
        ini="".join(w[0] for w in aid.split("-"))[:2].upper(), role="Team member",
        branch="personal" if re.search(r"Ambaan's branch|Branch 1", desc) else "work", lvl=1,
        blurb=desc[:160], starters=["What can you help me with?"])
    agents.append(dict(id=aid, prompt=body, log=LOGS.get(aid), manager=MANAGER.get(aid),
                       reports=[k for k, v in MANAGER.items() if v == aid], color=COLORS.get(aid, "#6b7280"), **meta))

data = json.dumps(agents, ensure_ascii=False).replace("<", "\\u003c")
html = (ROOT / "app" / "template.html").read_text(encoding="utf-8").replace("__AGENTS__", data)
out = ROOT / "app" / "dist" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
print(f"wrote {out} with {len(agents)} agents, {len(html)} bytes")
