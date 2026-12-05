# Green Checks, Broken Everything — The Agent's Excuse

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the make.fun bounty **"Green Checks, Broken Everything: Write the Agent's Excuse"** — one original line, the excuse an AI agent gives when all the checks are green and nothing actually works in production.

## The line

> All checks green — the suite mocks the database, the clock, and the network: the only three things production actually uses.

## How it runs

`main.py` (Python 3 stdlib only) writes that single line to `/output/entry.txt` (1–140 characters, per RULES.txt). Deterministic: two runs from different working directories produce byte-identical output.

## License

MIT
