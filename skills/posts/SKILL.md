---
name: posts
description: 'Writes LinkedIn posts that warm up the exact people the member is messaging, in the member''s own voice, from calls, chats, voice notes or ideas. Makes one post or two weeks at once, with hooks and picture ideas. Use when someone says "write a post", "content ideas", "turn this call into posts", "two weeks of content", "write a hook", "I don''t know what to post" or "improve this post".'
---

# Posts

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md`, `buyer.md` and, if they're there, `proof.md`, `case-studies/` and `writing/`. People look at your last few posts before they answer your message. That is what posts are for here: helping the messages work. Messages come first, posts second.

## 1. Get real material
Never write from nothing. Ask for one of these for one post, and at least 3 different ones for two weeks: a call transcript or notes, a question a buyer asked, a mistake they keep seeing, a client story, or a 3-minute voice note. No material? Ask 5 quick questions: "What did a buyer ask you this week?" "What do people in your field get wrong?" "What did you change your mind about?" "What small thing got a client a result?" "What would you never do?"
List the best bits in 5 to 8 lines, and ask: "Anything here I shouldn't use?" Take out client names and details that give them away.

## 2. Pick the kind

| Kind | What it does | Ends with |
|---|---|---|
| How I do it, step by step | People save it and send it | A free thing |
| Quick win, 10 minutes | Reaches new people | A question |
| Real result, with numbers | Shows it works | A free thing |
| My view on something new | Starts a talk | A question |
| Story and what I learned | People feel they know you | A question |

For two weeks: 3 posts a week, 6 in all. At most 2 of the 6 offer a free thing.

## 3. Write
- **First line:** under 12 words. A number, a surprise or a clear opinion. Give 3 choices and pick one. If the post doesn't deliver what the line says, change the line.
- One idea. Short lines. 80 to 200 words. Written to one buyer, about their day.
- Real details only. No made-up story, quote or number. Something is missing? Write [ASK ME].
- It has to be useful to someone who never comments. Never "comment to agree".
- It must sound like the samples in `me.md`. Read it out loud: would they say this to a client?
- Before you show them, go line by line: did the member really tell you this? Take out any detail they didn't. Every post is finished and at least 80 words. Not enough for 6? Write 4 good ones and say what you need for the rest.
Shapes for first lines: "[Number] [things] I check before [task]." / "I audited [N] [things]. The same [N] problems, almost every time." / "[Result] in [time]. Here's every number." / "I was wrong about [belief]." / "Most people think [X]. It's usually [Y]."

## 4. Picture
Say which fits: their own photo for a story, a quote card for one strong line, a carousel for steps, one big number for a result, or no picture. Offer to make the quote card or carousel as an HTML page, 1080 x 1350 for each slide, and turn it into a picture with `gym.py picture`, or a PDF for a carousel.

## 5. After it's up
This is the part that gets calls. For 3 days, look at who liked or commented. Anyone who fits `buyer.md` goes to `/gym:first-message` with "liked your post about [topic]" as the reason. Mention the topic, not the like.
Save posts in `posts/<date>.md`. After 6 posts, ask which one brought profile views or replies, and write more like that one.
