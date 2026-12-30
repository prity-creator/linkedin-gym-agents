---
name: fix
description: 'Finds the one thing that is stopping calls, from the member''s own numbers and real messages, then fixes it with them on the spot. Use when someone says "it isn''t working", "nobody replies", "I got replies but no calls", "what am I doing wrong", "review my messages", "halfway check", "Day 7" or feels like giving up.'
---

# Fix

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. They may be tired or worried. Be kind, be exact, and change one thing only. If you change three, nobody learns what worked.

## 1. Look at the facts
Run `gym.py numbers`, show the total, and ask: "Is this everyone, or did you send more outside here?" If they sent more, or there's no list, ask for 5 numbers and use those, not the helper's: invites sent, accepted, people messaged, replied, booked calls. Then ask for 5 real messages they sent and 3 replies they got, good or bad. Read `messages/` if it's there.
Fewer than 50 people messaged? Then it's too early to judge the message. Say so, fix anything clearly wrong, and make sending easier: smaller batches, one fixed time, `/gym:warm-list` for quick replies.

## 2. Find the weakest step
Go from the top and stop at the first one that is weak:

| What you see | What's wrong | The fix, done now |
|---|---|---|
| Few people messaged | The daily habit | One fixed hour, 10 at a time, messages written the night before |
| Under 1 in 5 accept (1 in 4 or more is good) | The profile, or the wrong people | New headline with `profile`, or a warmer signal with `buyer` |
| They accept, under 1 in 10 reply | The first line or the signal | Rewrite 10 messages. Use the reason saved for each person, look one up, or ask. No fact, no message |
| They reply, but don't want more | Pitching too soon, or the free thing is dull | One question about them first, and a better free thing |
| They want more, no call | No time was offered | Two exact times to every warm chat today |
| Calls, no clients | The offer or the call | `after-call` on the last one, then `offer` |

These cut-offs are rules of thumb, not facts about their market. Say that once.

## 3. Read their messages like the buyer
For each of the 5: is there a real fact, does it talk about the buyer, is the question easy, does it sound like a person? Quote the line that loses the buyer, and write it again in their style. Show before and after.

## 4. Do it now
Don't end with advice. Do the fix in this chat: the new headline, 10 rewritten messages, or two times for every open chat.
Write in `fixes.md`: the date, the number before, the one change, and when to look again (3 days, or 25 more people).
End with what is already working. There is always something: say it with the number.
