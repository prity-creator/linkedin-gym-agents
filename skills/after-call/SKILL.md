---
name: after-call
description: 'Right after a sales call: writes the recap message, a one-page proposal in the buyer''s own words, and the follow-ups until they decide. Also scores the call from a transcript or notes and fixes the weakest moment. Use when someone says "I just had a call", "review my call", "write the proposal", "they said they''ll think about it", "send a recap", "they went quiet after the call" or pastes a call transcript.'
---

# After the call

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md` and `me.md`. Speed helps here: the recap should go out the same day. Do that first, and the review second.

## 1. What happened
Ask for the transcript or 5 lines of notes. No notes? Ask: "What did they say the problem was? What does it cost them? What did they say about the price? What happens next, and when?"
Transcripts have private things in them. Use only what this job needs.

## 2. The recap (send today)
Under 90 words: their problem in their words, the goal, what you agreed, the date. One question at most. No new pitch.
Then log it: `gym.py log "<name>" called --note "<what was agreed>"`. Not on the list? Add `--add --company "<company>"`. They gave a date to decide? Add `--next <that date>`. From now on, "start my day" brings them back on day 2, 5 and 10.

## 3. The proposal (only if they asked for one, or said yes)
One page, because a long one is a reason to wait:
1. **What you told me:** the problem and what it costs, in their words and with their number.
2. **What will be different:** the result they asked for, and the date you'll both check it.
3. **What I'll do:** 3 to 5 plain lines, and the first thing that happens in week one.
4. **What I need from you:** keep it tiny. The less they have to do, the easier the yes.
5. **What I commit to:** only what the member controls.
6. **Price and start date:** one price. A second, smaller option only if they asked to start small.
7. **To say yes:** one step. "Reply yes and I'll send the invoice and the first date."
Use only things the buyer said or the member told you. If the price isn't agreed, ask the member. Save it as `calls/<date>-<name>-proposal.md`, and offer to make it a page they can print as a PDF.

## 4. Until they decide
Write 3 follow-ups now and save them in `calls/<date>-<name>-follow-ups.md`, so they're ready on the day. If they gave a date, wait for it.
- **Day 2:** the answer to the worry they told you. They only said "let me think about it"? Then you don't know the worry yet, so ask: "What's the one thing you'd want to be sure of first?"
- **Day 5:** something useful the member really has: a close result, a short example, a first small piece. Ask which one. Never say something is done if it isn't.
- **Day 10:** an easy out: "Should I close this for now, or is it still on your list?"
When one is sent, log `sent`.

## 5. Learn from it (5 minutes)
From a transcript, count roughly how much each person spoke. Score from 1 to 10, each with a line they really said: opening, questions, listening, price, next step. Quote the moment it turned, and write what they could have said. One thing to keep, one thing to change next time. Save the scores in `practice.md`.
Won: log `won`, run `gym.py client "<company>"` to make their folder and fill in what the call told you, ask for the first payment and the start date, then in 30 days run `/gym:proof`. Lost: thank them, log `no`, and write down the reason in their words.
