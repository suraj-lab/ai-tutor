# AI Tutor

A one-to-one learning system for the Pi agent, built from Eero Alvar's
"How I Use AI to Learn Things" method. The AI becomes your single teacher:
it probes what you know, plans a teaching arc, then teaches one step at a
time with quizzes and visuals.

## What's here

```
skills/teach/SKILL.md         The tutor (probe → plan → teach)
skills/quiz/SKILL.md          Standalone diagnostic quiz
extensions/quiz.ts            Graded MCQ tool + score tracking
agents/diagram.md             SVG-generator subagent
agents/diagram-check.md       SVG render-and-verify subagent
config/learning-philosophy.md How *you* learn — the tutor reads this
notes/template.md             Obsidian note template
DESIGN.md                     Full design sketch
```

## Setup

Everything must live under `~/.pi/agent/` to load. Symlink each piece:

```bash
# skills
ln -s ~/Projects/ai-tutor/skills/teach ~/.pi/agent/skills/teach
ln -s ~/Projects/ai-tutor/skills/quiz ~/.pi/agent/skills/quiz

# quiz extension (graded MCQ tool)
ln -s ~/Projects/ai-tutor/extensions/quiz.ts ~/.pi/agent/extensions/quiz.ts

# visual subagents
mkdir -p ~/.pi/agent/agents
ln -s ~/Projects/ai-tutor/agents/diagram.md ~/.pi/agent/agents/diagram.md
ln -s ~/Projects/ai-tutor/agents/diagram-check.md ~/.pi/agent/agents/diagram-check.md
```

Restart Pi so it discovers the new skills, extension, and agents.

## Use

1. Open a note in Obsidian (copy `notes/template.md`).
2. Link it: `/link-md "~/Documents/Obsidian Vault/Learning/differential-forms.md"`
3. Start: `/skill:teach — I want a solid introduction to differential forms`

The `md-link` extension already appends every response to the note, so the
whole session renders in Obsidian with LaTeX and Mermaid.

## Notes

- **Model matters.** Teaching quality tracks model intelligence. Your default
  is `deepseek-v4-pro`; a stronger reasoning model (e.g. Kimi) teaches better.
  Switch per-session or in `~/.pi/agent/settings.json`.
- **Fact-checking** is delegated to the built-in `researcher` subagent.
  **Visuals** go through the `diagram` (generate) and `diagram-check` (render
  + verify) subagents. **Quizzes** use the `quiz` tool, which tracks score.
