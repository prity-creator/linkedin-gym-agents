# LinkedIn Gym agents

22 agents that help you go from "I do everything" to booked calls on LinkedIn.
Made by Prity Kar for the Ultimate 14-Day LinkedIn Gym Challenge.

They ask you about your business first, and build your **card/second brain**: one folder on your computer with who you are, what you sell, who you help, your case studies, your website and how you write. Then every agent reads that folder and works for **your** offer, **your** buyers and **your** way of writing.

**Don't want to install anything?** Every agent also has a copy-paste version, with nothing to install: see [COPY-PASTE.md](COPY-PASTE.md).

## Install (2 minutes)

You need [Claude Code](https://claude.com/claude-code) and a paid Claude plan. Open Claude Code and paste these two lines, one at a time. Press Enter after each:

```
/plugin marketplace add prity-creator/linkedin-gym-agents
```

```
/plugin install gym@linkedin-gym
```

If it asks where to install, choose your user account, so it works in every folder. Then start a new session and type:

```
/gym:start
```

**Using the desktop app, or did that not work?** Open the Terminal and paste these two there, one at a time. Then restart the desktop app: it will have the agents too.

```
claude plugin marketplace add prity-creator/linkedin-gym-agents
```

```
claude plugin install gym@linkedin-gym
```

## Your card/second brain

The first agent makes a folder called `LinkedIn Gym` on your computer:

```
LinkedIn Gym
  START-HERE.md   the front page: every part, what's in it, what's still empty

  me.md           who I am: your card, with your offer, your call times and how you write
  company/        who I am: your story, who does what, what you never do

  buyer.md        who I help: your one buyer, and the signs that they need you now
  competitors.md  who I help: who else they could pick, and how you're different

  offer/          what I sell: what happens after a yes, and your answers to what buyers ask

  proof.md        why they believe me: your real results
  case-studies/   why they believe me: one page for each client

  brand/          how I look and sound: colours, logo, banner, your words
  profile.md      how I look and sound: your headline, banner and About
  website/        how I look and sound: what your website and LinkedIn page say
  writing/        how I look and sound: messages and posts you wrote yourself

  campaigns/      how I get clients: one page for each group you write to
  people.csv      how I get clients: everyone you wrote to, and what happened
  messages/  leads/  lead-magnets/  posts/  calls/

  clients/        how I work with clients: one folder for each client who said yes
  operations/     how I work with clients: what you do when they start, and every week

  money/          private: your price and your goals
  files/          private: price list, photos, PDFs

  CLAUDE.md       tells Claude to read all of this
```

Say "use my card" or "use my second brain" in any folder, and Claude finds it. Want to see what's in there and what's missing? Say "show me my second brain". Got something new? Say "add this to my second brain". Empty parts are fine: you fill them when you need them. Already have the folder from an older version? The new parts are added the next time you say "show me my second brain" or "set me up", and nothing you wrote is changed. You made it with the copy-paste version first? The agents use the same folder, so you don't start again.

## The agents

You don't have to remember the commands. Say it in your own words and the right agent opens.

| | Type this | Or say | What you get |
|---|---|---|---|
| **Set up** | `/gym:start` | "Set me up", "Start my day" | Set-up once. After that: who to answer, who to follow up with, how many new messages |
| | `/gym:start` | "Start Day 1", up to "Start Day 14" | The whole day, step by step, with one finished result |
| | `/gym:start` | "Build my first campaign" | Day 1 in one go: niche, offer, price, profile, 3 small campaigns, and a message for each of the 20 people who know you |
| | `/gym:niche` | "Help me pick my niche" | Your options scored, and one kind of buyer for 14 days |
| | `/gym:offer` | "Help me with my offer" | One buyer, one offer that's easy to say yes to, and a price you can say out loud |
| | `/gym:proof` | "I have no case study" | One line, a short story and a case study. No results yet? The fastest honest way to earn one |
| | `/gym:buyer` | "Who should I message?" | Your buyer, 3 signs they need help now, and the searches to find them |
| | `/gym:profile` | "Fix my profile" | Photo, a designed banner, headline, button, About, Featured and services, one step at a time |
| **Get replies** | `/gym:warm-list` | "Who do I already know?" | 20 people who know you, and a message for each |
| | `/gym:find-leads` | "Find me people who need me this week" | A checked list with the reason to write now |
| | `/gym:scripts` | "Write my scripts" | Two full sets of messages, built on 8 scripts from Prity's real campaigns |
| | `/gym:first-message` | "Write messages for these people" | A short message for each person, from one real fact, with copy buttons |
| **Turn replies into calls** | `/gym:reply` | "They replied, what do I say?" | The answer to send, and two call times in the buyer's time zone |
| | `/gym:follow-up` | "Who went quiet?" | The next message for each person, always with something new |
| | `/gym:fix` | "It isn't working" | The one thing blocking your calls, fixed in the same chat |
| **Win the call** | `/gym:call-prep` | "I have a call tomorrow" | One screen: who they are, what to ask, the likely worry, your price line |
| | `/gym:practice-call` | "Play the buyer" | A practice sales call, a score, and your weakest line made better |
| | `/gym:after-call` | "I just had a call" | The recap, a one-page proposal and the follow-ups |
| **Do more** | `/gym:campaign` | "Set up my SalesRobot campaign" | Your best message, sent inside safe limits. Nothing starts without your yes |
| | `/gym:salesrobot` | "Run my SalesRobot day" | Who to answer, who went quiet, how the campaigns do. Every reply written, nothing sent without your yes |
| | `/gym:schedule` | "Put my day on a schedule" | Your list ready every morning, and your numbers every evening |
| | `/gym:lead-magnet` | "Make a guide for my buyer" | A finished one-page guide, and the messages that offer it |
| | `/gym:posts` | "Write a post" | Posts in your voice that warm up the people you message |
| | `/gym:creative` | "Make them a mock-up" | A mock-up, a teardown, a video script or a meme for one buyer |

**Getting ready before Day 1?** Say "set me up for the LinkedIn Gym", then "find my competitors", "make my case study page", "make my 2 lead magnets" and "warm list". At the end, ask "am I ready for Day 1?"

**In the 14 days?** Say "start Day 1", "start Day 2" and so on. Every day has one big prompt and one finished result. No agents? The same prompts are on the [gym website](https://linkedin-gym-kit.vercel.app/prompts.html), with a copy button, and in [skills/_shared/days](skills/_shared/days). On Day 1 there are two: "start Day 1" for your profile, and "write to my 20 people". On Day 2 there are two as well: "start Day 2", and "write notes for my LinkedIn people" for the people you found yourself. After the 14 days, say "start my day" and it picks for you.

## Good to know

- **Nothing is sent without you.** You read every message, check the fact and send it yourself. If you use SalesRobot, a campaign starts only when you say "start".
- **Your answers stay in a folder on your computer:** `LinkedIn Gym`, usually in Documents. Claude reads them when you use an agent.
- **It never asks for your LinkedIn password.** SalesRobot is optional. LinkedIn's rules don't allow automation tools, so using one is your choice and your risk.
- **It doesn't make up facts or results.** If it can't find a real reason to write, it tells you.
- **Finding leads is free with web search.** To read LinkedIn, it uses Treg (treg.to). If Treg isn't connected, it shows you how. Most searches cost less than 1 cent, and it always says the price first. It can also use Apify if you have it.
- **It can use the tools you connected to Claude:** your calendar for free call times, your mail and Drive to find people and files, Firecrawl to read websites. It writes drafts only, and never sends an email.
- It works in the language you write in.

## Update

In the Terminal, one line at a time:

```
claude plugin marketplace update linkedin-gym
```

```
claude plugin update gym@linkedin-gym
```

Your answers and your list of people stay as they are.

## Want memes too?

For funny, personal pictures in your DMs, see [meme-outreach](https://github.com/prity-creator/meme-outreach).

**Free to use, not to sell.** Use these agents in your own business, change them, and share them for free. You can't sell them. See [LICENSE](LICENSE) (MIT with the Commons Clause).

No agent can promise you replies or clients. They help you do the right work faster.
