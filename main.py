# SPDX-License-Identifier: MIT
"""Emit the final One-Shot TypeScript Prompt Formula entry text to /output/entry.txt."""
import os

ENTRY = (
    'You are a staff TypeScript engineer. Build [APP] on [STACK] with [FEATURES]; constraints: [LIMITS]. Rules: strict mode, no any/@ts-ignore/non-null assertions; model invalid states out with discriminated unions; validate all external input at the boundary; return typed Result errors, never throw across modules; small pure functions, dependencies injected. Write tests first for happy path, edge cases and failure modes. Done only when tsc --noEmit, lint, tests and production build all pass clean. Show me: file tree, key design choices, exact commands run with their output, and any assumption you made. If a requirement is ambiguous, pick the safest default, state it, and keep building. No TODOs, no placeholder data, no dead code; include a README with run/test commands. Variant: swap [STACK] and [LIMITS] per project, keep the gates identical.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
