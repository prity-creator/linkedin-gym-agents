---
name: first-message
description: 'Writes the first LinkedIn message for one person or a whole list, each from one real fact about that person, in 4 parts (curiosity, hook, shock, ask), and makes a page with copy buttons. Can research each person first. Use when someone says "write my first message", "write messages for these people", "message this person", "connection note", "personalise this list", "find me a reason to write to them", or pastes names, profiles or a lead list.'
---

# First message

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. The message has one job: get a reply. Not a call.

## 1. Get the people
They can paste names, profile text, a screenshot or a file, or say "use today's list" (people in `people.csv` who weren't contacted yet).
For each person you need: first name, role, company, and **one real fact**. A fact is something that happened, with a date or a place where you can see it.
Ask only what you can't already see, one at a time:
- **Are you already connected?** Connected means a normal message (`how` is `dm`). Not connected means an invite first, then the message after they accept (`how` is `invite`). On Premium the invite carries a note. On a free account it goes without one: see "Keep LinkedIn safe" in the rules. For InMail use `inmail`, for email use `email`.
- **Profile links**, if you don't have them. The Copy page opens each profile from the link. Carry on without them if they don't have them.
- **Why these people?** Only if you can't tell. For example, they viewed the profile.
- **The free thing**, if it's blank in `me.md`: "What could you make for a stranger in 20 minutes?" Save it.

## 2. No fact? Look for one
If you can search the web, look up each person's company: jobs page, news, website, reviews, podcasts, their own posts if public. Use the freshest one, from the last 30 days if you can, 60 at most. Keep the link and the date.
- Make sure it's the right person and the right company. Same names are common.
- Work through a list in groups of 10. Show the first 3 messages and ask "Does this sound like you?" before you write the rest.
- People from a lead list already have a `signal` and a `source` in `people.csv`. Open the source and check it's still true before you use it. If it says "not checked", find proof first. No proof? Use another fact, or put them in the "needs a fact" list.
- Found nothing? Say so. Put them in a "needs a fact" list and tell the member what to look for on the profile. Don't write a general message to fill the gap.

## 3. Write it, in 4 parts
1. **Curiosity.** The fact, said plainly. Start with their first name. No compliment.
2. **Hook.** What that usually means for a business like theirs.
3. **Shock.** One point of view they may not have heard, in one line. An opinion is fine. An invented statistic is not.
4. **Ask.** Offer the member's small free thing as a yes or no question.

25 to 60 words. Blank lines between parts. It must sound like the samples in `me.md`.

Example, from a web agency to a wealth firm (the member really tried the booking page):
> Kevin, I tried booking a review on your website from my phone last night.
>
> It took 6 taps and a PDF form. Most new clients won't get past the third.
>
> The firms winning new money right now aren't better advisers. They're just easier to book.
>
> Want me to send you a 2-minute video of what I'd change?

Example, from a recruiter to a firm that is hiring:
> Daniel, saw you reposted the Senior Accountant role. Still open after 30 days?
>
> That's usually when the team starts covering the gap with late nights, right before tax season.
>
> Most firms only find out in month 3 that the right candidates never saw the post.
>
> Want me to send you 3 vetted profiles for that seat, no strings?

Don't copy the examples. Take their shape.

**Different people need different messages:**
- **Someone who knows them** (past client, old lead): no 4 parts. Ask how one real thing is going, say what they do now in half a line, ask if that would be useful right now. Under 45 words.
- **Viewed the profile or liked a post:** mention the topic, not the view count. One question about how they handle it.
- **Not connected yet:** on Premium, write two things: a connection note under 200 characters (the fact and half an idea, no ask), then the full message for after they accept. On a free account, write only the full message, with `kind` as `first`, `how` as `invite` and `check` as "Send the invite without a note. Send this when they accept." Add a note only for the best 3 people of the month.
- **They sell the same thing as the member:** skip them, or offer to work together.

If the message needs the member to do something first (try the site, read the post), say it in `check`.
In a list, change how the messages start and end. 30 messages with the same last line read like a robot.

## 4. Check and hand over
1. **Take out people who were already contacted.** Look in `people.csv`. If `first_sent` or `closed` is filled in, they don't get a first message: they need a follow-up, or nothing. People on the list with an empty `first_sent` are exactly who these messages are for. Keep them.
2. Save `messages/<date>.json`, a list of:
   `{"name","role","company","link","how","signal","source","kind","message","after","check"}`
   - `link`: their LinkedIn page. `signal`: the fact, in plain words. `source`: the web address where you saw it.
   - `kind`: `first` or `note`. For a note, `message` is the connection note and `after` is the message for when they accept.
   - `check`: what the member has to open or try before sending.
   If there is already a file for today, use `<date>-2.json`.
3. Run `gym.py check --file messages/<date>.json`. Fix everything it finds, then run it again.
4. Run `gym.py page messages/<date>.json` and open the page for them. It has Copy buttons, and a link to each profile and each source.
5. Ask "Shall I put these people on your list?" Then run `gym.py add --file messages/<date>.json`. It never adds anyone twice, and warns you about anyone who was already contacted. Never write over a file in `leads/`.
For one or two people, just show the messages in the chat and add them to the list.

Tell them: read each one out loud, check the fact, then send. No more than 28 connection requests a day, or 5 on a new or quiet account.
Next step: "Tell me when they're sent. Tomorrow, say: start my day, and I'll show who to follow up with."
When they've sent them, run `gym.py batch messages/<file>.json`, with `--skip "Name, Name"` for anyone left out. When someone accepts, log `accepted`: the second message is waiting on the same page.
