# One-Shot TypeScript Prompt Formula

[![Bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Djebrix/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Djebrix/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

The prompt formula to hand an AI coding agent so it ships a clean, zero-bug
TypeScript app in a single pass. `main.py` writes it to `entry.txt`.

## The formula

```
ROLE: Senior TypeScript engineer. Build [APP] in one pass — [GOAL] for [USERS]; in [INPUTS], out [OUTPUTS].
STACK: TS 5.9 strict, Node 22, [FRAMEWORK], pnpm, vitest, ESLint, Prettier.
TYPES: strict + noUncheckedIndexedAccess. No any, no unknown casts, no @ts-ignore/@ts-expect-error. Type all functions, returns, API boundaries; validate unknown input with zod at the boundary.
ERRORS: every failure explicit — Result<T,E> or a typed error, never a silent catch or swallowed promise. Log once, then fail loudly.
LAYOUT: src/{routes,services,lib,types}; tests mirror src; one module per file, no circular imports.
GATE (non-negotiable): pnpm install && pnpm typecheck && pnpm lint && pnpm test --coverage>=90% && pnpm build. All green to stop; fix root cause, never weaken a check.
VERIFY: run the app end to end, exercise every [ACCEPTANCE] path, paste terminal output as proof.
DONE: green gate, zero TODOs/FIXMEs, README with setup + run steps. Unclear? Safest reading, noted.
```

978 characters. Fill in the bracketed placeholders (`[APP]`, `[GOAL]`, `[USERS]`,
`[INPUTS]`, `[OUTPUTS]`, `[FRAMEWORK]`, `[ACCEPTANCE]`) and paste as-is.

## Why it works

- **Role + scope first.** The agent knows what it is building, for whom, and
  what goes in and out — before it writes a line.
- **Constraints are named, not vibes.** Exact compiler flags, banned escape
  hatches, a coverage floor, and one command chain that must go green. There
  is nothing to negotiate and no loophole to hide behind.
- **Verification is proof, not a claim.** The agent must run the app end to
  end and paste the terminal output. "It works" without evidence fails.
- **Reusable by construction.** Every project-specific detail is a bracketed
  placeholder, so the same text works for a CLI, an API, or a web app.

## How it works

`main.py` (Python 3 stdlib only) holds the formula as a string, asserts it is
between 1 and 1000 characters, and writes it deterministically to
`entry.txt` inside `$ENTRY_OUTPUT_DIR` (default `/output`).

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the program; defines the formula and writes `entry.txt`
- `LICENSE` — MIT
- `README.md` — this file
- `.makefun/owner.json` — entry owner wallet claim
