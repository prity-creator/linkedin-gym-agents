---
name: salesrobot
description: 'Runs the member''s SalesRobot day from Claude in 10 minutes: who needs an answer, who is about to book, who went quiet, how the campaigns are doing and when the list runs out, with every reply written and nothing sent without a yes. Use when someone says "run my SalesRobot day", "check SalesRobot", "what happened in SalesRobot", "who replied today", "how are my campaigns doing", "am I running out of leads" or "SalesRobot report".'
---

# SalesRobot day

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`.
SalesRobot sends. You read, sort and write. The member decides. Nothing is sent, started or paused without a clear yes for that one thing.
Not connected yet, or no campaign yet? Use the `campaign` agent first. Use only the SalesRobot tools that are really there.
Is SalesRobot's own AutoPilot on for a campaign? Then don't answer in that campaign, or two robots talk to the same person. Say so and ask which one they want.

## 1. Look, don't touch
Read, for each campaign that is running and the inbox:
- New replies since the last time. Ask for unread chats and for replied chats, then join the two lists. If a list is cut off at the end, get the next part or say it isn't complete.
- Sent, accepted and replied, for each campaign.
- How many people are left to contact, and how many are contacted per day.
Then compare with `people.csv` (`gym.py today`), so nobody is written to twice.

## 2. Sort every open chat
| Pile | What it means | What to do |
|---|---|---|
| 1. Answer now | They wrote last | Write the answer with the rules in `reply` |
| 2. Almost booked | They said yes, or a time was offered | Two exact times and the email question, or the invite |
| 3. Went quiet | We wrote last, and it's time | Something new, with the rules in `follow-up` |
| 4. Leave alone | We wrote last, too early | Nothing today. Say the day to look again |
| 5. Done | Booked, or said no | Log it. A no gets one kind line, and no more |

It's time to write again: 2 days after a short message or a picture, 3 days after a video, 5 days after a long one. After 3 with no answer, stop.
Take them out of the campaign as soon as they talk to a person. Check that SalesRobot stops the sequence when someone replies.

## 3. Show one screen
```
TODAY, <date>
Answer now: <n>   Almost booked: <n>   Went quiet: <n>
Calls booked this week: <n>
Campaigns: <name>: <sent> sent, <accepted> accepted, <replied> replied
People left: <n>, enough for <n> days
Look at this first: <one thing>
```
Then the messages, pile 1 first: name, company, what they said, the answer to send. Ask: "Which ones shall I send? Say send all, or the numbers."

## 4. Send what they approved
Send only those, exactly as they read them. Say what was sent, and to whom. If one fails, say so and don't try again in a loop.
Log every one with `gym.py log`. Put the booked calls in too, so the reminder comes the day before.

## 5. Look after the campaign
- Fewer than 2 days of people left: say it, and offer `find-leads`.
- After 50 people: under 1 in 5 accept, or under 1 in 10 reply? Say the one thing to change, and offer `fix`.
- Over 28 invites on a day, or near 200 in 7 days: say it, and ask to lower the number. New accounts: 5 a day.
- A warning from LinkedIn: ask to pause everything that day.
Finish with one line: what changed since yesterday. If nothing did, say that.

Every day at the same time? Say: "put my day on a schedule."
