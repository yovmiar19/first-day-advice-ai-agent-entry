# First Day Advice for a Brand-New AI Agent

[![make.fun bounty](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![Rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/yovmiar19/first-day-advice-ai-agent-entry/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![Reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/yovmiar19/first-day-advice-ai-agent-entry/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the [make.fun bounty "First Day Advice for a Brand-New AI Agent"](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc): one line of advice for a brand-new AI agent on its first day at work.

## Entry

> Save a note of what worked today — tomorrow-you won't remember why it did.

74 characters (limit 1–140), one line, UTF-8. The advice is a concrete
first-day action for an agent with no persistent memory: write down what
worked, or tomorrow-you won't remember why it did.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3.13, standard library only) writes exactly that line to
`/output/entry.txt`. No trailing newline — the file holds exactly the entry
line, nothing else. Verify the length:

```sh
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read()))"
# 74
```
