#!/usr/bin/env python3
"""Helper for the LinkedIn Gym agents. Python 3.9+, nothing to install, nothing leaves the computer.

  gym.py init                                    make the card/second brain folder and the people list
  gym.py where                                   say which folder is used
  gym.py ready                                   what is done for Day 0, and what is still missing (--day 1 for Day 1)
  gym.py map                                     write START-HERE.md: every part of the folder, what's in it, what's empty
  gym.py client "Acme"                           a folder for a client who said yes, --past for one from before
  gym.py add --name "Ana Diaz" --company Acme --role Founder --signal "hiring an editor" --how invite
  gym.py add --file leads/2027-01-06.csv         add many people (.csv or a messages .json), skips anyone already there
  gym.py log "Ana Diaz" sent                     sent, accepted, replied, answered, yes, booked, called, won, no, stop
  gym.py log "Ana Diaz" answered --next 2027-03-01 --note "said March"
  gym.py log "Ana Diaz" replied --add --company Acme    also puts them on the list if they're missing
  gym.py log "Ana Diaz" booked --call 2027-01-12 --note "2 PM their time"    reminder the day before, then the call shows up
  gym.py log "Ana Diaz" called                   the call is over: follow-ups on day 2, 5 and 10 until they decide
  gym.py batch messages/2027-01-06.json          mark everyone in that file as sent, --skip "Ana, Ravi"
  gym.py today                                   who to answer, who to follow up with, who is new
  gym.py numbers                                 sent, replies, yes, calls, and what to fix first
  gym.py check --kind first "message text"       kinds: first, warm, note, followup, reply
  gym.py check --kind first --file messages/2027-01-06.json
  gym.py times --me Asia/Kolkata --them America/New_York --hours 14-22 --days tue,wed,thu --minutes 20
  gym.py page messages/2027-01-06.json           a page with copy buttons
  gym.py picture creative/acme/idea.html         a PNG to attach to a LinkedIn message, --pdf for a PDF, --size 1080x1350

It finds the LinkedIn Gym folder by itself: this folder, then home, Documents, Desktop or OneDrive.
Add --dir "<folder>" to use another one.
Add --date YYYY-MM-DD to act as if it were another day.
"""
import argparse
import csv
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import date, datetime, time, timedelta
from pathlib import Path

COLS = ["name", "role", "company", "link", "signal", "source", "how", "first_sent", "last_sent", "touches",
        "accepted", "replied", "last_reply", "yes", "booked", "call_day", "called", "closed", "waiting_on", "next_touch", "notes"]
GAPS = {1: 2, 2: 2, 3: 3, 4: 2, 5: 2}  # never replied. First message on Day 3 of the challenge: then Day 5, 7, 10, 12 and a last one on Day 14
WARM = {1: 2, 2: 3, 3: 7, 4: 9}  # replied, then went quiet: day 2, 5, 12, then a last one on day 21
CALLED = {1: 3, 2: 5}  # after a call: the first message on day 2, then day 5 and day 10
NEXT_CALLED = {0: "answer their worry", 1: "something useful", 2: "an easy out"}
NEXT = {1: "one question", 2: "something useful", 3: "something that makes them smile", 4: "an easy no", 5: "the last one"}
NEXT_WARM = {1: "one question", 2: "something useful", 3: "an easy no", 4: "the last one"}
HOW = ["invite", "dm", "inmail", "email", "whatsapp", "campaign", "other"]  # campaign: a sending tool does the follow-ups
OLD_NOTES = {"ceaa6f0b12aa57755d00bb863ebcf9c1e64de352", "8b5b15462f06d40ab28dcef0427549b365671940"}  # CLAUDE.md from 1.4 and 1.5
EVENTS = ["sent", "accepted", "replied", "answered", "yes", "booked", "called", "won", "no", "stop"]


def fail(msg):
    print(msg)
    sys.exit(1)


def folder(a):
    if a.dir:
        return Path(a.dir).expanduser()
    here, home, name = Path.cwd(), Path.home(), "LinkedIn Gym"
    if there(here / "me.md"):
        return here
    places = [home / name] + [home / x / name for x in ("Documents", "Desktop", "OneDrive/Documents", "OneDrive/Desktop")]
    for p in places:
        if there(p / "me.md"):
            return p
    if here.name.lower() == name.lower():
        return here
    for p in places:
        if there(p):
            return p
    return places[1] if there(home / "Documents") else places[0]


def there(p):
    try:
        return p.exists()
    except OSError:  # the computer says no to this folder
        return False


def load(d):
    f = d / "people.csv"
    if not f.exists():
        return []
    with f.open(encoding="utf-8-sig", newline="") as h:
        return [{c: (r.get(c) or "").strip() for c in COLS} for r in csv.DictReader(h)]


def save(d, rows):
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "people.csv.tmp"
    with tmp.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, COLS)
        w.writeheader()
        w.writerows(rows)
    try:
        tmp.replace(d / "people.csv")
    except PermissionError:
        tmp.unlink()
        fail("people.csv is open in another program. Close it and try again.")


def locate(path, d):
    p = Path(path).expanduser()
    p = p if p.exists() else d / path
    if not p.exists():
        fail(f"I can't find {path} here or in {d}. If the folder is somewhere else, add --dir.")
    return p


def read_messages(path, d):
    p = locate(path, d)
    try:
        return p, json.loads(p.read_text(encoding="utf-8-sig"))
    except ValueError as e:
        fail(f"{p.name} isn't valid JSON: {e}")


def plain(s):
    """José and Jose are the same person."""
    return " ".join("".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower().split())


KNOWN = re.compile(r"^(memory|gmail|e-?mail|whatsapp|phone|friend|(linkedin )?connections?)\b|^$", re.I)


def known(rows):
    """People who know the member. Strangers from a lead list don't count."""
    return [r for r in rows if KNOWN.match(r["source"])]


def link_key(u):
    u = re.sub(r"[?#].*$", "", u.strip().lower())
    return re.sub(r"^(https?://)?([a-z]{2,3}\.)?", "", u).rstrip("/")


def same(a, b):
    if a["link"] and b["link"]:
        return link_key(a["link"]) == link_key(b["link"])
    if plain(a["name"]) != plain(b["name"]):
        return False
    # one row may not know the company yet: the same name is then the same person, so nobody gets two first messages
    return plain(a["company"]) == plain(b["company"]) or not a["company"] or not b["company"]


def find(rows, name, company="", missing_ok=False):
    n = plain(name)
    hits = [r for r in rows if plain(r["name"]) == n] or [r for r in rows if n and n in plain(r["name"])]
    if company:
        hits = [r for r in hits if plain(company) in plain(r["company"])]
    if len(hits) == 1:
        return hits[0]
    if not hits and missing_ok:
        return None
    if not hits:
        fail(f"Nobody called {name} is on the list. Add them first, or use --add.")
    fail("More than one match. Add --company: " + "; ".join(f"{r['name']} at {r['company'] or '?'}" for r in hits))


def day(s):
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def label(r):
    return ", ".join(x for x in [r["name"], r["role"], r["company"]] if x)


# Every part of the folder, in the order a business grows. (group, place, what it is for, what to say to fill it)
PLACES = [
    ("Who I am", "me.md", "my card: who I am, my offer, my call times, how I write", "set me up"),
    ("Who I am", "company", "my story, who does what, what I never do", "help me fill my company folder"),
    ("Who I help", "buyer.md", "my one buyer, and the signs that they need me now", "who should I message?"),
    ("Who I help", "competitors.md", "who else they could pick, and how I'm different", "find my competitors"),
    ("What I sell", "offer", "what happens after a yes, and my answers to what buyers ask", "help me with my offer"),
    ("Why they believe me", "proof.md", "my real results, one line each", "help me find proof"),
    ("Why they believe me", "case-studies", "a page for each client I helped", "make my case study page"),
    ("How I look and sound", "brand", "my colours, my logo, words I use and words I don't", "help me fill my brand folder"),
    ("How I look and sound", "profile.md", "my LinkedIn headline, banner and About", "fix my profile"),
    ("How I look and sound", "website", "what my website and LinkedIn page say", "add my website to my second brain"),
    ("How I look and sound", "writing", "messages and posts I wrote myself", "add this to my second brain"),
    ("How I get clients", "campaigns", "one page for each group of people I write to", "build my first campaign"),
    ("How I get clients", "people.csv", "everyone I wrote to, and what happened", "warm list"),
    ("How I get clients", "messages", "messages waiting to be sent", "write messages for these people"),
    ("How I get clients", "leads", "lists of people to write to", "find me leads"),
    ("How I get clients", "lead-magnets", "the useful things I give away", "make my 2 lead magnets"),
    ("How I get clients", "posts", "posts I wrote or planned", "write a post"),
    ("How I get clients", "calls", "call plans, notes and proposals", "I have a call tomorrow"),
    ("How I work with clients", "clients", "one folder for each client who said yes", "I won a client"),
    ("How I work with clients", "operations", "what I do when a client starts, and every week", "help me fill my operations folder"),
    ("Private", "money", "my price, how I got to it, and my goals", "help me with my price"),
    ("Private", "files", "my price list, photos and PDFs", "add this to my second brain"),
]
START = {  # first pages for the new folders. A line with nothing after the : counts as empty.
    "company/about.md": """# My company
- How it started, in 2 lines:
- What we do, in one line:
- Who does what:
- Where our clients are:
- What we never do:
""",
    "offer/how-it-works.md": """# What happens after they say yes
- Day 1:
- Week 1, their first win:
- Every week after that:
- What I need from them:
- How we stay in touch:
""",
    "offer/questions.md": """# What buyers ask, and what I say
- How do you charge, and what's included?
- What would the plan be for a business like mine?
- Who does the work?
- Do you have an example from a company like mine?
- What do you promise?
- Can I start small?
""",
    "brand/brand.md": """# How I look and sound
- Main colour:
- Second colour:
- Font:
- Logo file:
- Words I use:
- Words I never use:
""",
    "operations/new-client.md": """# When a client says yes
- Before we start:
- First call, what I ask:
- What I set up:
- First thing I hand over:
- When I ask for a review:
""",
    "operations/every-week.md": """# Every week
- What I do for each client:
- What I send them:
- What I check:
- Tools I use, and what for:
""",
    "money/price.md": """# My price (private, never in a message)
- What the problem costs them in a year:
- One project, price:
- Every month, price:
- Small first step, price:
- How I say it:
""",
    "money/goals.md": """# My goals (private)
- Calls I want in these 14 days:
- Clients I want this month:
- What I want to earn a month:
""",
    "clients/_template/client.md": """# <Client>
- What they do:
- Who I talk to:
- What they bought:
- Started on:
- The problem, in their words:
- What was true before (numbers):
- First win, and the date:
- What changed so far:
- What they said about it:
- Can I use their name?
""",
}


def rooms(d):
    """Make every part of the folder that isn't there yet. Never write over a page they already have."""
    for x in ("case-studies", "website", "writing", "files", "messages", "leads", "lead-magnets", "campaigns", "posts", "calls"):
        (d / x).mkdir(parents=True, exist_ok=True)
    for name, text in START.items():
        if not (d / name).exists():
            (d / name).parent.mkdir(parents=True, exist_ok=True)
            (d / name).write_text(text, encoding="utf-8")
    note = d / "CLAUDE.md"  # Claude reads this by itself whenever the folder is open
    text = (Path(__file__).parent / "second-brain.md").read_text(encoding="utf-8")
    if not note.exists() or hashlib.sha1(note.read_bytes().replace(b"\r\n", b"\n")).hexdigest() in OLD_NOTES:  # an older version nobody changed
        note.write_text(text, encoding="utf-8")
    if not (d / "people.csv").exists():
        save(d, [])


def cmd_init(a, d, today):
    rooms(d)
    cmd_map(a, d, today, quiet=True)
    print(f"Ready: {d}")


def inside(d, name):
    """What a part of the folder really holds: (is there anything, a few words about it)."""
    p = d / name
    if name == "people.csv":
        n = len(load(d))
        return n > 0, f"{n} people" if n != 1 else "1 person"
    if name.endswith(".md"):
        n = len(filled(d, name))
        return n > 0, f"{n} line{'s' * (n != 1)}"
    files = [f for f in p.rglob("*") if f.is_file() and not f.name.startswith(".") and "_template" not in f.parts] if there(p) else []
    if name == "clients":
        n = len({f.relative_to(p).parts[0] for f in files})
        return n > 0, f"{n} client{'s' * (n != 1)}"
    full = [f for f in files if f.suffix.lower() != ".md" or answers(f)]
    return bool(full), f"{len(full)} file{'s' * (len(full) != 1)}" + (f", {len(files) - len(full)} still empty" if len(files) > len(full) else "")


def answers(f):
    """The lines someone filled in. A bare question from the first page doesn't count."""
    bare = {x.strip().lstrip("- ").strip() for t in START.values() for x in t.splitlines()}
    return [x for x in said(f.read_text(encoding="utf-8-sig", errors="replace")) if x not in bare]


def cmd_map(a, d, today, quiet=False):
    """START-HERE.md: the front door of the folder. Made again every time, so it's never out of date."""
    if not quiet:
        rooms(d)  # a folder from an older version gets the new parts, nothing else changes
    out, empty, group = [], [], ""
    for g, place, what, say in PLACES:
        ok, note = inside(d, place)
        if g != group:
            out += ["", f"## {g}", "", "| Open | What is in it | Now |", "|---|---|---|"]
            group = g
        link = place if "." in place else place + "/"
        out.append(f"| [{link}]({link}) | {what} | {note if ok else 'empty'} |")
        if not ok:
            empty.append((link, say))
    full = len(PLACES) - len(empty)
    lines = ["# Start here", "", f"This folder is my card/second brain. {full} of {len(PLACES)} parts have something in them. Checked on {today}.",
             "", "This page writes itself, so don't type here. To make it new, say: show me my second brain."] + out
    if empty:
        lines += ["", "## Still empty", "", "Empty is fine. Fill one when you need it.", ""] + [f"- **{x}** Say: \"{say}\"" for x, say in empty]
    d.mkdir(parents=True, exist_ok=True)
    (d / "START-HERE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if not quiet:
        print(f"{full} of {len(PLACES)} parts have something in them.")
        for g, place, what, say in PLACES:
            ok, note = inside(d, place)
            print(f"{'FULL ' if ok else 'EMPTY'}  {place} ({note if ok else 'say: ' + say})")
        print(d / "START-HERE.md")


def cmd_client(a, d, today):
    name = re.sub(r"[^\w-]+", "-", unicodedata.normalize("NFC", a.name).strip().lower()).strip("-_")
    if not name:
        fail("Give the client a name.")
    name = next((x.name for x in (d / "clients").glob("*") if plain(x.name) == plain(name)), name) if there(d / "clients") else name
    f = d / "clients" / name / "client.md"
    if f.exists():
        print(f"Already there: {f}")
        return
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(START["clients/_template/client.md"].replace("<Client>", a.name.strip()).replace("- Started on:", "- Started on:" if a.past else f"- Started on: {today}"), encoding="utf-8")
    cmd_map(a, d, today, quiet=True)
    print(f)


def cmd_where(a, d, today):
    print(f"{d}\n{'Card found.' if there(d / 'me.md') else 'No card here yet.'}")


def filled(d, name):
    """The lines of a file that say something: not a heading, not an empty label, not a placeholder."""
    p = d / name
    return said(p.read_text(encoding="utf-8-sig", errors="replace")) if there(p) else []


def said(text):
    lines = [x.strip().lstrip("-* ").strip() for x in text.splitlines()]
    return [x for x in lines if x and x[0] not in "#`|" and not x.endswith(":") and not re.search(r":\s*(<.*>|\(empty.*\)|later|skip)\.?$", x, re.I)]


def value(d, name, label):
    """What stands after a label in a page, or nothing."""
    p = d / name
    text = p.read_text(encoding="utf-8-sig", errors="replace") if there(p) else ""
    # "Who:" must not find "Who I never message:", but "My price (private):" is still the price
    hit = re.search(rf"^[-* ]*(?:\*\*)?(?:my )?{re.escape(label)}(?: *[(,][^:\n]*)?(?:\*\*)? *:(?:\*\*)?[ \t]*(.+)$", text, re.M | re.I)
    return hit[1].strip() if hit and said("x: " + hit[1]) else ""


def signs(text):
    """How many signs are written down, whether they are ###, ## or 1. 2. 3."""
    full = lambda parts: sum(1 for x in parts if len(said(x.partition("\n")[2])) >= 2 or len(x.split()) > 12)
    after = re.split(r"^.*\bsigns?\b.*$", text, maxsplit=1, flags=re.M | re.I)[1:]
    listed = re.findall(r"^\s*(?:[-*] )?(?:\*\*)?\d[.)]\s*(.+)$", after[0], re.M) if after else []
    return max(full(re.split(r"^### +", text, flags=re.M)[1:]), full(re.split(r"^## +", after[0], flags=re.M)[1:]) if after else 0,
               sum(1 for x in listed if len(x.split()) >= 3 and said("x: " + x)))


def first_day(d):
    """Day 1: from a buyer to 20 messages sent."""
    buyer = there(d / "buyer.md") and (d / "buyer.md").read_text(encoding="utf-8-sig", errors="replace") or ""
    found = signs(buyer)
    camps = [f.stem for f in sorted((d / "campaigns").glob("*.md")) if len(said(f.read_text(encoding="utf-8-sig", errors="replace"))) >= 5] if there(d / "campaigns") else []
    mine = known(load(d))
    ready = set()
    for f in (d / "messages").glob("*.json") if there(d / "messages") else []:
        try:
            ready |= {plain(m.get("name", "")) for m in json.loads(f.read_text(encoding="utf-8-sig")) if m.get("message") and m.get("kind") == "warm"}
        except (ValueError, AttributeError):
            continue
    sent = sum(1 for r in mine if r["first_sent"])
    want = min(20, len(mine)) or 20
    price = (value(d, "me.md", "Price") or value(d, "money/price.md", "One project") or value(d, "money/price.md", "Every month"),
             value(d, "me.md", "How I say the price") or value(d, "money/price.md", "How I say it"))
    # an older page may just say it in a sentence, without "Who:"
    who = value(d, "buyer.md", "Who") or value(d, "buyer.md", "Buyer") or next(
        (x for x in filled(d, "buyer.md")[:3] if ":" not in x[:40] and not re.match(r"\d[.)]", x)), "")
    return [("One buyer", bool(who), who[:70] or "not chosen yet", "help me pick my niche"),
            ("One offer line", bool(value(d, "me.md", "Offer line")), value(d, "me.md", "Offer line")[:90] or "not written yet", "help me with my offer"),
            ("A price you can say", all(price), "saved, private" if all(price) else "no price yet" if not price[0] else "the sentence is missing", "help me with my price"),
            ("3 signs that they need you now", found >= 3, f"{found} saved", "who should I message?"),
            ("Your profile", len(filled(d, "profile.md")) >= 3, "saved" if filled(d, "profile.md") else "not done yet", "fix my profile"),
            ("3 small campaigns", len(camps) >= 3, ", ".join(camps) or "none yet", "build my first campaign"),
            ("A message for each of your 20 people", len(ready) >= want or sent >= want, f"{max(len(ready), sent)} of {want} written", "write to my 20 people"),
            ("Sent", sent >= want, f"{sent} of {want} sent", "I sent these")]


def cmd_ready(a, d, today):
    """Day 0 or Day 1 in one look. It counts what is really in the folder, not what was planned."""
    if a.day == 1:
        return show(first_day(d), "Your first campaign is out. Tomorrow, say: start my day.")
    me = filled(d, "me.md")
    rivals = d / "competitors.md"
    parts = re.split(r"^#{1,2} +", rivals.read_text(encoding="utf-8-sig", errors="replace"), flags=re.M)[1:] if there(rivals) else []
    names = [x.splitlines()[0] for x in parts if not re.match(r"<|My competitors|What this means", x) and len(said("\n".join(x.splitlines()[1:]))) >= 4]

    def pages(x):
        """PDFs only, because a web page can't be sent on LinkedIn. Two versions of one page count once."""
        files = [f for f in (d / x).glob("*") if f.is_file()] if there(d / x) else []
        name = lambda f: re.sub(r"[-_ ](v?\d|draft|final|old|new|copy)$", "", f.stem.lower())
        done = {name(f) for f in files if f.suffix.lower() == ".pdf" and f.stat().st_size > 3000}
        return sorted(done), sorted({name(f) for f in files if f.suffix.lower() == ".html"} - done)

    (page, page_web), (gifts, gifts_web) = pages("case-studies"), pages("lead-magnets")
    web = lambda x: f". Not a PDF yet: {', '.join(x)}" if x else ""
    mine = known(load(d))
    people = sum(1 for r in mine if r["signal"])
    blank = f", {len(mine) - people} more need a line on how you know them" if len(mine) > people else ""
    steps = [("Card/second brain", len(me) >= 6, f"{len(me)} lines filled in", "set me up"),
             ("Competitors", len(names) >= 3, f"{len(names)} saved, 3 is enough", "find my competitors"),
             ("Case study page, or How I work page", bool(page), (", ".join(page) or "none yet") + web(page_web), "make my case study page"),
             ("2 lead magnets", len(gifts) >= 2, f"{len(gifts)} saved" + (f": {', '.join(gifts)}" if gifts else "") + web(gifts_web), "make my 2 lead magnets"),
             ("20 people who know you", people >= 20, f"{people} saved{blank}", "warm list")]
    show(steps, "Ready for Day 1.")


def show(steps, end):
    for name, ok, note, _ in steps:
        print(f"{'DONE   ' if ok else 'MISSING'}  {name} ({note})")
    todo = [s for s in steps if not s[1]]
    print(f"{len(steps) - len(todo)} of {len(steps)} done. " + (f"Next, say: {todo[0][3]}" if todo else end))


def cmd_add(a, d, today):
    rows, new = load(d), []
    if a.file:
        if a.file.lower().endswith(".json"):
            people = read_messages(a.file, d)[1]
        else:
            with locate(a.file, d).open(encoding="utf-8-sig", newline="") as h:
                people = list(csv.DictReader(h))
        for r in people:
            low = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if isinstance(v, str)}
            new.append({c: low.get(c, "") if c in COLS[:7] + ["notes"] else "" for c in COLS})
    elif a.name:
        new = [{c: (getattr(a, c, "") or "") for c in COLS}]
    else:
        fail("Give --name or --file.")
    added = known = 0
    for r in new:
        r["how"] = r["how"].lower() if r["how"].lower() in HOW else ("other" if r["how"] else "")
        if not r["name"]:
            print(f"Left out, no name yet: {r['company'] or 'one row'}. Find the person first.")
            continue
        old = next((x for x in rows if same(x, r)), None)
        if old and (old["closed"] or old["first_sent"]):
            why = f"closed: {old['closed']}" if old["closed"] else f"first message {old['first_sent']}"
            print(f"ALREADY CONTACTED, don't send a first message: {label(old)} ({why})" + (f". New reason to use in a follow-up: {r['signal']}" if r["signal"] else ""))
        elif old:
            known += 1
            for c in COLS[:7]:  # not contacted yet, so the newest facts win. Someone who knows them stays someone who knows them
                if not (c == "source" and old[c] and KNOWN.match(old[c])):
                    old[c] = r[c] or old[c]
        else:
            r["touches"] = "0"
            rows.append(r)
            added += 1
    save(d, rows)
    print(f"Added {added}." + (f" {known} were already on the list and are still waiting for a first message." if known else "")
          + f" {len(rows)} on the list.")


def cmd_batch(a, d, today):
    """Mark everyone in a messages file as sent. Someone who already replied is marked answered."""
    _, items = read_messages(a.path, d)
    skip = [x.strip() for x in (a.skip or "").split(",") if x.strip()]
    rows, done, missing = load(d), 0, []
    lost = [x for x in skip if not any(plain(x) in plain(m.get("name", "")) for m in items)]
    if lost:
        fail(f"Nothing saved. I didn't find {', '.join(lost)} in this file. Check the name after --skip and try again.")
    for m in items:
        probe = {"name": m.get("name", ""), "company": m.get("company", ""), "link": m.get("link", "")}
        if any(plain(x) in plain(probe["name"]) for x in skip):
            continue
        if not (m.get("message") or "").strip():
            print(f"Skipped {probe['name'] or 'one row'}: there is no message for them yet.")
            continue
        r = next((x for x in rows if same(x, probe)), None)
        if not r:
            missing += [probe["name"]] if probe["name"] else []
        elif r["closed"].startswith("stop"):
            print(f"Skipped {r['name']}: they asked you to stop.")
        elif r["how"] == "invite" and r["first_sent"] and not r["accepted"] and not r["replied"]:
            print(f"Skipped {r['name']}: the invite is already out, and they haven't accepted yet.")
        elif r["last_sent"] == today.isoformat():
            print(f"Skipped {r['name']}: already saved today.")
        elif m.get("kind") in ("first", "warm", "note") and r["first_sent"] and not (r["how"] == "invite" and r["accepted"] and r["touches"] == "0"):
            print(f"Skipped {r['name']}: this first message was saved on {r['first_sent']}.")
        else:
            update(r, "answered" if r["replied"] else "sent", today)
            done += 1
    save(d, rows)
    print(f"Saved {done} as sent." + (f" Not on the list, add them first: {', '.join(missing)}." if missing else ""))


def cmd_log(a, d, today):
    rows = load(d)
    r = find(rows, a.person, a.company or "", a.add)
    if not r:
        r = dict.fromkeys(COLS, "")
        r.update(name=a.person, company=a.company or "", touches="0")
        rows.append(r)
        print(f"New on the list: {label(r)}.")
    if (a.next and not day(a.next)) or (a.call and not day(a.call)):
        fail("Write --next and --call as YYYY-MM-DD.")
    r["how"] = a.how or r["how"]
    update(r, a.event, today)
    if a.call:
        r["call_day"] = a.call
        r["next_touch"] = max(day(a.call) - timedelta(days=1), today).isoformat()
    if a.next:
        r["next_touch"] = a.next
    if a.note:
        r["notes"] = "; ".join(x for x in [r["notes"], a.note] if x)
    save(d, rows)
    print(f"Saved: {label(r)}, {a.event}." + (f" Reminder: {r['next_touch']}." if r["next_touch"] and r["waiting_on"] != "me" else ""))


def update(r, e, today):
    t = today.isoformat()
    if e in ("sent", "answered"):
        if r["closed"].startswith("stop"):
            fail(f"{r['name']} asked you to stop. Don't write to them again.")
        r["last_sent"], r["first_sent"] = t, r["first_sent"] or t
        if r["booked"] and not r["called"]:
            r["next_touch"] = ""  # the reminder before the call is done
            return
        # touches = messages sent since they last said something
        n, gaps = int(r["touches"] or 0) + 1, CALLED if r["called"] else WARM if r["replied"] else GAPS
        r["touches"], r["waiting_on"] = str(n), "them"
        r["next_touch"] = (today + timedelta(days=gaps[n])).isoformat() if n in gaps else ""
        if n > max(gaps):
            r["closed"] = r["closed"] or "quiet"
    elif e == "accepted":
        r["accepted"] = r["accepted"] or t
        if r["how"] == "invite" and r["touches"] == "1" and not r["replied"]:
            r["touches"], r["next_touch"] = "0", t  # an invite is only a knock, the first message goes now
    elif e in ("replied", "yes"):
        r["accepted"] = r["accepted"] or (t if r["how"] == "invite" else "")
        r["replied"], r["last_reply"], r["touches"] = r["replied"] or t, t, "0"
        if e == "yes":
            r["yes"] = r["yes"] or t
        r["waiting_on"], r["next_touch"], r["closed"] = "me", t, "" if not r["closed"].startswith("stop") else r["closed"]
    elif e == "booked":
        r["replied"], r["yes"], r["booked"], r["last_reply"] = r["replied"] or t, r["yes"] or t, r["booked"] or t, t
        r["waiting_on"], r["next_touch"], r["call_day"], r["called"] = "", "", "", ""
    elif e == "called":
        r["replied"], r["yes"], r["booked"] = r["replied"] or t, r["yes"] or t, r["booked"] or t
        r["called"], r["last_reply"], r["touches"], r["waiting_on"] = t, t, "0", "them"
        r["next_touch"], r["closed"] = (today + timedelta(days=2)).isoformat(), ""
    else:
        r["last_reply"] = t
        if e in ("no", "won"):  # "stop" isn't counted as a reply, so the numbers stay honest
            r["replied"] = r["replied"] or t
        r["closed"], r["waiting_on"], r["next_touch"] = f"{e} {t}", "", ""


def cmd_today(a, d, today):
    live = [r for r in load(d) if not r["closed"]]
    rows = [r for r in live if (not r["booked"] or r["called"]) and (r["how"] != "campaign" or r["replied"])]
    due = lambda r: day(r["next_touch"]) and day(r["next_touch"]) <= today
    ans = [r for r in rows if r["waiting_on"] == "me"]
    warm = [r for r in rows if r["waiting_on"] == "them" and r["replied"] and due(r)]
    quiet = [r for r in rows if r["waiting_on"] == "them" and not r["replied"] and due(r)]
    # An invite nobody accepted can't be followed up by message.
    stuck = [r for r in quiet if r["how"] == "invite" and not r["accepted"]]
    quiet = [r for r in quiet if r not in stuck]
    new = [r for r in rows if not r["first_sent"]]
    print(f"{today:%A} {today.day} {today:%B %Y}")
    n = lambda r: int(r["touches"] or 0)
    ahead = [r for r in live if r["booked"] and not r["called"]]
    is_today = [r for r in ahead if day(r["call_day"]) == today]
    over = [r for r in ahead if (day(r["call_day"]) or today) < today or
            (not r["call_day"] and not r["next_touch"] and (day(r["last_sent"]) or today) < today)]
    remind = [r for r in ahead if due(r) and r not in is_today and r not in over]
    for title, group in [("CALL TODAY, get ready", is_today), ("HOW DID THE CALL GO?", over), ("BOOKED CALLS THAT NEED A MESSAGE TODAY", remind)]:
        if group:
            print(f"\n{title}: {len(group)}")
            for r in group:
                print(f"- {label(r)}" + (f", call {r['call_day']}" if r["call_day"] else "") + (f" [{r['notes']}]" if r["notes"] else ""))
    for title, group, extra in [
        ("1. ANSWER THESE FIRST", ans, lambda r: "said yes, offer two times" if r["yes"] else "replied " + r["replied"]),
        ("2. THEY TALKED TO YOU, THEN WENT QUIET", warm, lambda r: f"call on {r['called']}, next: {NEXT_CALLED.get(n(r), '')}" if r["called"] else f"your last message {r['last_sent']}, next: {NEXT_WARM.get(n(r), '')}"),
        ("3. FOLLOW UP", quiet, lambda r: f"last message {r['last_sent']}, next: {NEXT.get(n(r), '')}" if n(r) else "accepted, send your first message"),
        ("4. NEW, NOT CONTACTED YET", new, lambda r: r["signal"] + (", NOT CHECKED YET" if r["signal"] and not r["source"].startswith("http") and r["source"] != "memory" else "")),
        ("INVITE NOT ACCEPTED YET (try email or InMail, or wait)", stuck, lambda r: "sent " + r["first_sent"])]:
        print(f"\n{title}: {len(group)}")
        for r in group[:a.limit]:
            x = extra(r)
            print(f"- {label(r)}" + (f" ({x})" if x else "") + (f" [{r['notes']}]" if r["notes"] else ""))
        if len(group) > a.limit:
            print(f"  and {len(group) - a.limit} more")


def pct(x, n):
    return f"{round(100 * x / n)}%" if n else "none yet"


def cmd_numbers(a, d, today):
    rows, t = load(d), today.isoformat()
    tool = [r for r in rows if r["how"] == "campaign" and r["first_sent"]]
    sent = [r for r in rows if r["first_sent"] and r["how"] != "campaign"]  # by hand
    inv = [r for r in sent if r["how"] == "invite"]
    week = [r for r in inv + tool if day(r["first_sent"]) and 0 <= (today - day(r["first_sent"])).days < 7]
    acc = [r for r in inv if r["accepted"]]
    rep = [r for r in sent if r["replied"]]
    yes, book = ([r for r in sent + tool if r[k]] for k in ("yes", "booked"))
    talk = len(rep) + sum(bool(r["replied"]) for r in tool)
    on = lambda k: sum(r[k] == t for r in rows)
    fresh = on("first_sent")
    print("TONIGHT'S CHECK-IN\n"
          f"1. Sent today: {on('last_sent')} ({fresh} new, {on('last_sent') - fresh} follow-ups and answers)\n"
          f"2. People who replied: {sum(r['last_reply'] == t and not r['closed'].startswith('stop') for r in rows)}\n3. Said yes: {on('yes')}\n4. Calls booked: {on('booked')}")
    could = len(sent) - len(inv) + len(acc)  # people who were able to read a message
    print(f"\nSO FAR\nPeople contacted: {len(sent)}\n" + (f"Invites accepted: {len(acc)} of {len(inv)} ({pct(len(acc), len(inv))})\n" if inv else "") +
          f"Replied: {len(rep)} of {could} who could read it ({pct(len(rep), could)})\n"
          f"Said yes: {len(yes)} of {talk} ({pct(len(yes), talk)})\nBooked: {len(book)} of {len(yes)} ({pct(len(book), len(yes))})")
    if tool:
        print(f"In a campaign, not counted above until they reply: {len(tool)}. Its own numbers are in the sending tool.")
    print(f"Invites in the last 7 days: {len(week)}. Stay under 200, and up to 28 a day. New or quiet account: 5 a day." + (" STOP sending invites for now." if len(week) >= 190 else ""))
    if any(r["closed"].startswith("won") for r in rows):
        print(f"New clients: {sum(r['closed'].startswith('won') for r in rows)}")
    if len(sent) < 50:
        print("\nFIX FIRST: send more. Under 50 people is too early to judge anything.")
        return
    # Compare each step with a rough "fine" level, and fix the first weak one that has enough people in it.
    steps = [(len(acc), len(inv), .25, 20, "who you invite, or your headline. Few people accept."),
             (len(rep), could, .10, 20, "your first line or your signal. They read it and don't answer."),
             (len(yes), talk, .30, 4, "what you say after a reply. Ask about them before you offer anything."),
             (len(book), len(yes), .50, 2, "how you ask for the call. Offer two exact times and ask for their email.")]
    for x, n, ok, need, msg in steps:
        if n >= need and x / n < ok:
            print(f"\nFIX FIRST: {msg}\n(Rough guide only: {x} of {n}.)")
            return
    print("\nFIX FIRST: nothing looks broken. Keep the same message and send to more people.")


CALL = re.compile(
    r"\b(calendly|(my|your|a) calendar|calendar (link|invite)|book a (time|slot)|"
    r"(hop|jump|get) on (a )?(\w+ )?(call|chat|zoom|teams|meet|meeting)|"
    r"(a|an|quick|short|brief|intro|discovery|zoom|schedule|book) (call|chat|zoom|demo|meeting)\b(?! (cent(er|re)|back|goes|went|from|came))|"
    r"(for|have|got|spare|quick|grab|free) (a )?(quick )?\d+[- ]?min(ute)?s?\b(?! (video|clip|recording|read|audit|review)))|"
    r"\b\d+ ?min(ute)?s?( (this|next) week)?\s*\?|"
    r"\b(tienes|tiene|tem|teria|auriez|hast du|haben sie) \d+ min|\b(una|uma) (video)?(llamada|chamada|ligação|reuni[oó]n|reunião)\b|\bagendar\b", re.I)
OTHER = re.compile(r"[¿¡ñãõ]|\b(que|para|con|como|una|uma|por|los|las|você|vous|les|des|pour|und|nicht|ist)\b", re.I)  # not English
LINK = re.compile(r"https?://|www\.|\b[a-z0-9-]+\.(com|io|co|ai|me|app|so|in|net|org)\b", re.I)
PRICE = re.compile(r"[$€£₹]\s?\d|\b(rs\.?|inr|usd|eur|gbp)\s?\d|\b\d[\d,.]*\s?(usd|inr|eur|gbp|dollars?|euros?|pounds?|rupees|lakhs?|aed|reais|per month|a month|al mes|por mes)\b|\d\s?[$€£₹]|"
                   r"\d\s?/-|\d\s?/\s?(month|mo|hour|hr|project|video|post)\b|\b\d[\d.]*k\b(?!\s+(\w+\s+)?(followers|views|people|employees|users|subscribers|downloads|students|members|customers|likes))", re.I)
HYPE = ["unlock", "game-changer", "game changer", "revolutioni", "leverage", "seamless", "cutting-edge", "cutting edge",
        "supercharge", "delve", "synergy", "hope this finds you", "hope you're doing well", "hope you are doing well"]
EMPTY = ["checking in", "following up on this", "just following up", "circling back", "touching base", "touch base", "bumping this"]
YOU = re.compile(r"\b(you|your|yours|you're|you've|you'll|you'd)\b", re.I)
ME = re.compile(r"\b(i|i'm|i've|i'll|i'd|me|my|we|we're|we've|we'll|our|us)\b", re.I)
LIMITS = {"first": (25, 60), "warm": (8, 45), "note": (5, 45), "followup": (4, 50), "reply": (3, 70)}


def problems(text, kind):
    t = text.strip().replace("\u2019", "'")
    words, (lo, hi) = len(re.findall(r"[\w'-]+", t)), LIMITS[kind]
    out = []
    if not lo <= words <= hi:
        out.append(f"{words} words, keep it between {lo} and {hi}")
    if kind == "note" and len(t) > 200:
        out.append(f"{len(t)} characters, keep a connection note under 200")
    if re.search(r"\[[^\]]+\]|\{[^}]+\}|NEEDS A FACT|NOTHING FOUND", t):
        out.append("still has a blank to fill in")
    if "\u2014" in t or "\u2013" in t:
        out.append("has a long dash")
    bad = [h for h in HYPE if h in t.lower()]
    if bad:
        out.append("sounds like a template: " + ", ".join(bad))
    if PRICE.search(t) and kind != "reply":
        out.append("has a price or money figure, check that it isn't your price")
    elif PRICE.search(t):
        out.append("has a money figure, keep your price for the call")
    if kind != "reply":
        if LINK.search(t):
            out.append("has a link")
        if CALL.search(re.sub(r"(no rush on|instead of|no need for) a call|would you be open to a (short |quick )?(chat|conversation)\?", "", t, flags=re.I)):
            out.append("asks for a call or names a time too early")
    if kind in ("first", "note") and len(OTHER.findall(t)) < 3 and len(ME.findall(t)) > 2 * len(YOU.findall(t)):
        out.append("talks about you more than about them")
    if kind in ("first", "warm") and not re.search(r"\?[\"')\s]*$", t):
        out.append("doesn't end with a question")
    if t.count("?") > 2:
        out.append("asks too many questions")
    if kind == "followup" and any(e in t.lower() for e in EMPTY):
        out.append("adds nothing new")
    return words, out


def cmd_check(a, d, today):
    if a.file:
        items = []
        for m in read_messages(a.file, d)[1]:
            items.append((m.get("name", "?"), m.get("message", ""), m.get("kind") or a.kind))
            if m.get("after"):
                items.append((m.get("name", "?") + ", after they accept", m["after"], "first"))
    else:
        items = [("message", a.text or sys.stdin.read(), a.kind)]
    bad = 0
    for name, text, kind in items:
        n, out = problems(text, kind)
        bad += bool(out)
        print(f"{'FIX' if out else 'OK '} {name} ({n} words)" + (": " + "; ".join(out) if out else ""))
    ends, starts = {}, {}
    for name, text, _ in items:
        body = re.sub(r"^\W*(hey|hi|hello|hola|ol[aá])\s[^.,!\n]{1,40}[.,!]+\s*", "", text.strip(), flags=re.I)
        words = re.sub(r"[^\w\s]", "", body.lower()).split()
        ends.setdefault(" ".join(words[-8:]), []).append(name)
        starts.setdefault(" ".join(words[:5]), []).append(name)
    for how, seen in (("start", starts), ("end", ends)):
        for v in seen.values():
            if len(v) > 3:
                print(f"NOTE {len(v)} messages {how} the same way. Change some so they don't read like a template: {', '.join(v)}")
    print(f"\n{len(items) - bad} of {len(items)} ready.")


def cmd_times(a, d, today):
    try:
        from zoneinfo import ZoneInfo
        me, them = ZoneInfo(a.me), ZoneInfo(a.them)
    except Exception:
        fail("I can't read one of those time zones. Use names like Asia/Kolkata or America/New_York. On Windows, work the times out by hand.")

    def spans(s):
        """Reads 14-22, 10 to 16, 10am-4pm, 10:30-12,14-16."""
        out = []
        for part in s.lower().split(","):
            hit = re.fullmatch(r"\s*(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm)?\s*(?:-|\u2013|to|until)\s*(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm)?\s*", part)
            if not hit:
                fail(f"I can't read the hours '{part.strip()}'. Write them like 14-22 or 10am-4pm.")
            h0, n0, p0, h1, n1, p1 = hit.groups()
            mins = lambda h, n, p: ((int(h) % 12 + (12 if p == "pm" else 0)) if p else int(h)) * 60 + int(n or 0)
            if p1 and not p0:  # 2-6pm means 2 pm, 10-4pm means 10 am
                p0 = p1 if int(h0) % 12 < int(h1) % 12 else ("am" if p1 == "pm" else "pm")
            x, y = mins(h0, n0, p0), mins(h1, n1, p1)
            out.append((x, y if y > x else y + 1440))  # hours can run past midnight, like 18-02
        return out

    mine_ok, theirs_ok = spans(a.hours), spans(a.their_hours)
    week = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
    asked = [x for x in re.split(r"[,\s]+", a.days.lower()) if x and x != "and"]
    odd = [x for x in asked if x[:3] not in week]
    if odd:
        fail(f"I don't know the day '{odd[0]}'. Write the days in English: mon,tue,wed,thu,fri,sat,sun.")
    days = {week.index(x[:3]) for x in asked} or set(range(7))
    now, picks = datetime.now(them), []
    d0 = today + timedelta(days=1)
    for n in range(21):
        if len(picks) == 2:
            break
        dd = d0 + timedelta(days=n)
        if dd.weekday() > 4:
            continue
        order = [600, 660, 570, 720, 840, 900, 780, 960, 540] if not picks else [840, 900, 780, 960, 660, 600, 570, 720, 540]
        for q in order:
            s = datetime.combine(dd, time(q // 60, q % 60), tzinfo=them)
            mine = s.astimezone(me)
            mm = mine.hour * 60 + mine.minute
            ok = any(m0 <= x and x + a.minutes <= m1 for x in (mm, mm + 1440) for m0, m1 in mine_ok)
            if s > now and any(t0 <= q and q + a.minutes <= t1 for t0, t1 in theirs_ok) and ok and mine.weekday() in days:
                picks.append(s)
                break
    if len(picks) < 2:
        fail("Your days and hours don't overlap with theirs. Add another day, or earlier or later hours.")
    clock = lambda s: s.strftime("%I:%M %p").lstrip("0").replace(":00", "")
    for s in picks:
        mine = s.astimezone(me)
        print(f"{s:%A} {s.day} {s:%B}, {clock(s)} for the buyer = {mine:%A}, {clock(mine)} for you")
    if any((s.month, s.day) >= (12, 24) or (s.month, s.day) <= (1, 2) for s in picks):
        print("Many people are away between 24 December and 2 January. Check the buyer is working, or offer the week after.")
    far = (picks[1].date() - today).days > 5  # say the date when the weekday alone could be misread
    day = lambda s: f"{s:%A}, {s.day} {s:%B} at {clock(s)}" if far else f"{s:%A} {clock(s)}"
    print(f"\nReady to paste, in the buyer's time:\nDoes {day(picks[0])} or {day(picks[1])} your time work for {a.minutes} minutes? If so, what's the best email for the invite?")


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Messages to send</title><style>
:root{color-scheme:light dark;--bg:#f6f5f1;--c:#fff;--t:#17181a;--s:#5d6066;--l:#dcdad3;--a:#17181a;--at:#fff}
@media(prefers-color-scheme:dark){:root{--bg:#111214;--c:#1b1d20;--t:#f1f1ee;--s:#a7aab0;--l:#32353a;--a:#c8f169;--at:#111214}}
body{margin:0;background:var(--bg);color:var(--t);font:17px/1.55 system-ui,sans-serif}main{max-width:720px;margin:auto;padding:32px 16px 80px}
h1{font-size:28px;margin:0 0 4px}p{margin:0}.s{color:var(--s);font-size:15px}article{background:var(--c);border:1px solid var(--l);border-radius:12px;padding:18px;margin-top:16px}
h2{font-size:18px;margin:0}.m{white-space:pre-wrap;margin:12px 0;overflow-wrap:anywhere}.b{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
button,a.o{font:600 15px system-ui,sans-serif;border-radius:8px;padding:10px 16px;border:1px solid var(--l);background:none;color:var(--t);text-decoration:none;cursor:pointer}
button.c{background:var(--a);color:var(--at);border-color:var(--a)}.d{opacity:.45}.f{color:#b3400e;font-size:15px}@media(prefers-color-scheme:dark){.f{color:#ffab7a}}
label{font-size:15px;display:flex;gap:6px;align-items:center;margin-left:auto}</style><main><h1>Messages to send</h1><p class="s">__SUB__</p>__CARDS__</main>
<script>const K="gym:"+__KEY__;let S={};try{S=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}
document.querySelectorAll("article").forEach((x,i)=>{const k=x.querySelector("input");
k.checked=!!S[i];x.classList.toggle("d",k.checked);k.onchange=()=>{S[i]=k.checked;x.classList.toggle("d",k.checked);try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}};
x.querySelectorAll(".c").forEach((b,j)=>{const m=x.querySelectorAll(".m")[j],w=b.textContent;b.onclick=async()=>{const t=m.textContent,x=document.createElement("textarea");x.value=t;x.style.cssText="position:fixed;opacity:0";document.body.append(x);x.select();let ok=false;try{ok=document.execCommand("copy")}catch(e){}x.remove();
if(!ok)try{await navigator.clipboard.writeText(t);ok=true}catch(e){}
if(!ok){getSelection().selectAllChildren(m);b.textContent="Press Ctrl or Cmd + C";return}b.textContent="Copied";setTimeout(()=>b.textContent=w,1500)}})})</script></html>"""


def cmd_page(a, d, today):
    p, items = read_messages(a.path, d)
    cards, e = [], html.escape
    web = lambda u: e(u, quote=True) if re.match(r"https?://", u or "") else ""
    for m in items:
        _, out = problems(m.get("message", ""), m.get("kind") or "first")
        url, proof, after = web(m.get("link")), web(m.get("source")), m.get("after")
        why = "How you know them" if m.get("kind") == "warm" else "Why now"
        way = {"whatsapp": "Send on WhatsApp", "email": "Send by email", "dm": "Send on LinkedIn", "inmail": "Send as an InMail",
               "invite": "Not connected yet: send the invite, and this after they accept" if m.get("kind") == "warm" else "Send an invite"}.get((m.get("how") or "").lower(), "")
        url = "" if (m.get("how") or "").lower() in ("whatsapp", "email") else url
        cards.append(f'<article><h2>{e(m.get("name", ""))}</h2><p class="s">{e(", ".join(x for x in [m.get("role"), m.get("company")] if x))}</p>'
                     + (f'<p class="s">{why}: {e(m["signal"])}' + (f' <a href="{proof}" target="_blank" rel="noopener">See it</a>' if proof else "") + "</p>" if m.get("signal") else "")
                     + (f'<p class="s"><b>{way}</b></p>' if way else "")
                     + ('<p class="s">Connection note</p>' if m.get("kind") == "note" else "")
                     + f'<p class="m">{e(m.get("message", ""))}</p>'
                     + (f'<p class="s">Send this after they accept</p><p class="m">{e(after)}</p>' if after else "")
                     + (f'<p class="f">Check first: {e(m["check"])}</p>' if m.get("check") else "")
                     + (f'<p class="f">Fix: {e("; ".join(out))}</p>' if out else "")
                     + '<div class="b"><button class="c">Copy</button>'
                     + ('<button class="c">Copy the second one</button>' if after else "")
                     + (f'<a class="o" href="{url}" target="_blank" rel="noopener">Open profile</a>' if url else "")
                     + '<label><input type="checkbox"> Sent</label></div></article>')
    sub = f"{len(items)} messages. Read each one, then send it yourself."
    out = p.with_suffix(".html")
    out.write_text(PAGE.replace("__SUB__", sub).replace("__KEY__", json.dumps(p.stem)).replace("__CARDS__", "".join(cards)), encoding="utf-8")
    print(out)


def cmd_picture(a, d, today):
    """Turn an HTML page into a PNG or PDF with the browser that's already installed. LinkedIn messages can't carry web pages."""
    p = locate(a.path, d).resolve()
    names = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"]
    places = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              "C:/Program Files/Google/Chrome/Application/chrome.exe", "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
              "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe", "C:/Program Files/Microsoft/Edge/Application/msedge.exe"]
    app = next((x for x in places if Path(x).exists()), None) or next((shutil.which(n) for n in names if shutil.which(n)), None)
    by_hand = ("Do it by hand: open the page in a browser, then " + ("press Print and choose Save as PDF." if a.pdf else
               "take a screenshot (Mac: Shift + Cmd + 4, Windows: Windows + Shift + S)."))
    if not app:
        fail("I can't find Chrome or Edge on this computer. " + by_hand)
    size = re.fullmatch(r"(\d+)x(\d+)", a.size)
    if not size:
        fail("Write --size like 1080x1350.")
    out = p.with_suffix(".pdf" if a.pdf else ".png")
    if out.exists():
        out.unlink()
    how = ["--no-pdf-header-footer", f"--print-to-pdf={out}"] if a.pdf else ["--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={size[1]},{size[2]}", f"--screenshot={out}"]
    try:
        subprocess.run([app, "--headless=new", "--disable-gpu", *how, p.as_uri()], capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        pass
    if not out.exists():
        fail("The browser didn't make the file. " + by_hand)
    note = ""
    if a.pdf:
        raw = out.read_bytes()
        box, count = re.search(rb"/MediaBox\s*\[\s*0 0 ([\d.]+) ([\d.]+)", raw), len(re.findall(rb"/Type\s*/Page\b", raw))
        if box and count:
            w, h = (round(float(x) * 25.4 / 72) for x in box.groups())
            note = f" ({count} page{'s' * (count > 1)}, {w} x {h} mm)"
            if w > 160:
                note += ". Too wide for a phone, the words will look tiny. Put @page{size:148mm 210mm;margin:0} in the page and make it again."
    print(f"{out}{note}")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    base = argparse.ArgumentParser(add_help=False)
    base.add_argument("--dir")
    base.add_argument("--date")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    new = lambda n: sub.add_parser(n, parents=[base])
    new("init")
    new("where")
    p = new("ready")
    p.add_argument("--day", type=int, choices=[0, 1], default=0)
    new("map")
    p = new("client")
    p.add_argument("name")
    p.add_argument("--past", action="store_true", help="someone you worked with before: leaves the start date empty")
    p = new("add")
    for x in COLS[:6] + ["notes", "file"]:
        p.add_argument("--" + x)
    p.add_argument("--how", choices=HOW)
    p = new("log")
    p.add_argument("person")
    p.add_argument("event", choices=EVENTS)
    p.add_argument("--company")
    p.add_argument("--how", choices=HOW)
    p.add_argument("--next")
    p.add_argument("--call", help="the day of the call, YYYY-MM-DD")
    p.add_argument("--add", action="store_true")
    p.add_argument("--note")
    p = new("batch")
    p.add_argument("path")
    p.add_argument("--skip")
    p = new("today")
    p.add_argument("--limit", type=int, default=15)
    new("numbers")
    p = new("check")
    p.add_argument("text", nargs="?")
    p.add_argument("--file")
    p.add_argument("--kind", choices=list(LIMITS), default="first")
    p = new("times")
    p.add_argument("--me", required=True)
    p.add_argument("--them", required=True)
    p.add_argument("--hours", default="09-21")
    p.add_argument("--days", default="", help="your days for calls, like tue,wed,thu")
    p.add_argument("--their-hours", default="09-17")
    p.add_argument("--minutes", type=int, default=20)
    p = new("page")
    p.add_argument("path")
    p = new("picture")
    p.add_argument("path")
    p.add_argument("--pdf", action="store_true")
    p.add_argument("--size", default="1080x1350")
    argv, front = sys.argv[1:], []
    while argv and argv[0].split("=")[0] in ("--date", "--dir"):  # these also work before the command
        k = 1 if "=" in argv[0] else 2
        front, argv = front + argv[:k], argv[k:]
    a = ap.parse_args(argv[:1] + front + argv[1:])
    today = day(a.date) if a.date else date.today()
    if not today:
        fail("Write --date as YYYY-MM-DD.")
    globals()["cmd_" + a.cmd](a, folder(a), today)


if __name__ == "__main__":
    main()
