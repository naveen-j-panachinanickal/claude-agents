# Urvashi Theatres app

A chat app for talking with the agent team. It is a Claude artifact:
https://claude.ai/artifact/FPfqR7MfFcj2QPRz54JG5L

- Pick a team member from the cast list, chat with them. Each one uses their own file in `.claude/agents/`.
- Chats are saved privately to Rio's Claude account (per person), and every message is appended to a "Chat log with Rio" Google Doc in that person's Drive folder (doc ids in `app/build.py`).
- Managers see their team's recent chats (Team button, and in their own context): Ambaan sees Dr. Sunny; Shaji sees Punnyalan, Ranga Annan and Mukundan Unni; Punnyalan sees Ranga Annan. Never across branches.
- Voice: a hands-free "Call" mode (listens, replies aloud, interruptible) and a speaker button on replies. Needs Chrome or the Claude desktop app; not available inside the Claude phone app.
- Agents can read Google Drive, Calendar and Gmail, read-only. Drive search hides the other branch's folder.
- Works on claude.ai, the Claude phone app, and can be installed as a Mac/Windows app from the Claude desktop app.

After changing an agent file: `python3 app/build.py`, then republish `app/dist/index.html` to the artifact.
