# AI Tutor

A one-to-one learning system for the Pi agent, built from Eero Alvar's
"How I Use AI to Learn Things" method. The AI becomes your single teacher:
it probes what you know, plans a teaching arc, then teaches one step at a
time with quizzes and visuals.

## What's here

```
skills/teach/SKILL.md         The tutor (probe → plan → teach)
skills/practice/SKILL.md      Retrieval practice on material already taught
skills/quiz/SKILL.md          Standalone diagnostic quiz
extensions/quiz.ts            Graded MCQ tool + score tracking
agents/diagram.md             SVG-generator subagent
agents/diagram-check.md       SVG render-and-verify subagent
config/learning-philosophy.md How *you* learn — the tutor reads this
config/voice.md               Register rules, referenced by every skill
docs/method.md                The theory layer all three skills compress
graph/propositions.jsonl      What depends on what (structure only)
scripts/graph.mjs             add / list / deps over the graph
DESIGN.md                     Full design sketch
```

Notes are not in this repo. They live in the Obsidian vault `Learning`, at
`~/Documents/Obsidian Vault/Learning/<Module>/`, one folder per module.

## Setup

Everything must live under `~/.pi/agent/` to load. Link each piece, pointing
at wherever this repo actually is (`~/ai-tutor` here):

```powershell
# Windows — junctions need no admin rights
mklink /J %USERPROFILE%\.pi\agent\skills\teach    %USERPROFILE%\ai-tutor\skills\teach
mklink /J %USERPROFILE%\.pi\agent\skills\practice %USERPROFILE%\ai-tutor\skills\practice
mklink /J %USERPROFILE%\.pi\agent\skills\quiz     %USERPROFILE%\ai-tutor\skills\quiz

# quiz extension (graded MCQ tool)
mklink %USERPROFILE%\.pi\agent\extensions\quiz.ts %USERPROFILE%\ai-tutor\extensions\quiz.ts

# visual subagents
mklink %USERPROFILE%\.pi\agent\agents\diagram.md       %USERPROFILE%\ai-tutor\agents\diagram.md
mklink %USERPROFILE%\.pi\agent\agents\diagram-check.md %USERPROFILE%\ai-tutor\agents\diagram-check.md
```

On Linux or macOS use `ln -s` instead. **Link, don't copy** — a copy silently
drifts from the repo the next time a skill is edited. A junction is removed
with `rmdir`, which deletes the link, never the repo folder.

Restart Pi so it discovers the new skills, extension, and agents.

## Use

1. Open a note in Obsidian (copy `~/Documents/Obsidian Vault/Learning/template.md`).
2. Link it: `/link-md "~/Documents/Obsidian Vault/Learning/differential-forms.md"`
3. Start: `/skill:teach — I want a solid introduction to differential forms`
4. Once a strand is taught: `/skill:practice` — drill it with the idea never
   named, so it comes to mind unaided.

The `md-link` extension already appends every response to the note, so the
whole session renders in Obsidian with LaTeX and Mermaid.

## Notes

- **One record per fact.** `graph/` holds structure — what depends on what.
  `<vault>/Learning/*/00 Progress.md` holds status — taught, practised, shaky. The graph
  never records status, so the two can't drift. `node ~/ai-tutor/scripts/graph.mjs
  deps <id>` answers "what does this rest on?"; `node --test ~/ai-tutor/scripts/`
  runs the graph's checks.
- **Model matters.** Teaching quality tracks model intelligence. Your default
  is `deepseek-v4-pro`; a stronger reasoning model (e.g. Kimi) teaches better.
  Switch per-session or in `~/.pi/agent/settings.json`.
- **Fact-checking** is delegated to the built-in `researcher` subagent.
  **Visuals** go through the `diagram` (generate) and `diagram-check` (render
  + verify) subagents. **Quizzes** use the `quiz` tool, which tracks score.
