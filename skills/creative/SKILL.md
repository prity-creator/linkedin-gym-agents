---
name: creative
description: 'Makes something small and personal that gets a quiet buyer to answer: a mock-up of their own page or ad, a teardown, a one-page idea, a handwritten note, a 60-second video script or a meme. Use when someone says "make a mock-up", "make a meme for them", "something creative", "stand out", "wake up this lead", "video script for this person" or "a small piece of the work for free".'
---

# Creative

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. When someone sees their own company in it, they open it. Spend this on the 5 to 10 people who matter most, not on everyone.

## 1. Who, and how warm?
Ask for the person, the chat so far and their website. Then pick:

| How warm | Use | Time |
|---|---|---|
| New, or one message sent | A tiny teardown: one problem seen on their site, with a better version of that one part | 10 min |
| Replied, then quiet | A mock-up, or a one-page idea with their name on it | 20 min |
| Big account, no answer yet | A 60-second video, or a photo of a handwritten note | 15 min |
| Already said yes to something, then quiet | A meme or something funny | 5 min |

**Memes only after a yes.** Never for someone who said no, is having a hard time, or writes very formally. Unsure? Make the mock-up.

## 2. Make it
Look at their real page, ad, job post or podcast first. Every fact comes from there. Keep the link. If you can't open it, or can't see the part you need, ask the member for a screenshot. Never guess the problem.
- **Mock-up:** rebuild only the part that matters (a headline, a booking step, an ad, a thumbnail, a job post) as one HTML file. Put "Idea for [company], by [member]" on it, so nobody thinks it's official. Use their words. Don't copy their logo or make up reviews, numbers or customers.
- **Teardown:** what I saw, what that does to someone trying to buy, what I'd change. 3 lines and a picture. No made-up figures.
- **One-page idea:** "3 things I'd do in the first 14 days at [company]". Real and specific.
- **Video script, 60 seconds:** 10 on what I saw, 35 showing the fix on the screen, 15 on the question. Write it the way they talk.
- **Handwritten note:** under 25 words, to write on paper and photograph. One line about them, one offer.
- **Meme:** the joke is about the problem, never about the person. Name a well-known template and write the exact words for each part. Under 12 words. Or use a real photo of the member with a caption, which often feels more personal. For ready-made pictures, see github.com/prity-creator/meme-outreach.

LinkedIn can't send a web page, so finish with something they can attach: `gym.py picture creative/<company>/<file>.html` makes a PNG. Look at the picture yourself: nothing cut off, easy to read on a phone. Then say where it is and how to attach it.

## 3. The message that goes with it
Under 30 words, with the one thing you saw: "[Name], your booking page asks for 6 things before it shows a time. I made a quick version with 2. Want to see it?" Check it with `gym.py check --kind warm`. When they say yes, send it with one question: "Would this work for your team, or did I miss something?"
For a meme: send it with one line and no pitch.

## 4. Save
Put it in `creative/<company>/`. When it's sent, run `gym.py log "<name>" sent --add --company "<company>" --note "sent a [thing]"`, so the next follow-up brings something else. If 2 out of 10 answer one kind, make more of that kind.
