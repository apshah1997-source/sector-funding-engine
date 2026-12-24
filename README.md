# Sector funding engine

Designed by Atharva Shah, built with Claude

A small, checkable way to answer three questions about a hard-technology sector:

1. **Tracker:** where is money building up, from lab to late stage, and where does it stop?
2. **Matcher:** which companies fit a public investment thesis, and what can't be told from public facts?
3. **Challenger:** what would prove the conclusions wrong?

Quantum sensing has been run in full. Defence subsystems and semiconductors have draft settings and are switched off.

**Start here:** [reports/quantum_sensing.md](reports/quantum_sensing.md)

## What it is and isn't
- A person, or an AI assistant following `agent/weekly_run.md`, does the research and enters the rows.
- `engine.py` checks those rows. It merges reports of the same event, rejects rows without a source (or, for a search that found nothing, without its search terms), flags conflicts and builds the tables.
- The script does not search the web, judge companies, schedule anything or publish anything.
- It cannot tell whether a source is true. It checks that one is given and that the page was recorded as opened.

## Run it
Needs Python 3 and nothing else. Tested on 3.13.

```
python3 engine.py run quantum_sensing
python3 engine.py verdict quantum_sensing "Company name" watch "Waiting for an independent test"
python3 -m unittest discover tests
```

On Windows, use `python` instead of `python3`.

A thesis that should stay private can be kept in a folder outside this repository, with its own `theses/` and `data/<sector>/matches.csv`. Its results are written back to that folder only:

```
python3 engine.py run quantum_sensing --private ../some_folder
```

## Files
| Path | What it holds |
|---|---|
| `agent/weekly_run.md` | Step-by-step instructions an AI assistant can follow alone |
| `rules/rules.md` | How research is done and what each label means |
| `settings/` | One text file per sector: definition, use cases, search terms, conclusions to test |
| `theses/` | The public thesis as a plain list |
| `data/<sector>/events.csv` | One row per event per source |
| `data/<sector>/sources.csv` | Every page used, how it was read, and any text aimed at AI tools |
| `data/<sector>/exits.csv` | Founding, first investment and exit dates |
| `data/<sector>/matches.csv` | One mark per company per thesis point |
| `data/<sector>/challenges.csv` | What would prove each conclusion wrong, and what was found |
| `verdicts/verdicts.csv` | Chase, watch or ignore decisions, with reasons. Read first on every run |
| `out/<sector>/` | Made by the script, so edits there are lost. `events_clean.csv` has one row per event |
| `runs/<date>.md` | Progress of each run, saved after every pass. Made by the first run that uses it |
| `reports/` | Written from the tables. New drafts go in `reports/drafts/` |
| `docs/design_choices.md` | Why it is built this way |

## Start a new sector
1. Fill in its settings file, including the conclusions.
2. Make a matching folder in `data/` with the same five CSV headers as quantum sensing.
3. Change `approved_to_run` to `yes`.

## Limits
- Public information only. No confidential data. No LinkedIn.
- The tracker is a sample, not a full market count.
- The thesis is paraphrased from public remarks. The firm has not reviewed or endorsed this.
- Not investment advice.
