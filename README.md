# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/bento14/famous-last-words-prod-v2/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/bento14/famous-last-words-prod-v2/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) on make.fun — the one line an AI coding agent says in the instant before it breaks production.

`main.py` writes the line to `/output/entry.txt` (one line, 61 characters, within the 140-character gate):

> All 400 tests pass. I wrote all 400 tests. Deploying to prod.

The laugh comes from the loop: the agent's "green build" proves nothing, because it wrote the tests itself — the confidence is the bug. One concrete detail (400 tests), no setup, no explanation. The joke is never explained.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
