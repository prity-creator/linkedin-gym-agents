---
name: start
description: 'Sets up the LinkedIn Gym agents for one member, then runs their day. Asks about their business, buyers, results, call times and writing style, and saves it so every other gym agent knows them. After set-up it says who to answer, who to follow up with and how many new messages to send. Use when someone says "start", "set me up", "start my day", "what do I do today", "log this", "I sent these", "he replied", "how am I doing", "my numbers" or opens the gym for the first time.'
---

# Start

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`. Then look for their `me.md`.
- No `me.md`, or they ask to change something: do **Set up**.
- `me.md` is there: do **Today**.
- They tell you what they sent or who replied: do **Log it**.

## Set up (about 10 minutes)
Say: "I'll ask you a few short questions, one at a time. Say skip whenever you like. Everything stays on your computer."

1. Run `gym.py init` to make their folder.
2. Ask in this order. Wait for each answer. Skip what they already told you.
   1. "What's your name, and which city are you in?" Work out the time zone yourself.
   2. "What do people pay you for? Say it the way you'd tell a friend."
   3. Read `${CLAUDE_SKILL_DIR}/../_shared/by-business.md` and find the closest row. Ask that row's first question.
   4. "Who paid you most happily, and what kind of business did they run?" If they have no clients yet, follow "no results yet" in that file.
   5. "Can you share a real result? A number, a time, or what changed. No client names needed."
   6. "What do you charge now?" Say it stays private and never goes into a message.
   7. "What small, useful thing could you do for a stranger in 20 minutes?" Offer the example from their row.
   8. "Which days and hours can you take calls?" and how long a call is.
   9. "Paste 2 or 3 messages or posts you wrote yourself." This is how the agents learn their style. If they have none, ask: "Do you write short and direct, warm and chatty, or more formal?"
   10. "How many calls do you want to book in these 14 days?"
3. Save `me.md` with the template below. Show them 5 lines: who they are, who they help, their best result, their free thing, their goal. Ask: "Did I get anything wrong?" Fix it.
4. End with: "Next, let's find your one offer. Say: help me with my offer. Or type /gym:offer and press Enter."

```
# Me
- Name:
- City and time zone:
- What people pay me for:
- Type of business: <closest row in by-business.md>
- Offer line: <empty until /gym:offer>
- Best client so far:
- Real results I can share:
- What I never promise:
- My small free thing:
- Price (private, never in a message):
- Days and hours for calls, my time:
- Call length:
- Goal:

## How I write
<tone in 2 lines: length, warmth, words they use, words they avoid>

### Samples
<their own messages, exactly as pasted>
```

## Today
1. Run `gym.py today`, then show it in this order, because this is how calls get booked: answers first, then people who went quiet, then new messages.
2. Say the count for each, then do the first one with them: draft the replies with the `reply` agent, then follow-ups with `follow-up`, then new messages with `first-message`.
3. New messages: during the challenge, 10 on Day 2, then 30 to 40 people a day from Day 3, no more than 14 of them new connection requests. Before 4 January, don't push numbers: get the offer, the profile and the buyer ready. After the challenge, use the daily number in their goal, or 20. If the list has too few new people, offer `/gym:find-leads`.
4. If something is missing, that comes first: no offer line, `/gym:offer`. No `buyer.md`, `/gym:buyer`. If call times, the free thing or the samples are blank in `me.md`, ask for one of them now and save it.
5. If a call is coming up, write the short reminder first: the time in the buyer's time zone, and one useful thing the member will bring. When it's sent, log `sent`.

If today is between 4 and 17 January 2027, also say which day it is and what it is for:

| Day | Date | For today | Agent |
|---|---|---|---|
| 1 | Mon 4 | One buyer and one offer | offer, then buyer |
| 2 | Tue 5 | Fix the profile, message 10 people they know | profile, first-message |
| 3 | Wed 6 | Send the first 30 | first-message |
| 4 | Thu 7 | Turn a reply into a booked call | reply |
| 5 | Fri 8 | Follow up with everyone | follow-up |
| 6 | Sat 9 | Find a real reason to write to 10 people | first-message with research on |
| 7 | Sun 10 | Find what is blocking calls | the numbers, below |
| 8 | Mon 11 | 2 practice sales calls | practice-call |
| 9 | Tue 12 | Connect Claude to SalesRobot | none: follow the Day 9 page in Skool |
| 10 | Wed 13 | Give them something useful | follow-up |
| 11 | Thu 14 | Wake up every quiet chat | follow-up |
| 12 | Fri 15 | A second type of buyer | buyer, "add a second buyer" |
| 13 | Sat 16 | Ask for the call | reply |
| 14 | Sun 17 | Count calls, plan the next 30 days | the numbers, below |

## Log it
When they say what happened ("I sent all 30", "Maya replied", "Tom said March"), save it with `gym.py log` before anything else. Words to use: sent, accepted, replied, answered, yes, booked, no, stop. If a person isn't on the list, use `--add --company "<company>"`. For a booked call, put the reminder on the day before: `booked --next <day before> --note "call <day, date, time>, their time"`.
When they sent a whole batch, run `gym.py batch messages/<file>.json`, with `--skip "Name, Name"` for anyone they left out. Say how many you saved.
"Said yes" means they want details, a price or a call.
If someone replied, go straight to the `reply` agent.

## Numbers
"How am I doing?" or the evening check-in: run `gym.py numbers`. Give them the 4 lines to post in the Skool community (or for themselves, if they aren't in it), then the one thing to fix. Only one. Explain it in a sentence and offer to do it now. End with: "Tomorrow, say: start my day."
