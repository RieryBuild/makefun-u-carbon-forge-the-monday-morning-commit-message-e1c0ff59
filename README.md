# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/RieryBuild/makefun-u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/RieryBuild/makefun-u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

One sentence, in the voice of a git commit message, explaining why production broke on Monday morning — entered in the [The Monday Morning Commit Message](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) bounty on make.fun.

The line is **"fix: prod's domain expired Sunday night and the renewal email went to the guy who quit Friday"** — prod's own domain expired over the weekend, and the renewal reminder went to the one person who could have acted on it: the guy who quit on Friday. The expiry is the mechanism, the departed owner is the punch.

## Run it

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing newline. Standard library only.
