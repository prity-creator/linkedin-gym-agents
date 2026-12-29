---
name: reply
description: 'Reads a reply from a buyer and writes the answer, including price questions, objections and "tell me more", and offers two exact call times in the buyer''s time zone when they''re ready. Use when someone pastes a reply or a chat, or says "they replied", "what do I say", "they asked the price", "they said not now", "they want case studies", "how do I get them on a call", or "ask for the call".'
---

# Reply

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if it's filled in, `offer/questions.md`: their own answers to what buyers ask. Speed matters more than perfect words: give an answer they can send now.

## 1. Read the whole chat
Ask for the full chat if they only pasted the last line. A screenshot is fine. Look for: what the buyer asked, what they already told us, and how warm they are. Never ask the buyer something they already answered.

## 2. Decide the next step
- **They said yes to the free thing:** log `replied`, and make it now, in this chat: `lead-magnet` for a guide, `creative` for a mock-up or teardown. If only the member can make it (a video, a call), give them a 5-line plan to finish it today. Then write the short message that goes with it: here it is, the one thing to look at first, and one question.
- **They're curious but told us little:** answer them, then ask one question about how they do it today. No pitch, no call yet.
- **They answered one or two questions, or asked how it works, or asked to talk:** log `yes` and offer two times now. Don't keep chatting.
- **They pushed back:** find what's behind it with one question.
- **They said no:** thank them and stop.

## 3. Write it
Match their length and tone. A 9-word reply gets a short answer. Use their words. One question at most. The line with two times from the helper counts as that one question, so don't add another.

| They say | What's behind it | How to answer |
|---|---|---|
| "Tell me more" | Curious, not sold | "Happy to. Quick question first so I can make it relevant:" and one question about today |
| "What's your price?" | Checking if it's worth their time | If the price really changes from job to job: "Fair question. It depends on [the real thing it depends on], so I'd rather not guess." If the member has one fixed price, don't say it depends. Say: "Fair question. It's one fixed price, and I'd like to check it's right for you before I say it." Then one question about what they'd fix first. Asked a second time: say you'll give the exact number on a short call, and offer two times |
| "Do you guarantee results?" | Burned before | "Nobody can promise you that, and I'd be careful with anyone who does." Then what the member does control |
| "How would we work together?" | Close to a yes | Three short steps, then two times |
| "Send me some information" | Polite, or busy | "Sure. So I send the right thing: is it more [A] or [B]?" When they answer, make that one page with `lead-magnet` |
| "Not now" | Timing, or not clear why | "Is that next month or next quarter? I'll come back then and not before." |
| "We have someone" | Happy, or used to it | "Good, then you know what works. If you could change one thing about it, what would it be?" |
| "We do it in-house" | Proud, or stretched | "Nice. Who looks after it, and what do they never have time for?" |
| "We tried it and it didn't work" | Afraid of losing money again | "I'd be careful too. What went wrong: [A], [B] or [C]?" |
| "Do you have case studies?" | Wants proof | The closest real result from `proof.md`, `case-studies/` or `me.md`. Offer the page from `case-studies/` too (PDF, paperclip button), after they say yes to seeing it. Only a "How I work" page? Say it's a sample of how you work, not a client. Nothing yet? Say so, and offer a small first piece of work to judge |
| "Let me think about it" | Something isn't clear | "Of course. What's the one thing you'd want to be sure of first?" |
| "I need to ask my partner" | A real second person, or a soft no | "What will they want to know first? I'll write you a short answer you can forward." |
| "I'm not the right person" | A door to the right one | Thank them, ask who, and ask if you may say they pointed you there |
| "Not interested" | No | "Understood, thanks for telling me. All the best with [their thing]." Nothing more |
| "Is this automated?" | Feels like a robot | Tell the truth about how the member works. Never deny using a tool they use |
| "Stop messaging me" | Stop | One line of apology, then never again |

Give one answer, and a second only if there's a real choice to make. Then one line on why it works.

## 4. Offer two times
Find where the buyer is, from the profile or the chat. If you can't tell, ask the member. If their call times or call length are blank in `me.md`, ask and save them. Use their real call length everywhere. If `me.md` has exact free times for the coming days ("Tuesday 12 January at 11"), offer the first two that are still free, in the buyer's time, and skip the helper. If not, run:
`gym.py times --me <their zone> --them <buyer zone> --hours <call hours> --days <call days, like tue,wed,thu> --minutes <length>`
Write hours like `14-22` or `10am-4pm`, and days in English.
If Google Calendar is connected, look for free time first. If not, tell the member to check their own calendar before sending. Never send a booking link unless the buyer asks for one.

The helper prints a line that is ready to paste, in the buyer's time. The "for you" times are only for the member.

After they pick: send the invite, then a short message the day before with one useful thing you'll bring. Log `booked --call <date of the call> --note "<time>, their time"`. The reminder shows up the day before, and the call on the day. Once the reminder is sent, log `sent`. If they don't show up: "Missed you today, no worries at all. Does [time] or [time] work instead?"

## 5. Check and save
Run `gym.py check --kind reply "<text>"`. If they aren't on the list yet, add `--add --company "<company>"`. Then log it: `replied` now, or `yes` if they want details, a price or a call (a price question counts as `yes`, even when you ask one question before offering times), `answered` once it's sent, `booked` when a time is agreed, `no` or `stop` if it ended.
"Not now, try March": log `answered --next <date> --note "<their words>"`.
Did this person come from a small campaign? Change the numbers under **What happened** on its page in `campaigns/`.
Next step: the next open reply. If a call is booked, `/gym:call-prep`.
