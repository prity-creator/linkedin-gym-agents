#!/usr/bin/env python3
"""Helper for the LinkedIn Gym agents. Python 3.9+, nothing to install, nothing leaves the computer.

  gym.py init                                    make the card/second brain folder and the people list
  gym.py where                                   say which folder is used
  gym.py ready                                   what is done for Day 0, and what is still missing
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
import html
import json
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, time, timedelta
from pathlib import Path

COLS = ["name", "role", "company", "link", "signal", "source", "how", "first_sent", "last_sent", "touches",
        "accepted", "replied", "last_reply", "yes", "booked", "call_day", "called", "closed", "waiting_on", "next_touch", "notes"]
GAPS = {1: 3, 2: 4, 3: 7, 4: 7}  # never replied: next message on day 3, 7, 14, then a last one on day 21
WARM = {1: 2, 2: 3, 3: 7, 4: 9}  # replied, then went quiet: day 2, 5, 12, then a last one on day 21
CALLED = {1: 3, 2: 5}  # after a call: the first message on day 2, then day 5 and day 10
NEXT_CALLED = {0: "answer their worry", 1: "something useful", 2: "an easy out"}
NEXT = {1: "one question", 2: "something useful", 3: "an easy no", 4: "the last one"}
HOW = ["invite", "dm", "inmail", "email", "whatsapp", "campaign", "other"]  # campaign: a sending tool does the follow-ups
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


def link_key(u):
    u = re.sub(r"[?#].*$", "", u.strip().lower())
    return re.sub(r"^(https?://)?([a-z]{2,3}\.)?", "", u).rstrip("/")


def same(a, b):
    if a["link"] and b["link"]:
        return link_key(a["link"]) == link_key(b["link"])
    if a["name"].lower() != b["name"].lower():
        return False
    # one row may not know the company yet: the same name is then the same person, so nobody gets two first messages
    return a["company"].lower() == b["company"].lower() or not a["company"] or not b["company"]


def find(rows, name, company="", missing_ok=False):
    n = name.strip().lower()
    hits = [r for r in rows if r["name"].lower() == n] or [r for r in rows if n and n in r["name"].lower()]
    if company:
        hits = [r for r in hits if company.lower() in r["company"].lower()]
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


def cmd_init(a, d, today):
    for x in ("case-studies", "website", "writing", "files", "messages", "leads", "lead-magnets"):
        (d / x).mkdir(parents=True, exist_ok=True)
    note = d / "CLAUDE.md"  # Claude reads this by itself whenever the folder is open
    if not note.exists():
        note.write_text((Path(__file__).parent / "second-brain.md").read_text(encoding="utf-8"), encoding="utf-8")
    if not (d / "people.csv").exists():
        save(d, [])
    print(f"Ready: {d}")


def cmd_where(a, d, today):
    print(f"{d}\n{'Card found.' if there(d / 'me.md') else 'No card here yet.'}")


def filled(d, name):
    """The lines of a file that say something: not a heading, not an empty label, not a placeholder."""
    p = d / name
    return said(p.read_text(encoding="utf-8-sig", errors="replace")) if there(p) else []


def said(text):
    lines = [x.strip().lstrip("-* ").strip() for x in text.splitlines()]
    return [x for x in lines if x and x[0] not in "#`|" and not x.endswith(":") and not re.search(r":\s*(<.*>|\(empty.*\)|later|skip)\.?$", x, re.I)]


def cmd_ready(a, d, today):
    """Day 0 in one look. It counts what is really in the folder, not what was planned."""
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
    known = [r for r in load(d) if not r["source"].startswith("http")]  # strangers from a lead list don't count
    people = sum(1 for r in known if r["signal"])
    blank = f", {len(known) - people} more need a line on how you know them" if len(known) > people else ""
    steps = [("Card/second brain", len(me) >= 6, f"{len(me)} lines filled in", "set me up"),
             ("Competitors", len(names) >= 3, f"{len(names)} saved, 3 is enough", "find my competitors"),
             ("Case study page, or How I work page", bool(page), (", ".join(page) or "none yet") + web(page_web), "make my case study page"),
             ("2 lead magnets", len(gifts) >= 2, f"{len(gifts)} saved" + (f": {', '.join(gifts)}" if gifts else "") + web(gifts_web), "make my 2 lead magnets"),
             ("20 people who know you", people >= 20, f"{people} saved{blank}", "warm list")]
    for name, ok, note, _ in steps:
        print(f"{'DONE   ' if ok else 'MISSING'}  {name} ({note})")
    todo = [s for s in steps if not s[1]]
    print(f"{len(steps) - len(todo)} of {len(steps)} done. " + (f"Next, say: {todo[0][3]}" if todo else "Ready for Day 1."))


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
            for c in COLS[:7]:  # not contacted yet, so the newest facts win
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
    skip = [x.strip().lower() for x in (a.skip or "").split(",") if x.strip()]
    rows, done, missing = load(d), 0, []
    for m in items:
        probe = {"name": m.get("name", ""), "company": m.get("company", ""), "link": m.get("link", "")}
        if any(x in probe["name"].lower() for x in skip):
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
        ("2. THEY TALKED TO YOU, THEN WENT QUIET", warm, lambda r: f"call on {r['called']}, next: {NEXT_CALLED.get(n(r), '')}" if r["called"] else f"your last message {r['last_sent']}, next: {NEXT.get(n(r), '')}"),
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
    r"\b\d+ ?min(ute)?s?( (this|next) week)?\s*\?", re.I)
LINK = re.compile(r"https?://|www\.|\b[a-z0-9-]+\.(com|io|co|ai|me|app|so|in|net|org)\b", re.I)
PRICE = re.compile(r"[$€£₹]\s?\d|\b(rs\.?|inr|usd|eur|gbp)\s?\d|\b\d[\d,.]*\s?(usd|inr|eur|gbp|dollars|rupees|lakh|per month|a month)\b|"
                   r"\d\s?/-|\d\s?/\s?(month|mo|hour|hr|project|video|post)\b|\b\d[\d.]*k\b(?!\s+(\w+\s+)?(followers|views|people|employees|users|subscribers|downloads|students|members|customers|likes))", re.I)
HYPE = ["unlock", "game-changer", "game changer", "revolutioni", "leverage", "seamless", "cutting-edge", "cutting edge",
        "supercharge", "delve", "synergy", "hope this finds you", "hope you're doing well", "hope you are doing well"]
EMPTY = ["checking in", "following up on this", "just following up", "circling back", "touching base", "touch base", "bumping this"]
YOU = re.compile(r"\b(you|your|yours|you're|you've|you'll|you'd)\b", re.I)
ME = re.compile(r"\b(i|i'm|i've|i'll|i'd|me|my|we|we're|we've|we'll|our|us)\b", re.I)
LIMITS = {"first": (25, 60), "warm": (8, 50), "note": (5, 45), "followup": (4, 50), "reply": (3, 70)}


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
    if kind in ("first", "note") and len(ME.findall(t)) > 2 * len(YOU.findall(t)):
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
    seen = {}
    for name, text, _ in items:
        k = " ".join(re.sub(r"[^\w\s]", "", text.lower()).split()[-8:])
        seen.setdefault(k, []).append(name)
    for v in seen.values():
        if len(v) > 3:
            print(f"NOTE {len(v)} messages end the same way. Change some so they don't read like a template.")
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
        cards.append(f'<article><h2>{e(m.get("name", ""))}</h2><p class="s">{e(", ".join(x for x in [m.get("role"), m.get("company")] if x))}</p>'
                     + (f'<p class="s">Why now: {e(m["signal"])}' + (f' <a href="{proof}" target="_blank" rel="noopener">See it</a>' if proof else "") + "</p>" if m.get("signal") else "")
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
    new("ready")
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
    a = ap.parse_args()
    today = day(a.date) if a.date else date.today()
    if not today:
        fail("Write --date as YYYY-MM-DD.")
    globals()["cmd_" + a.cmd](a, folder(a), today)


if __name__ == "__main__":
    main()
