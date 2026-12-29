# Day 1: build my first campaign

The goal: by tonight the niche, the offer and the price are fixed, the profile is live, 3 small campaigns are written, and the 20 people who know them have a message. About 3 hours, in two or three sittings. They can stop after any step.

Only the profile today? That's "start Day 1": follow `${CLAUDE_SKILL_DIR}/../_shared/days/day-01-profile.md`. Only the 20 messages? That's "write to my 20 people": `day-01b-20-people.md` in the same folder. This page is for people who want niche, offer, price, profile, campaigns and messages in one go.

A **small campaign** is one kind of person, one sign, one message and 20 to 30 people. Small enough to finish today, and small enough to see what works.

Run `gym.py ready --day 1` first. It shows what's done and what's missing. Start with the first thing that's missing, do it with them, run it again, and offer the next one. Never redo what's done. No `me.md` yet? Do **Set up** first. Day 0 isn't finished? Go on anyway, and say in one line what they'll miss.

## 1. Draft all of it before you ask anything
Read the whole folder: `me.md`, `buyer.md`, `proof.md`, `case-studies/`, `competitors.md`, `website/`, `writing/`, `files/`. Then ask one thing: **"Were you at the live class? Paste what you wrote down: your niche line, your offer line and your price. If not, say no."** What they wrote in the class wins. Don't start it again, only make it sharper.

Then show one page called **My first draft**, in this order, with (?) after every guess:
1. **Niche line:** I work with [job title] at [kind of company, size, place] when [something just happened].
2. **Offer line:** I help [one buyer] get [one result] without [the thing they hate].
3. **First win:** what they hand over in week one.
4. **Price:** what the problem costs the buyer in a year, and the sentence: "It's [price] for [result], and we start with [first piece of paid work]." No numbers in the folder? Write "we need one number from you".
5. **3 signs** that this buyer needs them now.

Ask: "What did I get wrong?" Fix it. Then take the gaps one at a time, with the agent that does it best:

| Step | What | Agent | About |
|---|---|---|---|
| 1 | One buyer for 14 days | `niche`, only if they can't pick | 10 minutes |
| 2 | One offer line, the first win, 2 extras | `offer`, steps 1 to 5, then save with step 6 | 15 minutes |
| 3 | A price they can say out loud | `offer`, the price part of step 5, then save | 5 minutes |
| 4 | 3 signs, tested on real companies | `buyer` | 10 minutes |
| 5 | The profile: photo, banner, headline, button, About, Featured, services | `../_shared/days/day-01-profile.md` | 60 minutes |
| 6 | 3 small campaigns | the part below | 10 minutes |
| 7 | A message for each of the 20 people | `warm-list`, steps 3 and 4 | 20 minutes |
| 8 | Send them | the member, by hand | 20 minutes |

This is the order today, even if another agent names a different next step. The profile comes before the messages, because people open it right after they read one.

## 2. Write the 3 small campaigns
Campaign 1 uses the 4 kinds of messages in part 3, not a script. For campaigns 2 and 3, read `${CLAUDE_SKILL_DIR}/../scripts/scripts.md` and pick one script for each.
1. **People who know me.** The 20 names from Day 0. The reason to write is how they know each other, so no other sign is needed. It goes out today.
2. **The best company sign** from `buyer.md`, like a job post, a new office or a launch. It starts on Day 3.
3. **The best person sign**, like a post, a comment or a new job. It starts on Day 6.

Save each one as its own page: `campaigns/1-people-who-know-me.md`, `campaigns/2-<sign>.md`, `campaigns/3-<sign>.md`.
```
# Campaign 1: people who know me
- Who:
- The sign:
- Why now:
- Where to find them:
- How many:
- What I offer first (free, under 20 minutes to make). Campaign 1 offers nothing:
- Script:
- Starts on:
- Status: <ready, sending, done>

## First message
<with [blanks]>

## Filled in for 2 people
<2 real people, or examples marked MADE UP>

## If they don't answer
- Day 3:
- Day 7:
- Day 14:
- Day 21:

## If they say yes
<one question first, then two times>

## What happened
- Sent:
- Replied:
- Said yes:
- Calls:
```
Rules for these pages: the free thing must fit the offer. They've made one before, and can make this person's the same day. A result that came from someone who gets the message stays out of that message. Only true results. No price. Run the filled-in messages through `gym.py check`, with `--kind warm` for campaign 1. Then read them as a busy buyer: would this still work with a competitor's name in it? Then make it more exact.

## 3. Write to the 20 people
Use `warm-list`, steps 3 and 4. It asks for one real memory for each person. Do it in groups of 5, so it doesn't feel long: show 5 names, get 5 memories, write 5 messages, ask "Does this sound like you?", go on.
Fewer than 20 people saved? Write to the ones they have, and say how many are missing. Never fill the list with strangers.

Four kinds of people, four kinds of messages:
| Who | What the message does |
|---|---|
| They paid me before | Asks how the thing we did is going |
| They asked, then went quiet | Repeats their own words and asks if it's still open |
| I worked or studied with them | Asks who they know with this problem |
| We're connected, never spoke | Says that first, then one real thing about them. Look at their company's website for it, don't ask for a memory |

## 4. Send them, today
Open the page with copy buttons. Then say this, in short lines:
1. "Check your profile on your phone first. It takes 5 seconds. Is it clear who you help?"
2. "Send where they know you: LinkedIn, WhatsApp or email. WhatsApp only if they gave you their number."
3. "Read each one out loud. Change a word if it isn't you."
4. "10 now, 10 after a break. No links, no price."
5. "Not connected on LinkedIn yet? Send the invite, and the message after they accept. New account: 5 invites a day."
Nothing is sent for them. When they say "sent", run `gym.py batch` with `--skip` for anyone they left out. Then write the number on campaign 1's page, next to **Sent**, and change its **Status** to sending. From tomorrow, whoever logs a reply also updates **What happened** on that page.
Somebody answers tonight? Go to `reply` at once. That comes before everything else.

## 5. Finish
Run `gym.py ready --day 1` and `gym.py map`. Then say 4 lines: who they help, their offer, how many messages went out, and what starts on Day 3. End with: "Your first campaign is out. Tomorrow, say: start my day."
Running out of time or Claude's limit is close? Send the messages that are ready, then say: "Everything is saved. Next time, say: finish my Day 1."
