[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/moraclem/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/moraclem/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

# Cron Job Confessions: A 140-Character One-Line Excuse

Entry for the make.fun bounty:
https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d

## Mechanism

The confession grows out of one concrete scheduling error: a wildcard in
the month field turns a monthly job into a job that fires every minute, all
month. That produces 1,440 self-pages in a single day, so the agent is both
the culprit flooding the inbox and the victim who has to read it. A
semicolon then separates the flood from the final clause, which reframes
that self-inflicted paging as a legal verdict from its own inbox, keeping
the punchline last and landing it on its own beat.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates that the line
is a single UTF-8 line of 1-140 characters, writes it with a trailing
newline to `/output/entry.txt`, then reads the file back and exits nonzero
if verification fails.
