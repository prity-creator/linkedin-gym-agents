---
name: scripts
description: 'Writes a full set of outreach scripts for the member, built on 8 scripts from Prity''s real campaigns and about 300 real chats: invite note, first message, follow-ups and what to say after yes. One script for a whole group of people, with blanks to fill. Use when someone says "write my scripts", "winning scripts", "what should my sequence say", "give me an outreach sequence", "which script should I use", "use Prity''s scripts" or "write my campaign messages".'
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
- They have one good idea that gets the buyer more clients: **The mock-up**.
- They can really bring buyers, or introduce people they know: **The 2 or 3 people**.
- They can make something useful in 20 minutes: **Already made for you**.
- The sign is an event (new office, launch, new job): **Would that be a win?**
- People who know them: **We've met before**.
- They see one small thing they can fix fast: **The 3 day offer**.
- The buyer is hiring or asking for help: **Still looking?**
- Senior or careful buyers, or a new country: **The honest question**.

Check these before you pick:
- **The mock-up**: if their work isn't finding clients, keep the shape: their idea for the buyer, why it works, then "Want me to mock it up for you?"
- **The 2 or 3 people** needs real people they can introduce today. If they still have to find them, write "If I could help you find 2 or 3..". Never let the buyer think someone is waiting when nobody is.
- **Already made for you**: the thing must exist before the message goes out. A number only if they counted it.
- **Would that be a win?** "Congrats!" only for good news. If the problem is a guess, write "I'm guessing".
- **We've met before** with no result yet: end with "How did that go in the end?"
- **The 3 day offer** needs something they can finish in 3 days. If it takes longer, write the real time.
Two scripts let them compare. More than two, and nobody learns which one worked.

## 3. Write both sets
For each script write:
1. The invite note, under 200 characters. Nothing to sell in it. Free LinkedIn account? Tell them to connect with no note, and send the first message after the person accepts.
2. The first message, 25 to 60 words, with [blanks] for what changes per person.
3. The next message for no answer, day 3 to 5.
4. A new idea for day 7, from what they really do.
5. The kind last one.
6. What to say when they say yes: one question first, then two times in the buyer's time zone, inside their call hours.
Then fill in the blanks for 2 real people, or 2 examples marked MADE UP if they have no names yet, so they see how it sounds.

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
Save both sets in `messages/my-scripts.md`. If they belong to a small campaign, put them on its page in `campaigns/` too. Then say how to test: send script A to half of the list and script B to the other half, the same kind of people, in the same days. 25 each is enough to see something. Keep the one with more replies. Change one line at a time after that.
Next step: "Say: write messages for these people", or for a tool, "set up my SalesRobot campaign".
