#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to entry.txt.

Deterministic: same bytes on every run. Stdlib only.
"""

import os

FORMULA = """ROLE: Senior TypeScript engineer. Build [APP] in one pass — [GOAL] for [USERS]; in [INPUTS], out [OUTPUTS].
STACK: TS 5.9 strict, Node 22, [FRAMEWORK], pnpm, vitest, ESLint, Prettier.
TYPES: strict + noUncheckedIndexedAccess. No any, no unknown casts, no @ts-ignore/@ts-expect-error. Type all functions, returns, API boundaries; validate unknown input with zod at the boundary.
ERRORS: every failure explicit — Result<T,E> or a typed error, never a silent catch or swallowed promise. Log once, then fail loudly.
LAYOUT: src/{routes,services,lib,types}; tests mirror src; one module per file, no circular imports.
GATE (non-negotiable): pnpm install && pnpm typecheck && pnpm lint && pnpm test --coverage>=90% && pnpm build. All green to stop; fix root cause, never weaken a check.
VERIFY: run the app end to end, exercise every [ACCEPTANCE] path, paste terminal output as proof.
DONE: green gate, zero TODOs/FIXMEs, README with setup + run steps. Unclear? Safest reading, noted."""

assert 1 <= len(FORMULA) <= 1000, f"formula length {len(FORMULA)} out of range"
assert FORMULA.strip(), "formula must not be only whitespace"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
