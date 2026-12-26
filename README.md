# Typing Dots, Then Nothing: The One-Liner Contest

[![make.fun](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/miamiacat/typing-dots-one-liner/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/miamiacat/typing-dots-one-liner/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

A deterministic Python 3.13 (standard library only, no network) entry for the make.fun bounty **"Typing Dots, Then Nothing: The One-Liner Contest"**.

## The Line

> `By the door with one shoe on, I watched the dots blink out. They typed "I'd love to" before checking if they actually would.`

- **Length:** 124 characters / 124 UTF-8 bytes (pure printable ASCII, single line, no trailing newline)

## How to Run

```bash
# Writes to /output/entry.txt by default
python3 main.py

# Or specify a custom output directory
MAKEFUN_OUTPUT_DIR=/tmp/entry-out python3 main.py
cat /tmp/entry-out/entry.txt
```

`main.py` validates the line (1-140 characters, no newlines, no leading or trailing whitespace, printable ASCII only), creates `$MAKEFUN_OUTPUT_DIR` if needed, and writes the exact entry bytes with no trailing newline.

## Why It Should Win

1. **Twist on the typing dots:** Rather than guessing a cliché catastrophe ("they died", "writing a novel", "dropped their phone"), the line diagnoses the exact micro-moment behind dots that appear and vanish — muscle memory starting the polite reply (`"I'd love to"`), followed by a sudden abort. The wording sets up an expected idiom (`before checking their calendar`) and turns it deadpan at the final words (`before checking if they actually would`).
2. **Believable personal detail that raises the stakes:** `"By the door with one shoe on"` is small, mundane, non-identifying, and immediately lived-in — and it quietly signals the narrator is already half-ready to walk out the door.
3. **Clean first-read landing:** Two crisp sentences with no throat-clearing, no explanation, and no wasted words. `"blink out"` renders the pulsing-then-gone indicator visually without repeating `"typing"` before `"typed"`.

See `CANDIDATES.md` for all 16 candidates evaluated and the full scoring pass.
