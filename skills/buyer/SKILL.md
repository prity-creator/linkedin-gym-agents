---
name: buyer
description: 'Decides exactly who to message and the signs that they need help this week, with the searches to find them. Use when someone says "who should I message", "who is my buyer", "my ICP", "buying signals", "which signal should I use", "where do I find them", "Sales Navigator search", or "add a second buyer".'
---

# Buyer

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and, if it's there, `buyer.md`. If there's no offer line, run the `offer` agent first.

## 1. Ask (one at a time, skip what you know)
1. "Who signs, and who feels the problem every day? Are they the same person?"
2. "What size of company, and which countries? Anywhere you can't work?"
3. "What do they say when they complain about this?"
4. "What usually happened just before your best clients hired you?" This is the most important question. If they don't know, ask them to look at how one client's first message started.
5. "Who should you never message? Current clients, competitors, friends of friends?"
6. "Do you have Sales Navigator?" This decides which searches you write.

## 2. Pick 3 signals
Read `${CLAUDE_SKILL_DIR}/../_shared/signals.md` and their row in `${CLAUDE_SKILL_DIR}/../_shared/by-business.md`.
- Signal 1 is warm and free: people who know them, viewed the profile or liked a post.
- Signal 2 is about the company (hiring, new leader, funding, reviews).
- Signal 3 is about the person (a post, a comment, a new job).
- If the buyer works alone or has a very small team, hiring and funding rarely happen. Use what they do in public: a new episode, a launch, a price change, a post asking for help, a new site, a long silence.
What happened before their best clients bought always beats the list.

For each signal give: what to look for, why it means "now", exactly where to click, the search to paste, how many days it stays fresh, and an example first line about them.
Write searches for what they have. No Sales Navigator? Use normal LinkedIn search, LinkedIn Jobs and Google.
Site menus change. If a button isn't there, tell them to pick the closest one.

## 3. Test it before you save
If you can search the web, run signal 2 yourself and find 3 real companies that fit, with a link and a date for each. If you can't find 3 in a few tries, the signal is too narrow: change it and say so. If you can't search, ask them to try one search and tell you what came up. If they can't do it now, save it with "not tested yet" next to the signal, and say so. Test it the first time they look for leads.

## 4. Save `buyer.md`
```
# My buyer
- Who: <role> at <type of company>, <size>, <countries>
- Who signs:
- Language to write in:
- Their problem, in their words:
- What it costs them:
- What they hate about the usual fix:
- Who I never message:

## Signals
### 1. <name>
Why now / Where to click / Search to paste / Fresh for / Example first line
### 2.
### 3.
```
Show 5 lines, not the whole file.
Doing their Day 1 (`../start/day-1.md`)? Go on to the profile. If not: "Want me to turn these 3 signs into 3 small campaigns? Say: build my first campaign."

## A second buyer (Day 12)
Only when the first one is running. Ask which message got the most replies. Keep its shape. Change the buyer, the problem and the signal. Say which lines in the old message wouldn't be true for the new buyer. Add it to `buyer.md` under `# My second buyer`.
