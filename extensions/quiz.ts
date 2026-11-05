/**
 * Quiz Extension — graded multiple-choice quiz tool with persisted scores.
 *
 * Tool: `quiz`  — ask one MCQ, render an interactive selector, grade it, and
 *                 record the result. The teach/probe flow calls this to test
 *                 understanding instead of plain-text MCQs.
 *
 * Commands:
 *   /quiz-stats  — show running score (correct / total)
 *   /quiz-reset  — clear quiz history
 *
 * History is persisted to ~/.pi/agent/quiz-history.json (survives sessions).
 */

import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { Key, matchesKey, wrapTextWithAnsi } from "@earendil-works/pi-tui";
import { Type } from "typebox";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

interface QuizResult {
  question: string;
  options: string[];
  correctIndex: number;
  answerIndex: number | null;
  dontKnow: boolean;
  correct: boolean;
  explanation?: string;
}

const Params = Type.Object({
  question: Type.String({ description: "The multiple-choice question to ask" }),
  options: Type.Array(Type.String(), { minItems: 2, description: "Answer options" }),
  correctIndex: Type.Number({ minimum: 0, description: "Zero-based index of the correct option" }),
  explanation: Type.Optional(Type.String({ description: "Explanation shown after the learner answers" })),
});

function letter(i: number): string {
  return String.fromCharCode(65 + i);
}

// Models escape code newlines as literal "\n" or "\\n" in tool arguments, and
// sometimes wrap snippets in ``` fences. Normalise all three into real lines so
// code options render as code instead of one long line of escapes.
function expand(text: string): string[] {
  return text
    .replace(/\\\\n/g, "\n")
    .replace(/\\n/g, "\n")
    .split("\n")
    .filter((line) => !/^\s*```/.test(line));
}

function historyPath(): string {
  return path.join(os.homedir(), ".pi", "agent", "quiz-history.json");
}

export default function (pi: ExtensionAPI) {
  let history: QuizResult[] = [];
  try {
    history = JSON.parse(fs.readFileSync(historyPath(), "utf-8"));
  } catch {
    history = [];
  }

  function save() {
    try {
      fs.writeFileSync(historyPath(), JSON.stringify(history, null, 2));
    } catch {
      // history is best-effort; never block teaching on a write failure
    }
  }

  pi.registerTool({
    name: "quiz",
    label: "Quiz",
    description:
      "Ask the learner a graded multiple-choice question. Renders an interactive selector, grades the answer, records it, and reports whether they were correct. Use during the probe and teach phases to test and confirm understanding.",
    parameters: Params,
    executionMode: "sequential",

    async execute(_toolCallId, params, _signal, _onUpdate, ctx) {
      const opts = params.options;
      const correctIndex = Math.min(Math.max(0, params.correctIndex), opts.length - 1);

      if (ctx.mode !== "tui") {
        // Non-interactive: hand back a text prompt; the agent asks as plain text.
        return {
          content: [
            {
              type: "text",
              text:
                `UI unavailable in this mode. Ask this question as plain text:\n\n` +
                `${expand(params.question).join("\n")}\n\n` +
                opts.map((o, i) => `${letter(i)}. ${expand(o).join("\n   ")}`).join("\n"),
            },
          ],
          details: {
            question: params.question,
            options: opts,
            correctIndex,
            answerIndex: null,
            dontKnow: false,
            correct: false,
            explanation: params.explanation,
          },
        };
      }

      const labels = [...opts, "I don't know"];
      const dontKnowIndex = labels.length - 1;

      const selected = await ctx.ui.custom<number | null>((tui, theme, _kb, done) => {
        let idx = 0;
        let cached: string[] | undefined;

        function refresh() {
          cached = undefined;
          tui.requestRender();
        }

        function handleInput(data: string) {
          if (matchesKey(data, Key.up)) {
            idx = Math.max(0, idx - 1);
            refresh();
          } else if (matchesKey(data, Key.down)) {
            idx = Math.min(labels.length - 1, idx + 1);
            refresh();
          } else if (matchesKey(data, Key.enter)) {
            done(idx);
          } else if (matchesKey(data, Key.escape)) {
            done(null);
          }
        }

        function render(width: number): string[] {
          if (cached) return cached;
          const w = Math.max(1, width);
          const lines: string[] = [];
          const push = (t: string) => lines.push(...wrapTextWithAnsi(t, w));
          const pushBlock = (t: string) => {
            for (const line of expand(t)) push(line);
          };

          push(theme.fg("accent", "─".repeat(w)));
          pushBlock(params.question);
          lines.push("");

          labels.forEach((label, i) => {
            const selected = i === idx;
            const isDontKnow = i === dontKnowIndex;
            const color = selected ? "accent" : isDontKnow ? "muted" : "text";
            const prefix = selected ? "> " : "  ";
            const parts = expand(label);
            push(prefix + theme.fg(color, `${letter(i)}. ${parts[0]}`));
            // Continuation lines sit under the label text, past "A. ".
            for (const cont of parts.slice(1)) push(prefix + theme.fg(color, `   ${cont}`));
          });

          lines.push("");
          push(theme.fg("dim", "↑↓ navigate • Enter select • Esc cancel"));
          push(theme.fg("accent", "─".repeat(w)));

          cached = lines;
          return lines;
        }

        return {
          render,
          invalidate: () => {
            cached = undefined;
          },
          handleInput,
        };
      });

      // Esc = cancelled: do not record.
      if (selected === null) {
        return {
          content: [{ type: "text", text: "Quiz cancelled." }],
          details: {
            question: params.question,
            options: opts,
            correctIndex,
            answerIndex: null,
            dontKnow: false,
            correct: false,
            explanation: params.explanation,
          },
        };
      }

      const dontKnow = selected === dontKnowIndex;
      const answerIndex = dontKnow ? null : selected;
      const correct = !dontKnow && answerIndex === correctIndex;

      const result: QuizResult = {
        question: params.question,
        options: opts,
        correctIndex,
        answerIndex,
        dontKnow,
        correct,
        explanation: params.explanation,
      };
      history.push(result);
      save();
      pi.appendEntry("quiz", result);

      let text: string;
      if (dontKnow) {
        text = `Not sure. Correct answer: ${letter(correctIndex)}. ${expand(opts[correctIndex]).join("\n   ")}`;
      } else if (correct) {
        text = `Correct ✓  ${letter(correctIndex)}. ${expand(opts[correctIndex]).join("\n   ")}`;
      } else {
        text =
          `Incorrect ✗  you chose ${letter(answerIndex!)}. ${expand(opts[answerIndex!]).join("\n   ")} — ` +
          `answer is ${letter(correctIndex)}. ${expand(opts[correctIndex]).join("\n   ")}`;
      }
      if (params.explanation) text += `\n\n${params.explanation}`;

      return { content: [{ type: "text", text }], details: result };
    },
  });

  pi.registerCommand("quiz-stats", {
    description: "Show quiz score so far",
    handler: async (_args, ctx) => {
      const total = history.length;
      const correct = history.filter((r) => r.correct).length;
      const pct = total ? Math.round((correct / total) * 100) : 0;
      ctx.ui.notify(`Quiz: ${correct}/${total} correct (${pct}%)`, "info");
    },
  });

  pi.registerCommand("quiz-reset", {
    description: "Clear quiz history",
    handler: async (_args, ctx) => {
      history = [];
      save();
      ctx.ui.notify("Quiz history cleared", "info");
    },
  });
}
