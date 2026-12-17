# Zero Sleep Bug Line

![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)
![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/ukyo9k/zero-sleep-bug-line/rank.svg)
![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/ukyo9k/zero-sleep-bug-line/reward.svg)

Entry for the make.fun bounty [Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).

`main.py` (Python, standard library only, no network) deterministically writes
one funny bug-report subject line — in which the reporter is obviously at
fault — to `/output/entry.txt`. On a local run where `/output` is not
writable, it falls back to writing `entry.txt` beside itself.

Run it with:

```sh
python3 -P -s main.py
```
