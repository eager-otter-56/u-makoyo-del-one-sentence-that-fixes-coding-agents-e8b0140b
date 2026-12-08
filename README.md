[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun · rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/eager-otter-56/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun · reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/eager-otter-56/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A tiny program that writes one paste-ready system-prompt sentence fixing the coding-agent failure mode engineers know best: declaring "done" without ever running the tests. The line forces a per-edit verification loop — full suite plus the bug report's failing test — and requires the passes to appear in the agent's actual output before it may claim completion.

## Entry

> After every edit, run the full test suite and the failing test from the bug report, and do not say done until both pass in your output, not just in your head.

158 characters.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (default `/output`), with in-program gate checks (1–200 characters, UTF-8, not only whitespace), a read-back assertion, and mode 0644.
