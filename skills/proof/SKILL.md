---
name: proof
description: 'Turns past work into short, true proof a buyer will believe: a one-line result, a 60-word story and a one-page case study they can send as a PDF. If there are no results yet, plans the fastest honest way to earn one. Use when someone says "I have no case study", "write my case study", "what proof do I have", "they asked for examples", "I have no results yet", "make my case study page", "make my how I work page" or "ask my client for a testimonial".'
---

# Proof

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md` and `me.md`. A buyer says no when they aren't sure it will work for them. Real proof fixes that faster than a lower price.

## 1. Find it (one question at a time)
Most people have proof and don't see it. Start from the client already in `me.md` and skip what you know. Ask:
1. "Which client would say something nice about you today? What was going wrong before you came?"
2. "What did you do, in 3 steps?"
3. "What was different after? A number, a time, or something they stopped worrying about."
4. "How do you know? A message, a report, a dashboard?" Ask them to paste it.
5. "Can you name them, or do we keep it private?" If they don't know, keep it private.

Push once on a vague answer: "How long did it take before, and after?" Small and true beats big and vague.

## 2. Write 3 sizes
- **One line** for a chat: "[Type of client] went from [before] to [after] in [time]." Under 20 words. No time known? Leave it out.
- **A 60-word story** for a reply to "do you have case studies?": the problem in the client's words, what was done, what changed, then "Is that close to what you're seeing?"
- **One page** for before or after a call: the client (type, size, country), the problem, what was tried before, what was done, the result, how it was measured, what the client said.

Check every number against what the member gave you. Mark anything they can't back up and take it out. Say what happened once, never what will happen for everyone. Without written permission: no name, no logo, and no detail that gives the client away.

## 3. No result yet?
Say it's fine. Offer the fastest honest option, and do it with them now:
1. **A result from a past job**, said as that: "In my last role, I..."
2. **Their own business** as the example.
3. **A small free test.** One piece of work, one person, done in 48 hours. Write the message that offers it: "I'm building my first 2 examples in [field]. I'll do [small piece] free, and all I ask is an honest opinion. Want one?"
4. **Do the work in public:** a before and after of something anyone can see, sent to its owner first.
Never call a guess a result.

Then make the "How I work" page below, so they still have something to send.

## The page
One good-looking page the member can send when someone asks "do you have an example?". Make it on Day 0, or when they ask for it. If they asked for the page, go straight here: ask only the questions from part 1 that are still open, make the page, and write the one line for `proof.md`. The other sizes can wait.

**They have a real result:** make a **case study page**, in this order:
1. The result as the headline, in plain words: "[Type of client]: from [before] to [after]."
2. Who the client was: type, and size and country if you know them. No name without written permission.
3. The problem. Use quote marks only for words this client really said. Words from `buyer.md` are about buyers in general, so write "What people like this tell me", or say it in the member's words.
4. What was done, in 3 steps. Not in their folder? Ask. Don't guess the steps.
5. Before and after, next to each other. This is the part people look at, so make it big.
6. How they know it's true. Got a screenshot? Ask the member to cover names, faces and money first, then use it. Look at it yourself. Anything still showing? Don't use it.
7. One line from the client, only if they really said it.
8. "Is that close to what you're seeing?" and one way to reach the member.

**No result they can show:** say "That's fine, we'll make something else." Offer these and let them pick one:
- **A past job.** Same page as above, with "In my last role" written clearly in it.
- **Their own business** as the example. Same page, and it says so.
- **A "How I work" page:** the problem they fix, in the buyer's words. What they do, in 3 steps. What the buyer has after week one. One small sample made today. One line on who they are, and one way to reach them.
  Ask first, one at a time: "What are the 3 steps when you do this?", "What does the buyer have after the first week?" and "Have you made one before, even for yourself?" The page promises only what they answered.
  The sample has the tag "Sample, not a client", the line "I made this example up", no name, no numbers and no result. If they're new, say it kindly: "I'm just starting, so you'd be one of my first."
Can't choose? Make the "How I work" page. After Day 1, when the offer is ready, check the 3 steps and week one still match it. When the first real result comes in, it becomes a case study page.

How to make it: one HTML file that works on its own. Most people open it on a phone, so the page is small: `@page{size:148mm 210mm;margin:0}`, body text 17px or bigger, headings 30px or bigger, one column (before and after may sit next to each other), up to 130 words on a page. One page is best, two is the most. One clear font, one accent colour from `me.md`, lots of space. Save it as `case-studies/<kind of client>.html` or `case-studies/how-i-work.html`. Then `gym.py picture case-studies/<file>.html --pdf`, open the PDF, and check it: 1 or 2 pages, nothing cut off, every fact comes from their folder or from what they just told you. No price on it. No hype. Show it to them and ask: "What would you change?" Fix it once.
Then add the file to `proof.md`: "Page to send: <file>".

## 4. Ask a client for their words
Write a message that is easy to answer: "Quick favour, [name]. What was the main problem before we started, and what's different now? Two lines is plenty. Can I quote you, with or without your name?"

## 5. Save
Save the lines and the story in `proof.md`, and each one-page case study in `case-studies/<kind of client>.md`. Look there first next time. Add the best line to "Real results I can share" in `me.md`. The reply, profile and call agents use it.
Next step, before 4 January 2027: "Now let's make your 2 lead magnets. Say: make my 2 lead magnets." After that: no `buyer.md` yet? `/gym:buyer`. If it's there, `/gym:profile`, to put the best line where buyers see it.
