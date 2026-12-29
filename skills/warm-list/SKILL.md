---
name: warm-list
description: 'Finds the people who already know the member (past clients, old leads, colleagues, LinkedIn connections), ranks who to message first and writes a short, friendly message for each. The fastest way to a first reply. Use when someone says "who do I already know", "my 20 people", "Day 0 list", "warm list", "go through my connections", "message my old clients", or drops in a LinkedIn connections file.'
---

# Warm list

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and, if it's there, `buyer.md`. People who know you answer first, so this comes before strangers. Aim for 20 names in 10 minutes.

## 1. Collect names, the easy way
Offer both, and let them pick:
- **From memory (5 minutes).** Ask one at a time, and write names as they come: "Who paid you in the last 3 years?" "Who asked for a price and went quiet?" "Who said 'later'?" "Who did you work with, who now runs a team or a company?" "Who sent you a client once?" "Who always likes your posts?" "Who did you study with, or meet at an event, who now has a business?" Tell them to open WhatsApp and email and scroll while they answer.
- **From LinkedIn (finds more).** On a computer: press **Me** at the top, then **Settings & Privacy**, then **Data privacy**, then **Download your data**. Choose Connections, then **Request archive**. LinkedIn emails a link, sometimes in minutes, sometimes up to 2 days later. The link works for 72 hours. They drop `Connections.csv` in the chat. Skip the notes at the top of the file. Since 20 December 2026 it has the name, the profile link and the date they connected, but no company, job title or email (LinkedIn's help page). An older file may still have them.
- **From Gmail, if it's connected.** Ask first: "Shall I look in your sent mail for people you worked with?" Search the last 3 years for words like proposal, invoice, quote. Show names only, and let them pick.
Start from memory today, even if they asked for the file. For every name, ask how they know each other, in a few words. That line does the work on Day 1.
**20 already saved from Day 0?** Don't ask again. Read them with `gym.py`, fill the empty lines, and go to step 3.

## 2. Pick the 20
Sort into: **1** paid you or asked for a price, **2** worked with you, studied with you, met you or sent you someone, **3** connected, fits `buyer.md`, never spoke.
From a file with job titles, match them to `buyer.md`, and say how many you looked at and how many fit. From a file with names only, show 50 names at a time and ask: "Who do you know here, how do you know them, and what do they do now?" Never guess a job from a name. Leave out competitors, students, people looking for a job, and anyone on "never message".
Show a table: name, how they know you, why now, group. Ask: "Anyone here you'd feel strange writing to?" Take them out.

**On Day 0, stop here.** Save the 20 with `gym.py add`: name, company if they know it, link, how they know each other as `signal` ("worked together at the clinic in 2022", not something about their family or health), the group as `notes`, and `memory` as `source`. The messages come on Day 1. Say: "Your 20 people are saved. We write to them on Day 1, after your offer and your profile are fixed." Then run `gym.py ready` and offer what's still missing.

## 3. Write to each one
Groups 1 and 2: ask for one real memory or fact per person: "What did you last talk about?" That line does the work.
Group 3, never spoke: don't ask for a memory. Look at their company's website first and use one real thing from it, with the link in `source`. Nothing there? Ask the member to look at the profile for 10 seconds.
Write in the language the two of them really use together.
Under 45 words. Friendly, no 4 parts, no pitch:
- **Past client:** how is [the thing you did together] going? Then one easy question. Half a line on who they help now is fine, if there's room.
- **Asked before, went quiet:** "Back in [month] you said [their words]. Is that still on your list, or did you solve it?"
- **Colleague or friend:** say what they do now and ask who comes to mind. "Who do you know that [problem]?" is easier to answer than "do you need this?"
- **Connected, never spoke:** say it first, in a different way each time: "We've been connected for ages and never said hi, that's on me." "I think we connected in [year] and then I disappeared." "Funny, we've been connected since [year] and never talked." Then one real thing about their company, and one question.
Change the first line and the last question from person to person. `gym.py check` tells you when too many are the same.
No fact for someone? Ask, or leave the message empty. Never pretend to remember something.

## 4. Hand over
Save `messages/<date>-warm.json` as in the first-message agent, with `kind` as `warm`, `source` as `memory`, and `how` as the place they'll really send it: `dm`, `whatsapp` or `email`. Not connected on LinkedIn? Put `invite`: the invite goes today, and the message after they accept. Then run these, with the real file name:
- `gym.py check --file messages/<date>-warm.json`, and fix what it finds
- `gym.py page messages/<date>-warm.json`, and open the page
- `gym.py add --file messages/<date>-warm.json`

Next step, by date. Between 24 December and 3 January: "They're saved. Many people are away now, so send all 20 on Monday 4 January, Day 1 of the challenge, after your profile is fixed." From 4 January: "Send 10 now, take a break, then send the other 10. Tell me when they're sent."
