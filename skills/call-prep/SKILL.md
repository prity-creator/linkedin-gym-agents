---
name: call-prep
description: 'Gets the member ready for a real sales call in 5 minutes: who the buyer is, what they care about, the 5 questions to ask, the likely worry with an answer, and the price sentence, all on one screen. Also writes the reminder message so they show up. Use when someone says "I have a call", "prepare me for my call", "call tomorrow", "brief me on this person", "remind them about the call" or "they didn''t show up".'
---

# Call prep

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if they're there, `proof.md`, `case-studies/`, `offer/` and `money/price.md`. Then read `${CLAUDE_SKILL_DIR}/../practice-call/call-plan.md`.

## 1. Get the facts
Ask for the chat so far and the time of the call. If you can search the web, look up the person and the company: what they sell, how many people, what happened in the last 90 days, anything they said in public about this problem. Keep the links. Check it's the right person. If you found little, say so.

## 2. One screen, nothing more
```
CALL: <name>, <role>, <company>. <day, time, both time zones>
THEY SAID: "<their exact words from the chat>"
3 THINGS TO KNOW: <each with a link or "from the chat">
MY GUESS AT THE PROBLEM: <one line, marked as a guess>
OPEN WITH: "Are you good for the full <length>? I'd like to ask a few questions first, then I'll tell you honestly if I can help."
5 QUESTIONS: <for this person, in order: today, tried before, the cost, the goal, why now>
IF THEY WORRY: "<the most likely worry>" then "<a short, honest answer>"
PROOF: <the one result closest to them>
PRICE: "It's <price>." Then stop talking.
END WITH ONE OF 3: a start date, a date they'll decide, or a clear no.
```
Leave out the price line if `me.md` has no price, and ask for it.

## 3. Get them to show up
Write two short messages to send:
- **The day before:** the time in their time zone, one useful thing you'll bring, and an easy question. "Tomorrow, 2 PM your time. I'll bring [one thing about their company]. Anything you want me to look at first?"
- **An hour before:** one line and the link.
If they don't show up: wait 10 minutes, then "Missed you today, no worries at all. Does [time] or [time] work instead?" Get the times from `gym.py times`. After two missed calls, offer to help in the chat instead.
When the reminder is sent, log `sent`.

## 4. Two minutes to warm up
Ask them to say two lines out loud: the opening and the price.
Save the page as `calls/<date>-<name>.md`.
Next step: 10 minutes of `/gym:practice-call` with this person as the buyer. After the call: `/gym:after-call`.
