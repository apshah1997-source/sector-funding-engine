#!/usr/bin/env python3
"""Sector funding engine. Checks hand-entered, sourced rows. It never browses or publishes.

  python3 engine.py run quantum_sensing
  python3 engine.py verdict quantum_sensing "Company" chase|watch|ignore "reason"
  python3 engine.py run quantum_sensing --private ../some_folder

--private adds a thesis and marks kept in a folder outside this repository
(theses/*.txt and data/<sector>/matches.csv) and writes that table back to that folder only.
"""
import configparser, csv, re, sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
STAGES = ["lab", "pre-seed", "seed", "series A", "series B", "series C+", "exit or listed", "not raising", "unclear"]
TYPES = {"round", "grant", "tender", "paper", "trial", "acquisition", "listing", "launch", "licence"}
MATURITY = {"lab demo", "product", "deployed", "unclear"}
LEVELS = {"system", "subsystem", "component", "material", "unclear"}
COVERS = {"equity", "grant", "contract", "debt", "mixed", ""}
NOT_ADDED = {"mixed": "equity and grant mixed", "debt": "loan or convertible note", "": "kind of money not stated"}
MARKS = ["fits", "doesn't fit", "can't tell"]
VERDICTS = {"chase", "watch", "ignore"}
COMPARE = ["stage", "date", "amount", "maturity"]   # fields checked for conflicts


# ---------- small helpers ----------
def read_csv(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]

def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def read_ini(path):
    c = configparser.ConfigParser(interpolation=None)
    c.optionxform = str                       # keep "C1" as "C1"; the default lowercases it
    if not c.read(path, encoding="utf-8"):
        sys.exit(f"Missing file: {path}")
    return c

def source_problem(url):
    """Return '' if the source is usable, otherwise the reason it is not."""
    p = urlparse(url)
    if p.scheme not in ("http", "https") or "." not in p.netloc:
        return "no source"
    host = p.netloc.lower()
    if host == "linkedin.com" or host.endswith(".linkedin.com"):
        return "LinkedIn is not allowed"
    return ""

def unopened(url, opened):
    """True if sources.csv does not show that this page was actually read."""
    return opened.get(url, "not opened") == "not opened"

def money(amount, currency):
    if not amount:
        return ""
    n = float(amount)
    if currency == "INR":
        return f"INR {n / 1e7:g} crore"
    return f"{currency} {n / 1e6:g}M"

def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]) + "\n"


# ---------- 0. saved verdicts, read first ----------
def current_verdicts(sector, path=None):
    latest = {}
    for r in read_csv(path or ROOT / "verdicts" / "verdicts.csv"):
        if r["sector"] == sector:
            latest[r["company"]] = r          # later rows replace earlier ones; history stays in the file
    return latest

def add_verdict(sector, company, verdict, reason, path=None):
    if verdict not in VERDICTS or not reason.strip():
        sys.exit("A verdict must be chase, watch or ignore, and needs a reason.")
    path = path or ROOT / "verdicts" / "verdicts.csv"
    rows = read_csv(path)
    rows.append(dict(date=date.today().isoformat(), sector=sector, company=company,
                     verdict=verdict, reason=reason.strip()))
    write_csv(path, rows, ["date", "sector", "company", "verdict", "reason"])


# ---------- 1. tracker ----------
def check_event(r, use_cases=None):
    problem = source_problem(r["source_url"])
    if problem:
        return problem
    for field, allowed in [("event_type", TYPES), ("stage", STAGES), ("maturity", MATURITY),
                           ("level", LEVELS), ("amount_covers", COVERS)]:
        if r[field] not in allowed:
            return f"bad {field}: {r[field]!r}"
    if not r["event_id"] or not r["company"] or not r["use_case"]:
        return "event_id, company and use_case are required"
    if r["event_type"] == "trial" and not re.search(r"published:? (\d{4}|not stated)", r["note"], re.I):
        return "a trial is dated by the trial, so its note must give the publication date"
    if use_cases and r["use_case"] not in use_cases:
        return f"use_case not in settings: {r['use_case']!r}"
    if r["amount"]:
        try:
            float(r["amount"])
        except ValueError:
            return "amount is not a number"
        if not r["currency"]:
            return "amount without currency"
    return ""

def clean_events(raw, use_cases=None):
    """Input: one row per source. Output: one row per event, keeping every differing value."""
    good, rejected, seen, repeats = [], [], set(), 0
    for r in raw:
        why = check_event(r, use_cases)
        if why:
            rejected.append({**r, "rejected_because": why})
            continue
        key = tuple(r.values())
        if key in seen:
            repeats += 1
            continue
        seen.add(key)
        good.append(r)

    groups = defaultdict(list)
    for r in good:
        groups[r["event_id"]].append(r)

    events, conflicts = [], []
    for eid, rows in groups.items():
        ev = dict(rows[0])
        clash = []
        for f in COMPARE:
            by_value = defaultdict(list)
            for r in rows:
                v = money(r["amount"], r["currency"]) if f == "amount" else r[f]
                if f == "date":
                    v = v[:7]                 # a few days' difference in reporting is not a conflict
                if v and v != "unclear":      # blank or unclear means the source did not say
                    by_value[v].append(r["source_url"])
            if len(by_value) > 1:
                clash.append(f)
                conflicts.append(dict(event_id=eid, company=ev["company"], field=f, values=dict(by_value)))
                ev[f] = " | ".join(by_value)
        urls = list(dict.fromkeys(r["source_url"] for r in rows))
        ev["conflicts"] = ", ".join(clash)
        ev["source_count"] = len(urls)
        ev["source_url"] = " ; ".join(urls)
        ev["note"] = " / ".join(dict.fromkeys(r["note"] for r in rows if r["note"]))
        events.append(ev)
    return events, conflicts, rejected, repeats

def possible_duplicates(events):
    """Different ids that look like one event. A warning only: a person decides."""
    out = []
    for i, a in enumerate(events):
        for b in events[i + 1:]:
            same = all(a[k].lower() == b[k].lower() for k in ("company", "event_type", "use_case"))
            if same and a["date"][:7] == b["date"][:7]:
                out.append((a["event_id"], b["event_id"]))
    return out

def stage_map(events, since="", also_computing=""):
    """Rounds before `since`, or without a date, are left out of the map and named underneath.
    Companies that also do computing are counted in full and named underneath."""
    left_out = [e for e in events if e["event_type"] == "round" and max(e["date"].split(" | ")) < (since or "0")]
    skip = {e["event_id"] for e in left_out}
    events = [e for e in events if e["event_id"] not in skip]
    rows = []
    for s in STAGES:
        here = [e for e in events if e["stage"] == s]
        n = lambda *t: sum(e["event_type"] in t for e in here)
        totals, aside = defaultdict(float), []
        for e in here:
            if e["event_type"] != "round":
                continue
            if "amount" in e["conflicts"]:
                aside.append(f"{e['company']}: {e['amount'].replace(' | ', ' or ')} (conflict)")
            elif e["amount"] and e["amount_covers"] == "equity":
                totals[e["currency"]] += float(e["amount"])
            elif e["amount"]:
                aside.append(f"{e['company']}: {money(e['amount'], e['currency'])} ({NOT_ADDED.get(e['amount_covers'], e['amount_covers'])})")
        rows.append([s, n("round"), n("grant"), n("tender"), n("paper"), n("trial"), n("launch", "licence"), n("acquisition", "listing"),
                     "; ".join(money(v, c) for c, v in totals.items()) or "-", "; ".join(aside) or "-"])
    clash = [f"{e['company']} ({e['stage'].replace(' | ', ' or ')}; {e['amount'].replace(' | ', ' or ') if 'amount' in e['conflicts'] else money(e['amount'], e['currency'])}, {e['amount_covers']})"
             for e in events if "stage" in e["conflicts"]]
    text = table(["Stage", "Rounds", "Grants", "Tenders", "Papers", "Trials", "Launches, licences", "Exits", "Equity added up", "Not added up"], rows)
    if clash:
        text += "\nStage itself is in conflict, so not placed above: " + ", ".join(clash) + "\n"
    if left_out:
        text += f"\nRounds before {since} or undated, left out: " + ", ".join(
            f"{e['company']} {e['stage']} ({e['date'] or 'no date'})" for e in left_out) + "\n"
    present = {e["company"] for e in events if e["event_type"] in ("round", "listing")}
    both = [n.strip() for n in also_computing.split(";") if n.strip() in present]
    if both:
        text += "\nAlso do computing, counted in full; the sensing share is not known: " + ", ".join(both) + "\n"
    return text

def years(start, end):
    """Years between YYYY or YYYY-MM dates. Year-only dates give a whole-year estimate."""
    if not start:
        return "can't tell"
    y = lambda d: (int(d[:4]), int(d[5:7]) if len(d) >= 7 else None)
    (y1, m1), (y2, m2) = y(start), y(end)
    if m1 is None or m2 is None:
        return f"about {y2 - y1}"
    return f"{(y2 - y1) + (m2 - m1) / 12:.1f}"

def exits_table(rows):
    return table(["Company", "Exit", "Status", "Years from founding", "Years from first investment", "Basis"],
                 [[r["company"], f"{r['exit_type']} {r['exit_date']}", r["status"], years(r["founded"], r["exit_date"]),
                   years(r["first_investment"], r["exit_date"]), r["note"]] for r in rows])


# ---------- 2. matcher ----------
def stage_maps(events, since, without, also_computing=""):
    """The full map, then the same map with named companies taken out, to show how much rests on them."""
    text = stage_map(events, since, also_computing)
    for names in filter(None, (w.strip() for w in without.split(";"))):
        drop = {n.strip() for n in names.split(",")}
        text += f"\n## Without {names}\n\n" + stage_map([e for e in events if e["company"] not in drop], since, also_computing)
    return text

def match_table(rows, theses, verdicts):
    """Counts only. No weights and no single score, so nothing is hidden in the arithmetic."""
    text = ""
    companies = list(dict.fromkeys(r["company"] for r in rows))
    for name, thesis in theses.items():
        text += f"## {thesis['about']['name']}\n\n"
        out = []
        for c in companies:
            mine = {r["criterion"]: r for r in rows if r["company"] == c and r["thesis"] == name}
            missing = [k for k in thesis["criteria"] if k not in mine]
            counts = [sum(r["mark"] == m for r in mine.values()) for m in MARKS]
            gates = [k for k in thesis["about"].get("must_pass", "").split() if mine.get(k, {}).get("mark") == "doesn't fit"]
            out.append([c, *counts, ", ".join(gates) or "-", verdicts.get(c, {}).get("verdict", "none yet")]
                       + ([f"MISSING {missing}"] if missing else [""]))
        text += table(["Company", "Fits", "Doesn't fit", "Can't tell", "Must-pass points failed", "Saved verdict", ""], out) + "\n"
        for c in companies:
            text += f"### {c}\n\n" + table(["Point", "Mark", "Why", "Source"],
                [[f"{r['criterion']}: {thesis['criteria'].get(r['criterion'], '?')}", r["mark"], r["reason"], r["source_url"]]
                 for r in rows if r["company"] == c and r["thesis"] == name]) + "\n"
    return text


# ---------- 3. challenger ----------
def challenge_problem(r, opened):
    """A search that found nothing has no page to cite, so its search terms are accepted instead."""
    if r["effect"] == "not found" and not r["source_url"]:
        return "" if r.get("search_terms") else "not found needs a source or the search terms used"
    return source_problem(r["source_url"]) or (
        "rests on a page that was not opened" if unopened(r["source_url"], opened) else "")

def challenge_source(r):
    terms = f"Searched: {r['search_terms']}" if r.get("search_terms") else ""
    return " ; ".join(filter(None, [r["source_url"], terms]))

def challenge_table(rows, conclusions):
    untested = [f"{k}: {v}" for k, v in conclusions.items() if k not in {r["conclusion"] for r in rows}]
    text = ""
    for k, v in conclusions.items():
        text += f"## {k}. {v}\n\n" + table(["What would prove it wrong", "What was found", "Effect", "Source or search"],
            [[r["would_disprove"], r["found"], r["effect"], challenge_source(r)] for r in rows if r["conclusion"] == k]) + "\n"
    if untested:
        text += "NOT YET CHALLENGED: " + "; ".join(untested) + "\n"
    return text, untested


# ---------- run everything in order ----------
def run(sector, private=None):
    cfg = read_ini(ROOT / "settings" / f"{sector}.txt")
    if cfg["sector"]["approved_to_run"].lower() != "yes":
        sys.exit(f"{sector} is not approved to run.")

    verdicts = current_verdicts(sector)
    print("SAVED VERDICTS:", "; ".join(f"{c} = {v['verdict']} ({v['reason']})" for c, v in verdicts.items()) or "none saved yet")

    data, out = ROOT / "data" / sector, ROOT / "out" / sector
    out.mkdir(parents=True, exist_ok=True)
    save = lambda name, text: (out / name).write_text(text, encoding="utf-8")

    raw = read_csv(data / "events.csv")
    events, conflicts, rejected, repeats = clean_events(raw, cfg["use_cases"])
    write_csv(out / "events_clean.csv", events, list(raw[0]) + ["conflicts", "source_count"])
    write_csv(out / "rejected.csv", rejected, list(raw[0]) + ["rejected_because"])
    save("1_stage_map.md", "# Stage map\n\n" + stage_maps(events, cfg["sector"].get("map_rounds_from", ""), cfg["sector"].get("show_without", ""),
                                                            cfg["sector"].get("also_computing", "")))
    save("1_conflicts.md", "# Conflicts: every value kept, none chosen\n\n" + table(
        ["Company", "Field", "Value", "Reported by"],
        [[c["company"], c["field"], v, " ; ".join(u)] for c in conflicts for v, u in c["values"].items()]))

    opened = {r["source_url"]: r["read"] for r in read_csv(data / "sources.csv")}
    for u in sorted({r["source_url"] for r in raw if not source_problem(r["source_url"]) and unopened(r["source_url"], opened)}):
        print("PAGE NOT OPENED, treat its events as unconfirmed:", u)

    bad = 0
    checked = {}
    for name in ("exits", "matches", "challenges"):
        checked[name] = []
        for r in read_csv(data / f"{name}.csv"):
            why = challenge_problem(r, opened) if name == "challenges" else source_problem(r["source_url"])
            if name == "matches" and r["mark"] not in MARKS:
                why = why or "bad mark"
            if name == "matches" and unopened(r["source_url"], opened):
                why = why or "rests on a page that was not opened"
            if why:
                bad += 1
                print(f"REJECTED in {name}.csv: {why}: {list(r.values())[:3]}")
            else:
                checked[name].append(r)

    save("1_exits.md", "# Exits\n\n" + exits_table(checked["exits"]))
    theses = {t: read_ini(ROOT / "theses" / f"{t}.txt") for t in cfg["sector"]["theses"].split()}
    save("2_matcher.md", "# Matcher\n\n" + match_table(checked["matches"], theses, verdicts))
    if private:
        private = Path(private).resolve()
        if private == ROOT or ROOT in private.parents:
            sys.exit("The private folder must be outside this repository.")
        extra = {p.stem: read_ini(p) for p in sorted((private / "theses").glob("*.txt"))}
        rows = read_csv(private / "data" / sector / "matches.csv")
        bad_rows = [r for r in rows if source_problem(r["source_url"]) or r["mark"] not in MARKS or unopened(r["source_url"], opened)]
        for r in bad_rows:
            print("REJECTED in private matches:", r["company"], r["criterion"])
        (private / f"{sector}_private_matcher.md").write_text(
            "# Private matcher\n\n" + match_table([r for r in rows if r not in bad_rows], extra, verdicts), encoding="utf-8")
    text, untested = challenge_table(checked["challenges"], cfg["conclusions"])
    save("3_challenger.md", "# Challenger\n\n" + text)

    print(f"{len(raw)} source rows -> {len(events)} events; {repeats} exact repeats dropped; "
          f"{len(rejected) + bad} rows rejected; {len(conflicts)} conflicts flagged")
    for a, b in possible_duplicates(events):
        print(f"POSSIBLE DUPLICATE, check by hand: {a} and {b}")
    for u in untested:
        print("NOT YET CHALLENGED:", u)
    print("Written to", out.relative_to(ROOT))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "run":
        run(a[1])
    elif len(a) == 4 and a[0] == "run" and a[2] == "--private":
        run(a[1], a[3])
    elif len(a) == 5 and a[0] == "verdict":
        add_verdict(*a[1:])
        print("Saved.")
    else:
        sys.exit(__doc__)
