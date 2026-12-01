# sell-ice-to-a-penguin

[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/museweilejing923/sell-ice-to-a-penguin/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/museweilejing923/sell-ice-to-a-penguin/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

The entry:

> Our ice is crystal-clear, so you will see the leopard seal coming through it long before it sees you: safety you can stand on.

126 characters, limit 199.

The pitch sells clear ice as an early-warning system against leopard seals — a real reason for a penguin to buy, sidestepping the snow and cold jokes a hundred other lines reach for. The sale is convincing because the benefit is survival, and the closing phrase, "safety you can stand on," turns the ice from a product into a promise the penguin is already standing on.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Three validator functions check the line's shape (including that it encodes cleanly as UTF-8), its required ice-and-seal wording held in the `SUBJECT_WORDS` constant, and its closing punchline held in the `CLOSING` constant; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 199 characters, no control characters, encodable as UTF-8
- `validate_subject` — keeps every word in `SUBJECT_WORDS`: "ice" and "leopard seal"
- `validate_punchline` — keeps "crystal-clear" and ends with the `CLOSING` constant, "stand on."
