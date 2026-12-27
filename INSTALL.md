# Install

Pick the row that matches what you use. Steps were checked in December 2026.

| You use | Go to |
|---|---|
| Claude Code (terminal, desktop or editor) | [Claude Code](#claude-code) |
| Claude on the web, desktop or phone, or Cowork | [Claude apps](#claude-apps) |
| Codex, Cursor, Gemini CLI, GitHub Copilot | [Other assistants](#other-assistants) |
| Local models | [Ollama](#ollama) |
| The Claude API | [API](#api) |

## Claude Code

```
/plugin install management-consultant --marketplace DogInfantry/claude-skill-management-consultant-B1
```

This needs Claude Code 2.1.275 or later. On an older version, run these two lines instead:

```
/plugin marketplace add DogInfantry/claude-skill-management-consultant-B1
/plugin install management-consultant
```

Then ask a question, or call the skill by name: `/management-consultant:skill`.

**Update.** Run `/plugin`, open **Marketplaces**, select this one and choose **Update marketplace**. You can turn on automatic updates in the same menu.

**Without the plugin.** Copy the skill folder yourself. Delete any older copy first, so that removed files do not stay behind.

```bash
git clone https://github.com/DogInfantry/claude-skill-management-consultant-B1.git
mkdir -p ~/.claude/skills/management-consultant
cp -r claude-skill-management-consultant-B1/skill/. ~/.claude/skills/management-consultant/
```

Use one method, not both. Two copies compete with each other.

## Claude apps

1. Open [Plugins](https://claude.ai/customize/plugins).
2. Choose **Add > Add marketplace** and enter `DogInfantry/claude-skill-management-consultant-B1`.
3. Add **management-consultant** from the list.

It is then available in chat, in Cowork and in Claude Code when you sign in with the same account. In a Team or Enterprise plan, an owner may need to allow this.

If the skill does not run, check that code execution and file creation are turned on in **Settings > Capabilities**.

## Other assistants

Clone the repository and open the folder. Each tool reads its own file, which points to the skill.

| Tool | Reads |
|---|---|
| Codex, Cursor, Windsurf, Amp and others | `AGENTS.md` |
| Gemini CLI | `GEMINI.md` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Claude Code, inside this folder | `.claude/CLAUDE.md` |

**Any other chat tool:** attach `skill/SKILL.md` and the one or two files from `skill/references/` that match your question. The skill cannot open files by itself there.

## Ollama

```bash
ollama create management-consultant -f Modelfile
ollama run management-consultant
```

This is a light version. It carries the working method, not the full set of 142 reference files.

## API

Put the contents of `skill/SKILL.md` in the system prompt and give the model a way to read `skill/references/`. If it has no file access, add the one to three files the task needs. Do not send the whole library.

## Model and effort

The skill works with any capable model. Larger ones hold a mock interview together better. Smaller ones are fine for drills and look-ups. Advice for current Claude models, checked December 2026:

| Task | Model | Effort |
|---|---|---|
| Solve, Deliver, full mock interviews | Opus 5.6 | Medium, the default. High for a decision with many moving parts |
| Critique | Opus 5.6 | High, so that it rechecks your numbers |
| Everyday questions, shorter cases | Sonnet 5.6 | Medium |
| Drills and quick look-ups | Haiku 5.5 | Low or medium |
| The hardest, longest analysis | Fable 5.2 | High |

In Claude Code, use `/model` and `/effort`. These are starting points. Raise effort when an answer misses something, and lower it when speed matters more.

**Mock interviews:** start a new chat for each case, so that the last case does not leak into the next one.

## Check that it works

Paste this into a new chat:

> Interview me. Medium growth case.

You should get a short prompt and nothing else: no structure, no data, no hint. More checks are in [EVALS.md](./EVALS.md).

## If something goes wrong

| Problem | Try |
|---|---|
| Answers sound generic, or the skill does not start by itself | Call it by name: `/management-consultant:skill`. This happens more often when many other skills are installed |
| Skill not listed | Restart the app. In Claude Code, run `/reload-plugins` |
| Old content appears | You probably have an older copy in `~/.claude/skills/management-consultant`. Move it elsewhere and keep the plugin |
| It gives away the answer in a mock | Say "mock interview, do not reveal anything". On a small model, switch to a larger one |
| A figure looks old | Ask it to look the figure up and give the date |
