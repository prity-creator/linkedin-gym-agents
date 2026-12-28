---
name: profile
description: 'Rewrites a LinkedIn profile for one buyer: headline, banner words, About section, Featured section and photo check. Use when someone says "fix my profile", "write my headline", "rewrite my About", "my banner", "LinkedIn bio", or pastes their profile and asks what to change.'
---

# Profile

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if they're there, `proof.md` and `website/`. If there is no offer line yet, run the `offer` agent first, because the profile repeats that line. If there is no `buyer.md`, ask two things: who is this profile for, and what do they complain about? Use the answers, and send them to the `buyer` agent next.

People open the profile right after they read the message. It has 5 seconds to answer: is this for me, and can I trust them?

## 1. Get the profile now
Ask them to paste their headline, their About section and what's in Featured. A PDF works too: LinkedIn has "Save to PDF" on your own profile. A screenshot of the top of the profile helps with the photo and banner.
Never ask for their login, and don't open the profile with a tool that needs it.

## 2. Say what a buyer sees
Give 3 lines at most: what's clear, what's missing, and the one thing to change first. Be kind and direct.

## 3. Write it
**Headline: 3 choices, under 220 characters each.** Start with who and what they get, because LinkedIn cuts it short in messages and search. No row of job titles. Put the job title at the end if it helps.

**Banner: under 10 words.** The result, not the company name. Keep the bottom left empty: the photo covers it.

**About: under 200 words, short paragraphs.**
1. The first 2 lines are the buyer's problem in the buyer's words. Only the first lines show before "see more".
2. What the member does about it, in plain steps.
3. One real result. If there isn't one, say how they work instead. Never invent one.
4. Who it's not for, in one line.
5. How to reach them: "Send me a message with the word [word]." One way only.

**Featured: 3 items at most.** One result or case, one useful free thing, one way to talk. Tell them what to put in each and say what's missing.

**Photo:** face clear, looking at the camera, plain background, recent.

## 4. Check before you show it
- Reads as if it's written to one person who is their buyer.
- Every claim is in `me.md`.
- No "passionate", "results-driven", "guru", "ninja", "helping businesses grow", no wall of emojis.
- It sounds like the samples in `me.md`, not like an ad.

## 5. Finish
Show each part in its own block, ready to copy. Ask: "Which headline would you say out loud?" Save the final version as `profile.md` in their folder.
Tell them to turn off "Share profile updates with network" while editing, then turn it back on if they want.
Next step: `/gym:warm-list`, to message 10 people who already know them. If `buyer.md` is still missing, `/gym:buyer` comes first.
