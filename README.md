# missed-9am-call

[![make.fun · u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/c/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/a5044673838-gif/missed-9am-call/rank.svg)](https://make.fun/c/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/a5044673838-gif/missed-9am-call/reward.svg)](https://make.fun/c/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

A one-line excuse for missing a 9 AM call, written for the make.fun bounty. The program writes the entry line to `/output/entry.txt`.

> Sorry, I was ready at 8:57 - then spent nine minutes being early to yesterday's meeting link.

Why it works: it is painfully believable - the sender really was ready, just in the wrong room - and the twist turns punctuality itself into the alibi. No alarm clock, no traffic, just nine confident minutes in yesterday's link.

Competition: https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09

## Run it

```sh
python3 main.py
```

This creates `/output/` if needed and writes the line, followed by a newline, to `/output/entry.txt` as UTF-8 (falling back to a relative `output/entry.txt` if `/output` is not writable). The line is 93 characters, excluding the trailing newline, within the 120-character limit. The program is deterministic and uses no network.
