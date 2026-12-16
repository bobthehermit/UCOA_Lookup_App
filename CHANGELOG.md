# What's new

Changes to the UCOA Lookup App and the data behind it, newest first.

Each line starts with a label:

- **App**: how the tool works (new pages, search, filters).
- **Data · codes**: funds, functions, objects, programs or job classes added or changed in OBMS (from the COA Configuration Report).
- **Data · chart lines**: lines opened or closed in OBMS (from the Chart Line Listing Report).
- **Rules**: SBB coding rules used to review chart line requests (*Coding rules* page).
- **Maintenance**: behind-the-scenes work by the School Budget Bureau. Nothing changes for users.

PSAB Supplement 3 remains the authoritative guidance. This log records what changed in the tool.

<!--
HOW TO ADD AN ENTRY (for SBB maintainers)
- Newest on top. One "## YYYY-MM-DD" heading per release; an optional title after an em dash.
- Every bullet starts with one of the labels above, in bold, exactly as written.
- Write for a program manager or SBO: what changed and why it matters, not file names.
- Data entries: copy the facts from data/_build_audit.md and data/_chart_lines_audit.md.
-->

## 2026-12-16 — Data refresh, simpler code lookup, this page

- **App** The *Dimension* list on *Code lookup* now starts with **All**, which searches every dimension at once. This replaces the separate *All dimensions* checkbox. Pick a single dimension to browse it page by page and to use its *Type* and fund filters.
- **App** New *What's new* page (this log). The latest changes also appear in the sidebar.
- **App** The sidebar now shows when the codes and the chart lines were last pulled from OBMS. The old "Source of truth built" time showed when the website last restarted, not when the data was pulled.
- **Data · codes** Fund **27598** Public School AED Purchase and Supply Fund added.
- **Data · codes** Fund **24220** Disability Innovation Fund (DIF), CFDA 84.421E, is now set as reimbursable in OBMS.
- **Data · chart lines** 129 lines opened: 116 on **27579** Suicide Prevention and Youth Behavioral Health Supports (functions 1000, 2100–2400, 2600, 3100 and 3300), 10 on **27520** Math Lab Pilot (instruction salaries and benefits, program 1010) and 3 on the new fund **27598**. No lines closed.
- **Maintenance** README now covers both data refreshes (codes and chart lines).

## 2026-11-24

- **App** *Open chart lines* by fund: added a hint about reading the lines. Program names and UCOA descriptions display more cleanly.

## 2026-11-17 — Coding rule updates

- **Rules** R018 (guidance): staff wellness sessions that staff attend go to object 53330 with the staff function, whoever provides them. Individual services from a non-licensed provider go to 2500.55915.
- **Rules** Food rule (56116 Food is used only with function 3100) settled, with a clearer example.
- **Rules** Object 58215 Restricted Expenditures: R025 (not opened in reimbursement-based flow-through funds, 24xxx and 27xxx) and R026, proposed (used only in operational funds 11000, 15100 and 15200).

## 2026-11-16 — Where is a code open?

- **App** *Open chart lines* has a **By code** view: pick any code and see every fund where it is open. Each code card on *Code lookup* links to it.

## 2026-11-14 — Fuller PSAB descriptions

- **App** Descriptions keep the manual's formatting (numbered lists, roman numerals, bold) and show the PSAB Supplement 3 page number.
- **App** Codes that are in PSAB Supplement 3 but not in OBMS are now included and marked **books only**: the optional sub-functions (for example 2220, which rolls up to 2200) and the balance sheet objects. Districts can use these in their own books; OBMS sees only the parent code. A *Where it can be used* filter shows one group or the other.
- **App** Codes required for NCES reporting are flagged, with a filter.

## 2026-11-12 — Chart lines and coding rules

- **App** New *Open chart lines* page: every line open on a fund in OBMS.
- **App** New *Check new lines* page: test the lines you plan to request against PSAB and the SBB coding rules before submitting a COA Maintenance Form. It also shows who signs for the fund.
- **App** New *Coding rules* page.
- **Data · chart lines** First load of the full Chart Line Listing Report: 1,523,490 lines on 468 funds (PED Uniform 2026-2027).

## 2026-10-30

- **App** Search ranks results by best match and searches by whole words. Notice added that PSAB Supplement 3 is the authoritative guidance.
- **App** Fixed PSAB names and descriptions that were cut off or mixed together.

## 2026-10-27 — Data refresh

- **Data · codes** Fund **28229** Department of Information Technology, Office of Broadband Access & Expansion, added.
- **Data · codes** Funds **27533** (FY27 Near Peer Tutoring) and **28227** (GRO, Southwest New Mexico Council of Governments) renamed. Missing grant names filled in.

## 2026-09-14 — Data refresh

- **Data · codes** Fund renames, including 28161 (Project Bridges UNM → Department of Workforce Solutions) and 27579 (now Suicide Prevention and Youth Behavioral Health Supports).
- **Data · codes** About 150 federal flow-through funds (24xxx) moved to new revenue objects: current year 44500, prior year 44504.

## 2026-07-12

- **App** Search across all dimensions at once. Fund cards show the PED program manager and BAR approver.

## 2026-07-04

- **App** Header layout fixed. Revenue object detail removed from individual grant fund cards.

## 2026-07-03

- **Maintenance** Codes now come straight from the OBMS COA Configuration Report instead of a Google Sheet.

## 2026-06-29

- **App** First version of the UCOA Lookup App.
