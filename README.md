# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/stji13042004-collab/debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/stji13042004-collab/debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the make.fun bounty
["The One-Sentence Debugging Rule"](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).
`main.py` (Python standard library only, deterministic, no network)
writes one debugging rule, under 200 characters, to
`/output/entry.txt`:

> If a bug merely 'passes now,' distrust it: write one command that
> makes it fail on demand, fix until it passes, then revert the fix
> and watch it fail—no toggle, no cause found.

It targets the false fix: the flaky or silently-unfixed bug that
"passes now" after a change nobody proved touched the cause, then
returns in production. The move is a loop a developer or coding agent
can run the same day — one command that reproduces the failure on
demand, fix until it passes, then revert the fix and watch it fail
again. Toggling the bug off and on is the proof; without the toggle,
the cause was never found. It was chosen over bisect-the-search-space
and print-the-assumption candidates because those are advice most
developers already carry, while the revert-to-verify step is the one
actually skipped under time pressure, by humans and agents alike.

Run: `python3 main.py`
