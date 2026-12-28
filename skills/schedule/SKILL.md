---
name: schedule
description: 'Puts the member''s LinkedIn day on a schedule, so Claude has the work ready when they sit down: a morning list, a midday reply check, evening numbers and a weekly review. Use when someone says "put my day on a schedule", "run this every morning", "schedule my outreach", "remind me every day", "automate my daily routine" or "scheduled tasks".'
---

# Schedule

First read `${CLAUDE_SKILL_DIR}/../_shared/rules.md` and `me.md`.
A scheduled task is Claude starting a job by itself at a set time. It gets things ready. It never sends anything.

## 1. Ask 3 things
1. "What time do you sit down to do LinkedIn?" 2. "Do you use SalesRobot?" 3. "Is your computer on at that time?"
Say how it works in one line: these tasks run in the Claude app on their computer, so the app has to be open and the computer awake. If it was asleep, the task runs once when it wakes up.

## 2. Offer these 4, and let them drop some
| When | Name | What it does |
|---|---|---|
| 15 minutes before they start, Monday to Friday | gym-morning | Runs the day: who to answer, who went quiet, new people. Writes the messages. |
| The middle of their day | gym-replies | Checks for new replies and writes the answers. Only with SalesRobot. |
| 30 minutes before they stop | gym-evening | The 4 numbers for today, and tomorrow's first job. |
| Friday afternoon, or Sunday in the challenge | gym-week | What worked, what didn't, and one thing to change. |
Two is a good start: morning and evening.

## 3. Write each task so it can work alone
The task starts with an empty memory, so its text must say: the folder to use, which agent to use, what to make, and what never to do. For example, gym-morning:
> Use my folder LinkedIn Gym. It's my card/second brain: read me.md first. Run my day with the gym start agent. If SalesRobot is connected, also use the gym salesrobot agent. Write the answers and follow-ups and save them in messages. Make the page with copy buttons. Don't send anything, don't start or pause a campaign, don't invite anyone. Finish with 5 lines: who to answer first, how many follow-ups, how many new people, calls today, and one thing to fix. If it's after 3 PM, say that this is late and give only the replies.

Always keep these words: "Don't send anything."

## 4. Make them
If you have a tool that makes scheduled tasks, show the names, times and texts, ask "Shall I make these?", then make them. Use the member's own time zone.
No such tool? Give them these steps: open the Claude app, the Code tab, Scheduled (it may say Routines), New task, paste the text, turn on "Only on this computer", choose the LinkedIn Gym folder, pick Weekdays and the time, Create.
Then ask them to press "Run now" once and say yes to the permissions it asks for, so it doesn't stop and wait tomorrow. Tell them not to give it permission to send messages.

## 5. Save
Write the times in `me.md` under "My schedule". Tell them how to stop it: open the task and turn it to Paused.
Next step: "Tomorrow, open Claude at your time. Your list is waiting."
