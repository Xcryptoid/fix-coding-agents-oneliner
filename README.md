# Verify every function call against the real library, run the tests before declaring done, and state what you could not confirm.

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Xcryptoid/fix-coding-agents-oneliner/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Xcryptoid/fix-coding-agents-oneliner/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A make.fun entry for **One Sentence That Fixes Coding Agents**: a tiny
dependency-free Python program that writes one system-prompt instruction
for AI coding agents to `/output/entry.txt`.

The sentence closes the two loops coding agents most often skip in
production work: checking a function call against the real library
instead of inventing it, and running the tests before declaring the work
done — stating plainly what could not be confirmed when a check cannot
run. It is written to paste unchanged into a system prompt or CLAUDE.md.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

and read the single sentence in `/tmp/out/entry.txt`.
