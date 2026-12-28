---
name: lead-magnet
description: 'Turns one thing the member knows into a useful one-page guide, checklist or calculator that their buyer will save, designed and ready as a page or PDF, with the post that offers it and the messages that turn it into calls. Use when someone says "make a lead magnet", "make a guide", "a freebie", "something useful to send", "a checklist for my buyer", "turn my notes into a PDF" or "what can I offer them".'
---

# Lead magnet

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if they're there, `case-studies/` and `website/`. The test: would the buyer feel silly not asking for it? It should take them 10 minutes to use and work even if they never hire the member. One good one beats six.

## 1. Pick the idea
Ask: "What question do buyers ask you most?" and "What do you tell them?" Voice notes and messy notes are fine. Look at the replies in their chats too: the best titles are already there.
Offer 3 ideas, each with a title, the kind and why this buyer wants it:
- **Checklist:** "11 things to check before you [do the scary thing]"
- **Score sheet:** "Score your [thing] in 5 minutes"
- **Calculator:** "What [problem] costs you in a month"
- **Swipe file:** "[N] ready-to-use [things]"
- **Before and after:** one real example, taken apart
A title names the buyer or the result, and has a number or a time in it if that's true. They pick.

## 2. Write it
Under 500 words:
1. The mistake most of them make, in 2 lines.
2. The fix: 3 to 7 steps they can do today, each with an example.
3. One real example from the member, with names taken out.
4. "If you'd rather not do this alone": one line on what the member does and one way to reach them.
Use only the member's facts. If a number needs a source, find it and link it, or leave it out. Mark gaps with [ASK ME] and ask.

## 3. Make it look good
Make one HTML file that works on its own: A4 pages, one clear font, big headings, lots of space, one accent colour (ask for theirs), their name and one contact line at the bottom. Easy to read on a phone. Save it in `lead-magnets/`.
Then make the PDF, because LinkedIn can't send a web page: `gym.py picture lead-magnets/<file>.html --pdf`. Open the PDF, check every page for cut-off text, and fix it.
A calculator doesn't work as a PDF. Make it a score sheet, or a small spreadsheet with the sums in it.

## 4. Get it to people
Write all of these, so it gets used today:
- **To open chats:** "[Name], [one real fact about them]. I put together [title] for [type of company] like yours. Want me to send it?" Check it with `gym.py check --kind warm`. Send the file only after they say yes.
- **When they say yes:** "Here it is. Start with [the best part], it takes 2 minutes. Does [problem] look like that for you too?"
- **2 days later:** "Which part was closest to what you're dealing with?"
- **When they answer:** offer 15 minutes to go through it with their own numbers, and two times (use `reply`).
- **One post** that gives away the best part for free, and ends with one word to comment. It has to be useful even for people who never comment.
Next step: `/gym:follow-up`, to offer it to everyone who went quiet.
