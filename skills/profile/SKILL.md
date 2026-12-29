---
name: profile
description: 'Redoes a LinkedIn profile for one buyer, step by step: photo, a designed banner, headline, the button, About, Featured and the services page. Use when someone says "fix my profile", "write my headline", "rewrite my About", "my banner", "LinkedIn bio", or pastes their profile and asks what to change.'
---

# Profile

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if they're there, `proof.md` and `website/`. If there is no offer line yet, run the `offer` agent first, because the profile repeats that line. If there is no `buyer.md`, ask two things: who is this profile for, and what do they complain about? Use the answers, and send them to the `buyer` agent next.

**The whole profile, or "start Day 1"?** Follow `${CLAUDE_SKILL_DIR}/../_shared/days/day-01-profile.md`. It has 7 parts and asks one question at a time. The steps below are for one part only, or when they have 10 minutes.

People open the profile right after they read the message. It has 5 seconds to answer: is this for me, and can I trust them?

## 1. Get the profile now
Ask them to paste their headline, their About section and what's in Featured. A PDF works too: LinkedIn has "Save to PDF" on your own profile. A screenshot of the top of the profile helps with the photo and banner.
Never ask for their login, and don't open the profile with a tool that needs it.

## 2. Say what a buyer sees
Give 3 lines at most: what's clear, what's missing, and the one thing to change first. Be kind and direct.

## 3. Write it
Write in the language in `buyer.md`, the one their buyers read.
**Look at competitors first, if `competitors.md` is there.** Write down the words all of them use in their headline and banner, and don't use those. No headline saved for one? Ask the member to paste it, 3 lines in all.
**Headline: 3 choices, under 220 characters each.** Start with who and what they get, because LinkedIn cuts it short in messages and search. No row of job titles. Put the job title at the end if it helps.

**Banner: under 10 words.** The result, not the company name. Keep the bottom left empty: the photo covers it.
Make the picture too. Write one simple HTML page of 1584 x 396: a plain background in their brand colour, the banner words big, in the right two thirds, with 60 px of empty space on every side. Nothing else, or one small line with how to reach them. Save it as `brand/banner.html`, run `gym.py picture brand/banner.html --size 1584x396`, and look at the picture yourself before you show it. No brand colour? Offer 2 calm ones.

**About: under 200 words, short paragraphs.**
1. The first 2 lines are the buyer's problem in the buyer's words. Only the first lines show before "see more".
2. What the member does about it, in plain steps.
3. One real result. If there isn't one, say how they work instead. Never invent one.
4. Who it's not for, in one line.
5. How to reach them: "Send me a message with the word [word]." One way only.

**Featured: 3 items at most.** One result or case, one useful free thing, one way to talk. Tell them what to put in each and say what's missing.

What goes in from the folder: the case study page (the PDF in `case-studies/`), one of the 2 lead magnets, and their website or a way to book. LinkedIn takes a link, a PDF, a picture or a post there. If something isn't ready, say which agent makes it.

**Photo:** face clear, looking at the camera, plain background, recent.

## 4. Check before you show it
- Reads as if it's written to one person who is their buyer.
- Every claim is in `me.md`.
- No "passionate", "results-driven", "guru", "ninja", "helping businesses grow", no wall of emojis.
- It sounds like the samples in `me.md`, not like an ad.

## 5. Finish
Show each part in its own block, ready to copy. Ask: "Which headline would you say out loud?" Save the final version as `profile.md` in their folder.
Tell them to turn off "Share profile updates with network" while editing, then turn it back on if they want.
Then give them the clicks, one at a time: their page on LinkedIn, the pencil next to the banner for the picture, the pencil under the photo for the headline, the pencil in About, and "Add profile section" for Featured. Menus move, so tell them to pick the closest one. Ask them to open the profile on their phone and say in 5 seconds who it's for.
Next step: the 3 small campaigns and the 20 messages, if it's their Day 1 (`../start/day-1.md`). If not, `/gym:warm-list`. If `buyer.md` is still missing, `/gym:buyer` comes first.
