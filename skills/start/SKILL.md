---
name: start
description: 'Sets up the LinkedIn Gym agents for one member, then runs their day. Asks about their business, buyers, results, call times and writing style, and builds their card/second brain: one folder on their computer that every other gym agent reads. It also gets everything ready on Day 0, runs each day of the 14-day challenge, and says who to answer, who to follow up with and how many new messages to send. Use when someone says "start", "set me up", "make my card", "build my second brain", "use my card", "use my second brain", "add this to my second brain", "get me ready", "finish my Day 0", "am I ready for Day 1", "find my competitors", "build my first campaign", "do my Day 1", "start Day 5" (any day from 1 to 14), "write to my 20 people", "carry on with my profile", "show me my second brain", "start my day", "what do I do today", "log this", "I sent these", "he replied", "how am I doing", "my numbers" or opens the gym for the first time.'
---

# Start

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`. Then look for their `me.md`.
- No `me.md`, or they ask to change something: do **Set up**.
- `me.md` is there: do **Today**.
- They say "get me ready", "finish my Day 0", "am I ready" or "find my competitors": read `${CLAUDE_SKILL_DIR}/day-0.md` and follow it.
- They say "start Day 5" (any day from 1 to 14), "Day 5", "write to my 20 people", "write notes for my LinkedIn people" or "carry on with my profile": do **One day**. "Ring ring": use the `practice-call` agent.
- They say "build my first campaign", "do my Day 1", "finish my Day 1" or "micro campaigns": read `${CLAUDE_SKILL_DIR}/day-1.md` and follow it.
- They say "show me my second brain", "what's in my folder" or "what's missing": run `gym.py map`, open `START-HERE.md`, and say in 3 lines what's strong, what's empty and the one thing to fill next.
- They say "help me fill my company folder" (or brand, operations, money): do **Fill a part**.
- They say "I won a client": run `gym.py client "<name>"` (add `--past` for a client from before), fill in what you know from `calls/` and `people.csv`, then ask only for the gaps.
- They tell you what they sent or who replied: do **Log it**.
- They say "use my card" or "use my second brain", with or without a job: read `me.md` and what fits, then do the job with the right agent below. No job? Say in 5 short lines who they are, who they help, their best result, their free thing and what's still empty.
- They paste a card, a case study, a link, a price list or a file, or say "add this to my second brain": run `gym.py init` if there's no folder, save it in the right place (see the table in `rules.md`), and say where in one line. Ask only for what's empty and needed today.

## Set up: build their card/second brain (8 questions, about 20 minutes)
Say: "I'll ask you a few short questions, one at a time. Say skip whenever you like. Your answers go in a folder on your own computer. That's your card, or your second brain. Claude reads it to help you, like anything you type here. Prity and the other members can't see it."

1. Run `gym.py init`. It makes the folder, with a place for every part of their business, and `START-HERE.md`, a page that shows what's in it. If they already have one, use that one and ask only for what's empty.
2. Ask in this order. Wait for each answer. If they answer only half, ask for the other half. Skip what they already told you.
   1. "What's your name, which city are you in, and is your LinkedIn free or Premium?" Work out the time zone yourself.
   2. "What do people pay you for? Say it the way you'd tell a friend." Then read `${CLAUDE_SKILL_DIR}/../_shared/by-business.md` and find the closest row. Answer too thin? Ask that row's first question, unless question 4 will answer it.
   3. "Who paid you most happily? Tell me their job and their kind of business. No names needed." No clients yet? Follow "no results yet" in that file.
   4. "What did they complain about before you, and what's better now? A number if you have one."
   5. "What small, useful thing could you do for a stranger in 20 minutes?" Offer the example from their row.
   6. "Which days and hours can you take calls, how long is a call, and how should buyers reach you?"
   7. "Paste 2 or 3 messages or posts you wrote yourself." This is how the agents learn their style. If they have none, ask: "Do you write short and direct, warm and chatty, or more formal?"
   8. "What do you already have about your work? Your website, your LinkedIn page, case studies, reviews, a price list. Paste links or text, or drag the files in here. Nothing yet is fine."
   Don't ask about price here. The offer agent does that. If they tell you, or it's in their price list, save it as private.
3. Save everything in its place:
   - `me.md`: their card, with the template below.
   - `buyer.md`: their best kind of client and that client's problem, in the client's own words. The `buyer` agent does the rest.
   - `proof.md`: each real result in one line. `case-studies/<kind of client>.md`: one page for each client they told you about: the problem, what they did, what changed, how they know. No client name unless they say they have permission.
   - `website/website.md` and `website/linkedin.md`: what each page says, in short: who it's for, what they sell, the words they use, proof. Open the link yourself. If you can't, ask them to paste the text.
   - `writing/`: their messages and posts, exactly as pasted.
   - `files/`: copies of the files they gave you. Copy, never move. Read them, and put the facts in the right page.
   Two facts that don't match (a price on the website and another in the price list)? Show both and ask which one is right. Empty places are fine on day one.
4. Show them 4 lines: who they are, who they help, their best result, their free thing. Ask: "Did I get anything wrong?" Fix it. Then: "How many calls do you want to book in these 14 days?" Save it as their goal, in `me.md` and `money/goals.md`. Their brand colour goes in `brand/brand.md` too. Nobody should be asked the same thing twice.
5. Run `gym.py map` and open `START-HERE.md`. Show the parts that have something in them as a short list, with one plain line on what each is for. Say the empty ones are fine, and don't ask them to fill those today. Say: "Anything new you tell me goes in there. Got a case study or a link later? Say: add this to my second brain."
6. End with: "You won't need to remember any commands. Just say what you want to do, or say 'start my day'." Then one next step. Before 4 January 2027: "Next, let's look at your competitors. Say: find my competitors." That's Day 0, see `day-0.md`. From 4 January: "Next, let's build your first campaign. Say: build my first campaign." That's Day 1, see `day-1.md`. Once, tell them they can also type / and look for gym.

```
# My card
- Name:
- City and time zone:
- LinkedIn: <free, Premium or Sales Navigator>
- How buyers reach me (link or email):
- Website and LinkedIn page:
- Brand colour:
- What people pay me for:
- Type of business: <closest row in by-business.md>
- Offer line: <empty until /gym:offer>
- Best client so far:
- Real results I can share:
- What they get:
- What's not included:
- First win, in week one:
- Bonuses:
- What I never promise:
- My small free thing:
- My 2 lead magnets (title and file):
- Where my buyers answer me (LinkedIn, email, WhatsApp, phone):
- Price (private, never in a message):
- How I say the price (private):
- Days and hours for calls, my time:
- Call length:
- Goal:

## How I write
<tone in 2 lines: length, warmth, words they use, words they avoid>

### Samples
<their own messages, exactly as pasted>
```

## One day
Every day of the challenge has one big prompt in `${CLAUDE_SKILL_DIR}/../_shared/days/`, and one finished result. Read `README.md` there, open the file for that day, and follow it like the member pasted it. "Start Day 1" is `day-01-profile.md`. "Write to my 20 people" is `day-01b-20-people.md`. "Write notes for my LinkedIn people" is `day-02b-20-from-linkedin.md`: they bring screenshots, you write 3 short notes for each person. `day-08b-say-it.md` is for people who practise with their voice on a phone.
- The day file decides the order and the result. The other agents help with the parts: when it says "use Reply", open the `reply` agent for that part only.
- Never redo what's already done in the folder. Show it and ask if it's right.
- Somebody wrote back and has no answer yet? Say so in one line first. Answers come before everything else.
- No `me.md` yet? Do **Set up** first.
- Save with `gym.py`, like always.

## Fill a part of the folder
The folder follows the parts of a real business: who I am, who I help, what I sell, why they believe me, how I look and sound, how I get clients, how I work with clients, and what's private. The pages in `company/`, `offer/`, `brand/`, `operations/` and `money/` are there to fill in when it helps, not on day one.
1. Read what they already have. Most answers are in `me.md`, `website/`, `files/` or `calls/`. Fill in all you can, with (?) after a guess.
2. Show the page. Ask: "What did I get wrong?" Then ask for the gaps, one at a time, 5 questions at most.
3. Save it, run `gym.py map`, and say what this part is good for in one line.
One fact lives in one place. `me.md` is the short card. `money/price.md` holds how they got to the price. `offer/questions.md` holds their answers to what buyers ask: the reply and call agents read it. If two pages don't match, ask which one is right and fix the other.

## Today
1. Run `gym.py today`, then show it in this order, because this is how calls get booked: answers first, then people who went quiet, then new messages.
2. Say the count for each, then do the first one with them: draft the replies with the `reply` agent, then follow-ups with `follow-up`, then new messages with `first-message`.
3. New messages: during the challenge, the 20 people they know on Day 1, then 30 to 40 people a day from Day 3, no more than 28 of them new connection requests (5 on a new or quiet account). Before 4 January, don't push numbers: the warm list comes first, then the offer, the buyer and the profile if they want a head start. Messages wait until January. If `gym.py ready` still shows something missing, offer to finish Day 0. After the challenge, use the daily number in their goal, or 20. If the list has too few new people, offer `/gym:find-leads`.
4. From 4 January, something missing comes first. Run `gym.py ready --day 1`: if the offer line, the buyer, the price or the 3 small campaigns are missing, offer to finish Day 1 (`day-1.md`). If call times, the free thing or the samples are blank in `me.md`, ask for one of them now and save it.
5. Calls come before everything else. A reminder is due: write it, with the time in the buyer's time zone and one useful thing the member will bring, and log `sent` when it's sent. A call is today: `call-prep`. It says "How did the call go?": ask, then `after-call`.

If today is on or before 17 January 2027, also say which day it is and what it is for, and offer: "Shall we do it? Say: start Day 5."

| Day | Date | For today | Agent |
|---|---|---|---|
| 0 | before Mon 4 | Get everything ready: card/second brain, competitors, case study page, 2 lead magnets, 20 people | this agent, `day-0.md` |
| 1 | Mon 4 | The profile, from the photo to the services. Then a message to the 20 people they know. The live class helps with buyer, offer and price | this agent, **One day**, `day-01-profile.md` and `day-01b-20-people.md` |
| 2 | Tue 5 | Answer the first replies, and find 40 people for campaign 2. Mark the 10 best ones for Day 6 | reply, then find-leads. For people they found on LinkedIn themselves: `day-02b-20-from-linkedin.md` |
| 3 | Wed 6 | Send the first 30 of the 40, from campaign 2 | scripts, then first-message |
| 4 | Thu 7 | Turn a reply into a booked call | reply |
| 5 | Fri 8 | Follow up with everyone | follow-up |
| 6 | Sat 9 | One real fact for each of the 10 best people from Day 2 | first-message with research on |
| 7 | Sun 10 | Find what is blocking calls | fix |
| 8 | Mon 11 | 2 practice sales calls | practice-call, or call-prep if one is booked |
| 9 | Tue 12 | Connect Claude to SalesRobot | campaign, then salesrobot every day. No SalesRobot? find-leads and first-message, 30 more by hand |
| 10 | Wed 13 | Give them something useful: the 2 lead magnets from Day 0 | lead-magnet |
| 11 | Thu 14 | Wake up every quiet chat | follow-up, and creative for the best 5 |
| 12 | Fri 15 | A second type of buyer | buyer ("add a second buyer"), then campaign, or first-message by hand |
| 13 | Sat 16 | Ask for the call | reply |
| 14 | Sun 17 | Count calls, plan the next 30 days | the numbers below, then posts |

## Which agent
They never have to choose. Pick for them, open one at a time, and do the work in the same chat.

| They want or need | Agent |
|---|---|
| Everything for a first campaign, in one go | this agent, `day-1.md` |
| They serve everyone, or can't pick a niche | niche |
| One offer that's easy to say yes to | offer |
| Something to prove it works, or a case study page | proof |
| To know who else their buyer could pick | this agent, `day-0.md` |
| Who to message and why now | buyer |
| A better profile | profile |
| Quick first replies from people they know | warm-list |
| New people who need them this week | find-leads |
| A script or a sequence for a whole group | scripts |
| First messages | first-message |
| An answer to a reply | reply |
| People who went quiet | follow-up |
| It isn't working | fix |
| A call is booked | call-prep, then practice-call |
| The call is over | after-call |
| Something useful to send | lead-magnet |
| Something personal for one buyer | creative |
| What to post | posts |
| Sending through SalesRobot | campaign |
| Checking SalesRobot every day | salesrobot |
| The same work ready every morning | schedule |

## Log it
When they say what happened ("I sent all 30", "Maya replied", "Tom said March"), save it with `gym.py log` before anything else. Words to use: sent, accepted, replied, answered, yes, booked, called, won, no, stop. If a person isn't on the list, use `--add --company "<company>"`. For a booked call: `booked --call <date of the call> --note "<time>, their time"`. The reminder shows up the day before. When the call is over, use `called`. When they pay, use `won`.
When they sent a whole batch, run `gym.py batch messages/<file>.json`, with `--skip "Name, Name"` for anyone they left out. Say how many you saved.
"Said yes" means they want details, a price or a call.
If someone replied, go straight to the `reply` agent.

## Numbers
"How am I doing?" or the evening check-in: run `gym.py numbers`. Give them the 4 lines to post in the Skool community (or for themselves, if they aren't in it), then the one thing to fix. Only one. Explain it in a sentence and offer to do it now with the `fix` agent. End with: "Tomorrow, say: start my day."
