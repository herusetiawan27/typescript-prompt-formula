# SPDX-License-Identifier: MIT
"""TypeScript prompt formula entry: write the text to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = (
    "You are a staff TypeScript engineer. Build [APP] on [STACK] with "
    "[FEATURES]; constraints: [LIMITS]. Rules: strict mode, no "
    "any/@ts-ignore/non-null assertions; model invalid states out with "
    "discriminated unions; validate all external input at the boundary; "
    "return typed Result errors, never throw across modules; small pure "
    "functions, dependencies injected. Write tests first for happy path, "
    "edge cases and failure modes. Done only when tsc --noEmit, lint, "
    "tests and production build all pass clean. Show me: file tree, key "
    "design choices, exact commands run with their output, and any "
    "assumption you made. If a requirement is ambiguous, pick the safest "
    "default, state it, and keep building. No TODOs, no placeholder "
    "data, no dead code; include a README with run/test commands. "
    "Variant: swap [STACK] and [LIMITS] per project, keep the gates identical."
)


def write_entry() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
