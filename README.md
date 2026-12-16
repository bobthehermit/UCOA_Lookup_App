# UCOA Lookup App

Reference explorer for the New Mexico Uniform Chart of Accounts (UCOA), School Budget Bureau.

## Data flow: two OBMS reports, two builds

    1. CODES (what exists)
    COA Configuration Report.csv ─┐
                                  ├─► build_ucoa.py ─► data/ucoa_<dim>.csv ─► main app (search, code cards)
    psab/*.csv (descriptions) ────┘

    2. LINES (which fund/function/object/program/job class combos are open)
    Chart Line Listing Report.csv ─► build_chart_lines.py ─► data/chart_lines.parquet    ─┬─► Lines on my fund
                                                           data/fund_line_summary.csv    ├─► Check a request
                                                           data/_chart_lines_audit.md    └─► "where is this code open?"
                                     audit_rules.py ─────► data/_rules_audit.md (rules from config/rules.yaml)

    3. DESCRIPTIONS (rare)
    PSAB Supplement 3 PDF ─► psab_extract.py ─► psab/*.csv

| Source | Tells the app | Size | In git? |
|---|---|---|---|
| COA Configuration Report | Which codes exist in OBMS and their flags (one row per code) | ~250 KB | Yes |
| Chart Line Listing Report | Every open chart line (~1.5M rows) | ~280 MB | **No** (gitignored; only the built outputs are committed) |
| PSAB Supplement 3 | Official names and descriptions | PDF | psab/*.csv yes |

Each build also records when it ran in `data/_build_info.json` (see `build_info.py`). The app shows those times as "Pulled from OBMS"; a file's own modification time is useless on Streamlit Cloud, where every file looks as new as the last deploy.

`data/` holds generated files. Never edit them by hand. Commit them after every build, so `git diff` shows what changed in OBMS.

## First-time setup (new or restored machine)

Run from the project folder in the VS Code terminal.

    # 1. Sync with GitHub
    git status                       # should be clean
    git pull                         # bring in anything newer from GitHub

    # 2. Rebuild the virtual environment (venvs don't survive a restore/copy)
    rm -rf .venv
    python3 -m venv .venv
    source .venv/bin/activate        # prompt should now start with (.venv)

    # 3. Install libraries
    pip install -r requirements.txt

    # 4. Sanity check
    python check_setup.py

If VS Code asks, pick the `.venv` interpreter (Cmd+Shift+P → "Python: Select Interpreter").

Note: `Chart Line Listing Report.csv` is not in GitHub. On a new machine, pull it again from OBMS (Refresh B) if you need to rebuild the lines.

## Refresh routine

Start every session with:

    source .venv/bin/activate        # skip if the prompt already shows (.venv)
    git pull

### Refresh A: codes (weekly, or when funds/codes change)

1. OBMS → **Reports** → **Administrative Reports** → **COA Configuration Report**. Export as CSV.
2. Save it over `COA Configuration Report.csv` in this folder (keep the OBMS name, spaces and all).
3. Build:

        python build_ucoa.py "COA Configuration Report.csv"

4. Review `data/_build_audit.md` (or `git diff --stat data/`).

### Refresh B: chart lines (monthly, or after a batch of approved COA changes)

1. OBMS → **Reports** → **Administrative Reports** → **Chart Line Listing Report**.
   - Chart Of Accounts: the current year (e.g. `PED Uniform 2026-2027`)
   - Start Fund `10000`, End Fund `62000` (all funds)
   - **View Report**, then the save icon → **CSV**. Excel can't open it (too many rows); that's fine, the script reads it.
2. Save it over `Chart Line Listing Report.csv` in this folder.
3. Build the lines, then rerun the rules audit (it reads the new parquet):

        python build_chart_lines.py "Chart Line Listing Report.csv"
        python audit_rules.py

4. Review `data/_chart_lines_audit.md`: lines added or removed since the last build. Anything you can't match to an approved request is worth a look. Then skim `data/_rules_audit.md`.

Do Refresh A before B when you do both, so new codes have names when the lines show up.

At a new fiscal year, pick the new chart of accounts in both reports. The script prints the chart name at the top of `_chart_lines_audit.md`; check it's the year you meant.

### Log it in CHANGELOG.md

Add an entry at the top of `CHANGELOG.md` (the app's *What's new* page and sidebar box read it). Copy the facts from `data/_build_audit.md` and `data/_chart_lines_audit.md`, in plain language for program managers and SBOs. Start each bullet with its label: **App**, **Data · codes**, **Data · chart lines**, **Rules** or **Maintenance**. The instructions are in a comment at the top of the file.

### Commit and push

    git add data "COA Configuration Report.csv" CHANGELOG.md
    git commit -m "UCOA refresh YYYY-MM-DD (codes + lines)"
    git push

(The 280 MB chart line CSV stays out of git on purpose.)

The app picks up changes on its next load, or hit **Refresh data** in the sidebar (the cache otherwise holds data for an hour).

## When PSAB updates (rare)

1. `python psab_extract.py` on the new Supplement 3 PDF, output to `./psab` (see the script's header for options).
2. Commit `psab/`, then run Refresh A so the descriptions flow into `data/`.

## When the app changes

Add an **App** bullet to `CHANGELOG.md` in the same commit, so users see it under *What's new*.

## When coding rules change

Edit `config/rules.yaml` (`proposed` first, `settled` once confirmed), then `python audit_rules.py` to see how much of the existing chart the rule touches. The *Coding rules* and *Check a request* pages read the YAML fresh, so no rebuild is needed. Log settled or new rules as **Rules** in `CHANGELOG.md`.

## Run the app

    streamlit run ucoa_reference.py

## Related

- `docs/ucoa_update_process.md`: the SBB process for COA maintenance requests (who signs, steps, disputes).
- `config/workflow.csv`: signers by fund.
