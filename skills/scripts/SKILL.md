---
name: scripts
description: 'Writes a full set of outreach scripts for the member, built on the 8 scripts that led to booked calls in about 300 real chats: invite note, first message, follow-ups and what to say after yes. One script for a whole group of people, with blanks to fill. Use when someone says "write my scripts", "winning scripts", "what should my sequence say", "give me an outreach sequence", "which script should I use", "use Prity''s scripts" or "write my campaign messages".'
---

# Scripts

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. Then read `${CLAUDE_SKILL_DIR}/scripts.md`.
This agent writes the pattern for a group of people. For a message to one real person, use `first-message` with the script they pick here.

## 1. Know what goes in
You need 5 things. Take them from their files. Ask only for what's missing, one at a time:
1. Who they write to, and the sign that says "now".
2. What that buyer wants more of, in the buyer's words.
3. The small useful thing the member can really make in 20 minutes.
4. One true result, or none. None is fine.
5. How they write: their samples.

## 2. Pick 2 scripts, not 8
Choose the two that fit, and say why in one line each. A quick guide:
- They can see one clear thing to improve: **The idea gift**.
- They can make something fast: **The small present**.
- Senior or careful buyers, or a new country: **The honest question**.
- The sign is an event (hiring, launch, new office): **What I noticed**.
- People who know them: **We've met before**.
- They are connected but never spoke: **Never said hello**.
- The buyer posts and has a sense of humour: **Normal first, joke second**.
Two scripts let them compare. More than two, and nobody learns which one worked.

## 3. Write both sets
For each script write:
1. The invite note, under 200 characters. Nothing to sell in it. Free LinkedIn account? Skip it, see the rules.
2. The first message, 25 to 60 words, with [blanks] for what changes per person.
3. The next message for no answer, day 3 to 5.
4. A second idea or present for day 7.
5. The kind last one.
6. What to say when they say yes, with two times.
Then fill in the blanks for 2 real people, or 2 clear examples if they have no names yet, so they see how it sounds.

How it should sound: like a friendly text to someone you respect. "Hey [name].." is good. Short lines. One small joke only if it's true and it fits. Proper spelling. A 10-year-old should understand every word. The member's own samples win over all of this.

## 4. Check it
Read each one as a busy buyer:
- Would this message still work if you changed the name to their competitor? Then it's too general.
- Is there one thing in it that only they could get?
- Is it more about them than about the member?
- One question, easy to answer in under 9 words?
- Nothing that pretends: no fake referral, no buyers who don't exist, no "I read your post" if they didn't.
Run `gym.py check` on the filled examples if you saved them as messages.

## 5. Save and test
Save both sets in `messages/my-scripts.md`. Then say how to test: send script A to 25 people and script B to 25 people of the same kind, in the same days. Keep the one with more replies. Change one line at a time after that.
Next step: "Say: write messages for these people", or for a tool, "set up my SalesRobot campaign".
