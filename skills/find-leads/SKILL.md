---
name: find-leads
description: 'Finds people who need the member''s help this week, using a recipe for their type of business, checks each one is real, scores them and says why now. Works with free searches, and faster with Treg or Apify. Use when someone says "find me leads", "find me clients", "who needs me this week", "build a list", "find companies hiring for X", "use treg", "use apify", or drops in a lead file to clean and score.'
---

# Find leads

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. Then read `${CLAUDE_SKILL_DIR}/recipes.md` and pick the recipe closest to them. 10 people with a real reason beat 100 names.

## 1. Agree the search in one message
Say what you'll look for, where, how many and what it costs. For example: "I'll look for US accounting firms that posted a senior role again in the last 14 days. 15 firms, free." Ask "Shall I go?"

## 2. Pick the way
Use the first one that works:
1. **Treg**, if the `treg` tool or command is there. Tell them "Treg is connected". It's also how you read LinkedIn: jobs, posts, people and profiles. Not there? Say so, and offer to connect it (the steps are in rules.md). Search its catalog for the job in plain words (`treg catalog search "job postings"`), then look at the price and how often it finds something (`treg catalog get <id>`). Don't use a tool name from memory: the list changes.
2. **Apify**, if its connector is on. Search its store for the job, and pick one that is well rated, recently updated, and doesn't need a LinkedIn login or cookies.
3. **Free web search** with the searches in the recipe.
4. **By hand**, only if they said no to Treg: give them the link to open, and ask them to paste what they see.

**Money:** say the price before every paid search, start with one small run of 5 to 10, and show what came back before you do more. Never go past the amount they agreed. If they say "skip" to connecting Treg, use the free way. Never ask for a key in the chat.

A file they give you (Sales Navigator, Apify, anything) also works: clean it, then go on from step 3. A file isn't proof: check each fact on a real page before you use it. If you can't, write "not checked" in `source` and don't count it as a strong signal. The list then shows NOT CHECKED YET next to that person.

## 3. Check every one
- It's a real company, still working, and in the right country and size.
- The signal is true. You saw it on a page. Keep the link and the date.
- It's still fresh (see `${CLAUDE_SKILL_DIR}/../_shared/signals.md`). Many job pages don't show "reposted" or how long a role has been open. If you can't see it, use "posted in the last 30 days" and never write "still open after 30 days".
- Company size: use a page that shows it. If you can't find one, write "size not checked". Don't guess.
- Check what would make it a no: remote or on site, the city, a licence, a language, work they don't do.
- They aren't already contacted in `people.csv`, and aren't on the "never message" list.
- They don't sell the same thing as the member. Job boards and staffing firms often show up in hiring searches: take them out.
Throw out what fails, and say how many. Half is normal.

## 4. Find the person
The person who feels the problem or signs for it, from `buyer.md`. In a company under 50 people it's usually the founder. Look on the company's team page first. Not there? Ask Treg who works at that company with that job title, then read their LinkedIn profile: the right person, the right company, still there? Keep the link to the profile. If you're not sure they still work there, write "check".
No name found? Keep the company in a short "find the person" list with the job title to look for. Don't put it in the leads file until there's a name.
Email only if the member needs it, and only one you saw written down or one a paid finder marked as checked. Never guess an email.

## 5. Score out of 100
| Part | Points |
|---|---|
| Fits the buyer | 40 |
| The signal is fresh | 25 |
| The signal is strong, or there are two | 25 |
| You can reach the right person | 10 |
How to give points: the full score only when you saw it on a page. Half when it's likely but not checked. Zero when you don't know. Fresh means: this week 25, this month 15, older 5. Hiring alone is a medium signal (12). Hiring for the exact job the member does, or two signals together, is strong (25).
Under 60, leave them out.

## 6. Hand over
Save `leads/<date>.csv` with these columns first, so the other agents can read it: `name,role,company,link,signal,how`, then `score,why_now,source,date_seen,email`. `signal` is the fact in plain words. `source` is the web address where you saw it. `link` is the person's LinkedIn page, only if you saw it. Leave `how` empty unless you know they're connected.
Show the best 5 in the chat: who, why now, link to the proof. Say how many you checked, how many you kept and what it cost.
Ask before adding them to the list, then run `gym.py add --file leads/<date>.csv`.
Next step: `/gym:first-message` with the top 10.

## Do it again
If there is already a file for today, add `-2` to the name. "Same search as last week": read the newest file in `leads/`, repeat it, and show only new ones. If a recipe worked, write it down in `buyer.md` under "Searches that worked".
