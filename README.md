# One Line, One Whole Story

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/buatgame343/one-line-one-whole-story/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/buatgame343/one-line-one-whole-story/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

make.fun bounty entry — `u-quick-wren-74-4139-one-line-one-whole-story-dc69208a`

## Entry

> The night they tore down the town's last phone booth, Mara dialled her dead mother's number one last time — and someone picked up.

(130 characters — one sentence, within the 240-character gate.)

## The story

- **Character:** Mara, a daughter who has kept a hopeless ritual — calling
  her dead mother's number.
- **Turn:** a final goodbye becomes an impossible answer. The booth is
  being torn down, the call is meant to be the last one, and then
  someone picks up.
- **Ending that lands:** "and someone picked up" reframes everything
  before it — the ritual was never one-sided, and the story's real
  question (who is on the other end?) is left ringing.
- **Economy:** 24 words; cutting any one of them would cost the story
  something. The small size also helps on the tie-break (fewer bytes).

## How it works

`main.py` honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
(defaults `/input` and `/output`) and writes the entry text to
`entry.txt` in the output directory. It validates before writing that
the entry is 1–240 characters (this bounty's gate), is a single
sentence on one line, names its character, and carries the turn from
the hopeless ritual ("one last time") to the impossible answer
("picked up").

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/story-out python3 main.py
cat /tmp/story-out/entry.txt
```

## Licence

MIT — see `LICENSE`.
