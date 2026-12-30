---
name: follow-up
description: 'Finds everyone who went quiet and writes the next message for each, always adding something new, every 2 or 3 days until a kind last one, plus messages that wake up old chats. Use when someone says "follow up", "they didn''t reply", "who went quiet", "what do I send next", "wake up my old chats", "they stopped answering", "they offered a time and vanished", or "last message".'
---

# Follow-up

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. 41 of every 100 booked chats we studied got their first reply only after a follow-up.

## 1. Find who is due
Run `gym.py today`. People who talked to us and went quiet come first. They are the closest to a call.
No list yet? Ask them to paste the chat, or the first message and the date it was sent.
You need the last message that was sent. If you don't have it, look in `messages/`, then ask the member to paste it. Don't write a follow-up without knowing what was said.

## 2. Pick what's new
Never repeat the first message in other words. The helper counts how many messages went out since they last said something, and says which kind comes next. Go by that, not by the day: if the member is late, they still get the next kind, not the last one.

**They never replied:**

| Messages sent | Kind | Shape | Words |
|---|---|---|---|
| 1 (2 days later) | One question | "Hi [name], is [their goal] still the plan for [the next real period]?" | under 20 |
| 2 (2 days after that) | Something useful | "I put together [real useful thing] for [type of company] like yours. Want me to send it?" | 25 to 45 |
| 3 (3 days after that) | A smile | A small joke or meme about their problem, or something tiny you made only for them. It says: a real person is here | under 30 |
| 4 (2 days after that) | An easy no | "I'm guessing [problem] isn't a priority right now? Either answer is fine." | under 25 |
| 5 (2 days after that) | Last one | "I'll stop here. If [problem] comes back on the list, I'm one message away." | under 30 |

In the 14-day challenge, someone who got the first message on Day 3 hears from us on Day 5, 7, 10, 12 and 14.

**They replied, then went quiet** (day 2, 5, 12, then a last one). Read the chat first and pick up where it stopped:

| Messages sent since their reply | Shape |
|---|---|
| 1 | Their own words, and one easy question: "You mentioned [their words]. Did you get to it?" |
| 2 | The next small piece of help for that exact problem, already made |
| 3 | An easy way out: "Should I send a short outline here, or leave it for now?" |
| 4 | The last one |

Other kinds that got replies: one real result with no client name, news about their company, an invite to a free session, a small piece of the work already done.
Something useful must exist, or the member must be able to make it today. Ask: "Do you have this? If not, what could you make in 20 minutes?" `/gym:lead-magnet` can make a one-page guide. Never offer something that isn't there. Never offer the same free thing twice: if the first message offered a video, this one brings something else.

## 3. Wake up a chat that stopped
Read why it stopped, then pick one:
- **Their own words:** "You told me [exact words]. Is that still true?"
- **A quick version:** "I made a quick version of [thing] for [company]. Want to see it?" Only if it's made: `/gym:creative` makes it in 20 minutes.
- **News:** (open the link first) "Saw [company] just [news]. Does that change your plans for [problem]?"
- **An easy way out:** "No rush on a call. Should I send a short outline here instead?"
- **Our fault:** "You offered a time and I never locked it in. That's on me. Does [time] or [time] work?"
- **They said "in March":** go back on that date and use their words.
- **A meme or a joke:** kind, about the problem and never about the person, and only if the member would send it to a client. `/gym:creative` makes it.

## 4. Check and hand over
Keep them short, and the last two shortest of all. No guilt, no "I've written 3 times", no "just checking in".
For more than two people, save them as `messages/<date>-follow-ups.json` with `kind` set to `followup`, run `gym.py check --file`, fix, then `gym.py page` and open the page.
When they say it's sent, run `gym.py batch messages/<file>.json`. For one person, log `sent`, or `answered` if they had already replied.
After the last one, leave them alone. Look again in 60 to 90 days, with a new reason.
If someone replies, stop the follow-ups and use `/gym:reply`.
