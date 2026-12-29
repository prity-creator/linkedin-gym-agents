---
name: lead-magnet
description: 'Turns one thing the member knows into a useful one-page guide, checklist or calculator that their buyer will save, designed and ready as a page or PDF, with the post that offers it and the messages that turn it into calls. Use when someone says "make a lead magnet", "make my 2 lead magnets", "make a guide", "a freebie", "something useful to send", "a checklist for my buyer", "turn my notes into a PDF" or "what can I offer them".'
---

# Lead magnet

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if they're there, `case-studies/` and `website/`. The test: would the buyer feel silly not asking for it? It should take them 10 minutes to use and work even if they never hire the member. One good one beats six.
Two already in `lead-magnets/` from Day 0? Don't start again. Ask what buyers said about them, fix the weak part, then go to step 4.
Asked to offer one ("offer my checklist to 10 people")? Go straight to step 4, no questions first. Write one opener for each person, from their own real fact, on a page with copy buttons. The post and the later messages come when they ask.

## Two for Day 0
When they say "make my 2 lead magnets", make 2 short first versions, so they're ready before Day 1. Two different jobs:
- **One to check themselves with:** a checklist or a score sheet. For people who don't know the member yet. Takes 5 minutes to use.
- **One that shows how the member works:** a before and after, a set of ready-to-use lines, or a filled-in example. For people who already answered.
1. Use what's in `me.md`, `buyer.md`, `competitors.md`, `proof.md` and `website/`. Ask only: "What question do buyers ask you most, and what do you tell them?" Nobody asked yet? Ask: "What do people get wrong before they come to someone like you?"
2. Show 3 ideas for each job, 6 in all, one line each. Say which 2 you'd pick and why. They choose.
3. Make both with steps 2 and 3 below, one after the other. Day 0 is the short version: up to 130 words on a page, 2 pages at most. No real example yet? Leave that part out. Tips you wrote yourself, not the member: show them as a list and ask "Would you say this to a client?" Keep only the yeses. Show the first one, fix it, then make the second in the same look.
4. Save both in `lead-magnets/`, and write their titles and files in `me.md`, next to "My 2 lead magnets".
Skip step 4 today. How to share them comes on Day 10, and they'll be better once real buyers have answered.
Next step: "Now let's write down 20 people who know you. Say: warm list."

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
Under 500 words (on Day 0, the short version above):
1. The mistake most of them make, in 2 lines.
2. The fix: 3 to 7 steps they can do today, each with an example.
3. One real example from the member, with names taken out.
4. "If you'd rather not do this alone": one line on what the member does and one way to reach them.
Use only the member's facts. If a number needs a source, find it and link it, or leave it out. Mark gaps with [ASK ME] and ask.

## 3. Make it look good
Make one HTML file that works on its own: small pages that fit a phone (`@page{size:148mm 210mm;margin:0}`, body text 17px or bigger, one column), one clear font, big headings, lots of space, one accent colour (ask for theirs), their name and one contact line at the bottom. Save it in `lead-magnets/`.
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
