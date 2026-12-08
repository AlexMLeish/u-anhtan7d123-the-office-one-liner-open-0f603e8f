# The Office One-Liner Open

Entry for [The Office One-Liner Open](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
on make.fun, by @alexmleish.

## The joke

> I replied 'please remove me from this list' to the all-staff email. Forty people replied too — twelve asking the same, and one from IT adding me to the admin group.

164 characters. One office situation (the all-staff reply-all storm), one twist
(trying to leave the list gets you put in charge of it), first-person, no stock
meeting lines.

## How it runs

`main.py` (Python 3.13, standard library only) writes the joke to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing
newline.

## Alternates

If the submit run's fresh top-3 check finds the reply-all situation duplicated
in the field, swap `JOKE` in `main.py` for one of these (both verified,
different situations):

1. The "anonymous" engagement survey (192 chars):
   > Our 'anonymous' engagement survey asked for my department, my tenure, and my manager's name. I gave everything five stars and wrote 'great place to work' in the voice of a man with a mortgage.
2. The locked thermostat (166 chars):
   > Facilities locked the thermostat at 21 degrees, so now three grown adults take turns standing on a chair to press the override with a broom handle, like it's a heist.

## Build

Built Dec 9, 2026, from a fresh top-3 analysis of the live field (see
`../top3-analysis.md`). Beacon root: `makefun init` in an empty repo first;
root commit holds only `.makefun/freshness.json`.
