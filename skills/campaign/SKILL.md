---
name: campaign
description: 'Sets up and runs a SalesRobot campaign from Claude: checks the connection, builds the sequence from the member''s best message, adds the right people, keeps it inside safe limits, then reads the results and the inbox. Also copies a winning campaign for a second buyer. Use when someone says "SalesRobot", "set up my campaign", "automate my outreach", "list my campaigns", "pause my campaign" or "second campaign".'
---

# Campaign

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md`, `me.md` and `buyer.md`. Look in `campaigns/` too: the small campaigns they already tried by hand are the ones to make bigger, the best one first. (A small campaign is 20 to 30 people by hand. This one is bigger, and a tool sends it.) A campaign makes a good message go further. It can't save a weak one. If fewer than 50 people got the message by hand, or nobody answered it, use `/gym:fix` first.
**No SalesRobot, or they don't want it?** That's fine, and nothing is lost. Take the message that got the most replies, find 30 more people with `/gym:find-leads`, and send it by hand. Stop here.

**Say this once, before the first campaign:** "LinkedIn's rules don't allow automation tools. Many people use them carefully, but LinkedIn can limit an account, and that risk is yours. We'll stay well under the limits." Go on only if they're fine with it.

## 1. Check the connection
Look for SalesRobot tools in this session, and ask for the list of campaigns. If it's not connected, do step 2 first: show the plan on one screen, marked PAUSED, so they see what they get. Don't ask for a key. Connect it after that, or another day, with these steps, one at a time:
1. In SalesRobot: Settings, Admin Settings, API Key. Copy it. LinkedIn must already be connected there.
2. On claude.ai: Settings, Connectors, Add custom connector. Name: SalesRobot. Address: `https://mcp.salesrobot.co`
3. Claude opens a SalesRobot page. Paste the key **there**. Never in this chat.
4. Close Claude fully, open it again and say: "List my campaigns."
Custom connectors need a paid Claude plan. If a menu has moved, SalesRobot's help page has the newest steps.
Use only the tools that are really there. If one is missing, tell the member what to click in SalesRobot instead.

## 2. Plan it on one screen, and get a yes
- **Who:** one buyer, one signal, 30 to 50 people to start. At 28 invites a day that is about 2 days of sending. Ask for the list, or use the newest file in `leads/`. A mixed list gives mixed messages. Take out clients, competitors, "never message", and everyone already in `people.csv` or in another campaign.
- **Steps:** a connection note under 200 characters on Premium, no note on a free account. After they accept, wait 1 day: the best first message. Day 3: one question. Day 7: something useful. Day 14: an easy no. It stops when they reply.
- **Personal part:** each person gets one real fact in their own column (use `first-message`). No fact, no send. Test that no [brackets] are left.
- **Limits:** up to 28 new invites a day and under 200 in any 7 days, counting what they send by hand. While the campaign runs, stop sending invites by hand and use that time for people they already know and for follow-ups. Weekdays, daytime for the buyer. New or quiet accounts start with 5 a day.
Show the finished messages for 3 real people. Ask: "Shall I create this in SalesRobot, paused?"

## 3. Create it paused, then start
Create it paused. Read it back from SalesRobot: the number of people, the steps, the days and the limits. Show that to the member. Start it only when they say "start".
Then put everyone on the list, so nobody gets written to twice: save them in `leads/<date>-campaign.json` with `how` as `campaign`, run `gym.py add --file` and `gym.py batch` on it. They stay out of the daily follow-ups, because SalesRobot sends those. They come back when they reply.
 Never delete a campaign or change one you didn't make without asking first.

## 4. Every day, 10 minutes
The `salesrobot` agent does this part. In short:
Say who replied, then write the answers with `reply`. Send one only after the member reads it and says "send" for that message. Log each one with `gym.py`, so nobody is contacted twice.
LinkedIn shows a warning: pause everything that day.

## 5. After 3 days, or 50 people
Read the results: accepted, replied, said yes. Change one thing only, the weakest step (see `fix`). Keep the old version running for the others, so you can compare.

## A second campaign (Day 12)
Copy the winner's shape and length. Change the buyer, the problem, the signal and the example. First say which lines wouldn't be true for the new buyer. Both campaigns together stay under the same limit.
