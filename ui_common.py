"""
ui_common.py — look-and-feel shared by every page of the UCOA app.

Why this file exists
--------------------
Each Streamlit page is its own script. Without a shared module, every page
would need its own copy of the logo code, the brand CSS and the page menu, and
they would drift apart. Pages import from here instead:

    from ui_common import setup_page
    setup_page("Lines open on a fund")

The page menu
-------------
Streamlit's automatic menu names pages after their file names ("ucoa reference").
We turn that menu off (.streamlit/config.toml → showSidebarNavigation = false)
and draw our own with st.page_link, so the labels and order are ours.
To add a page: add one line to PAGES below.
"""

import base64
import re
from io import BytesIO
from pathlib import Path

import streamlit as st

import build_info

ROOT = Path(__file__).parent
LOGO_PATH = ROOT / "300 DPI NM PED Logo JPEG.jpg"
LOGO_LINK = "https://web.ped.nm.gov/bureaus/school-budget-bureau/"

# (file, menu label, icon, one-line description for the home-page cards)
PAGES = [
    ("ucoa_reference.py",            "Code lookup",       ":material/search:",
     "What a fund, function, object, program or job class code means."),
    ("pages/1_Lines_on_my_fund.py",  "Open chart lines",  ":material/list_alt:",
     "Which lines are open on a fund, and which funds a code is open on."),
    ("pages/2_Check_a_request.py",   "Check new lines",   ":material/fact_check:",
     "Test lines you plan to request against PSAB and SBB coding rules."),
    ("pages/3_Coding_rules.py",      "Coding rules",      ":material/gavel:",
     "The coding rules SBB applies when reviewing line requests."),
    ("pages/4_Whats_new.py",         "What's new",        ":material/new_releases:",
     "Changes to the tool and to the OBMS data behind it."),
]
# Pages in the menu that don't get a card on the home page (the row stays at three tools).
NO_CARD = {"pages/4_Whats_new.py"}

DATA_DIR = ROOT / "data"
CHANGELOG_PATH = ROOT / "CHANGELOG.md"

BRAND_CSS = """
<style>
.block-container { padding-top: 3rem !important; max-width: 1180px; }
h1, h2, h3, h4 { color: #245d62; font-weight: 600; }
.ped-eyebrow { font-size: 11px; letter-spacing: .12em; text-transform: uppercase;
               color: #7a8a86; font-weight: 600; }
.ped-title { font-family: Georgia, "Times New Roman", serif; font-size: 1.6rem;
             color: #245d62; font-weight: 600; margin: .15rem 0 .6rem; line-height: 1.25; }
.ped-rule { display: flex; height: 3px; margin-bottom: 1.3rem; }
.ped-rule .g { width: 46px; background: #edc872; }
.ped-rule .t { flex: 1; background: #245d62; }
.desc-box { background: #f7f6f2; border-left: 3px solid #edc872; padding: 10px 14px;
            border-radius: 0 6px 6px 0; font-size: 13px; color: #3a3a38; line-height: 1.55; }
.desc-box.fallback { border-left-color: #cdd7d3; color: #55605c; font-style: italic; }
/* formatted PSAB text (PSABHtml): paragraphs, numbered lists, roman-numeral sub-lists, footnotes */
.desc-box p { margin: 0 0 .65em; }
.desc-box p:last-child { margin-bottom: 0; }
.desc-box ol, .desc-box ul { margin: .25em 0 .65em 0; padding-left: 1.9em; }
.desc-box li { margin-bottom: .3em; font-size: 13px; }
.desc-box ol.psab-roman { list-style-type: lower-roman; margin-top: .35em; }
.desc-box ul.psab-codes { list-style: none; padding-left: .4em; }
.desc-box .psab-footnote { font-size: 12px; color: #6b6b66; border-top: 1px solid #e3e3dd;
                           padding-top: .5em; margin-top: .8em; }
.psab-page { font-size: 12px; color: #7a8a86; margin: 4px 0 10px; }
a { color: #245d62; text-decoration: none; }
a:hover { color: #1a474b; text-decoration: underline; }
.stDownloadButton button { background: #245d62; color: #fff !important; border: none; }
.stDownloadButton button:hover { background: #1a474b; }
.stDownloadButton button p, .stDownloadButton button span { color: #fff !important; }
[data-testid="stExpander"] { border: 0.5px solid #ececec; border-radius: 8px; }
/* changelog labels (CHANGELOG.md → "What's new") */
.cl-tag { display: inline-block; font-size: 11px; font-weight: 600; padding: 1px 8px;
          border-radius: 10px; margin-right: 6px; vertical-align: 1px; white-space: nowrap; }
.cl-app   { background: #e3eeee; color: #245d62; }
.cl-codes { background: #fbf0d4; color: #7a5a12; }
.cl-lines { background: #f6e6c8; color: #7a4a12; }
.cl-rules { background: #ece6f3; color: #4f3b73; }
.cl-maint { background: #eeeeea; color: #66665f; }
</style>
"""


@st.cache_data(show_spinner=False)
def _logo_html() -> str:
    """The logo as an <img> tag with the picture embedded as text (base64)."""
    try:
        from PIL import Image
        buf = BytesIO()
        Image.open(LOGO_PATH).save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode()
        return (f'<a href="{LOGO_LINK}" target="_blank"><img src="data:image/png;base64,{b64}" '
                f'style="max-height:90px;height:auto;max-width:100%"></a>')
    except Exception:
        return ""


def sidebar_nav() -> None:
    """Draw the page menu in the sidebar. Pages whose file is missing are skipped."""
    st.sidebar.markdown("### Tools")
    for path, label, icon, _ in PAGES:
        if (ROOT / path).exists():
            st.sidebar.page_link(path, label=label, icon=icon)
    st.sidebar.divider()


def page_cards(skip: str = "") -> None:
    """A row of link cards (used on the home page to point at the other tools)."""
    items = [p for p in PAGES if p[0] != skip and p[0] not in NO_CARD and (ROOT / p[0]).exists()]
    if not items:
        return
    for col, (path, label, icon, blurb) in zip(st.columns(len(items)), items):
        with col.container(border=True):
            st.page_link(path, label=f"**{label}**", icon=icon)
            st.caption(blurb)


def setup_page(title: str, tab_title: str | None = None) -> None:
    """Call first on every extra page: tab title, brand CSS, logo, menu, heading."""
    st.set_page_config(page_title=f"{tab_title or title} · UCOA", layout="wide",
                       initial_sidebar_state="expanded")
    st.markdown(BRAND_CSS, unsafe_allow_html=True)
    logo = _logo_html()
    if logo:
        st.sidebar.markdown(logo, unsafe_allow_html=True)
    st.sidebar.caption("School Budget Bureau")
    sidebar_nav()
    st.markdown(
        '<div class="ped-eyebrow">New Mexico PED · School Budget Bureau</div>'
        f'<div class="ped-title">{title}</div>'
        '<div class="ped-rule"><span class="g"></span><span class="t"></span></div>',
        unsafe_allow_html=True,
    )


# ─── Data freshness ───────────────────────────────────────────────────
# The build scripts write data/_build_info.json (see build_info.py). We show that instead of
# a file's modification time, which on Streamlit Cloud is the deploy time, not the build time.

def data_as_of(with_time: bool = True) -> dict[str, str]:
    """{'codes': 'Dec 16, 2026, 1:43 PM MST', 'lines': ...}; '' for a build not on record."""
    info = build_info.read(DATA_DIR)
    return {k: build_info.when(info, k, with_time) for k in ("codes", "lines")}


def sidebar_data_status() -> None:
    """The 'pulled from OBMS' box in the sidebar."""
    asof = data_as_of()
    rows = [("Codes", asof["codes"]), ("Chart lines", asof["lines"])]
    body = "  \n".join(f"**{label}:** {when or 'not on record'}" for label, when in rows)
    st.sidebar.success(f"Pulled from OBMS  \n{body}")


# ─── Changelog ────────────────────────────────────────────────────────
# CHANGELOG.md is plain markdown, so it reads fine on GitHub too. Here we split it into
# entries (one per "## " heading) and turn each bold label into a colored tag.

CHANGELOG_LABELS = {          # label as written in CHANGELOG.md → CSS class
    "App": "cl-app",
    "Data · codes": "cl-codes",
    "Data · chart lines": "cl-lines",
    "Rules": "cl-rules",
    "Maintenance": "cl-maint",
}
_LABEL_RE = re.compile(r"^- \*\*(" + "|".join(re.escape(k) for k in CHANGELOG_LABELS) + r")\*\* ?",
                       re.MULTILINE)


@st.cache_data(show_spinner=False)
def load_changelog(mtime: float = 0.0) -> tuple[str, list[dict]]:
    """(intro, entries). Each entry: {'heading': str, 'bullets': [(label, text), ...], 'other': str}.

    `mtime` isn't used inside the function. It's there for the cache: st.cache_data keys the
    stored result on the arguments, so passing the file's modification time means an edited
    CHANGELOG.md is re-read and an unchanged one is not. (An argument whose name starts with
    an underscore would be skipped by the cache, so this one deliberately has none.)
    """
    try:
        text = CHANGELOG_PATH.read_text(encoding="utf-8")
    except OSError:
        return "", []
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)   # maintainer notes stay out of the app
    parts = re.split(r"^## ", text, flags=re.MULTILINE)
    intro = re.sub(r"^# .*\n", "", parts[0]).strip()
    entries = []
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        bullets, other = [], []
        for line in body.strip().splitlines():
            m = _LABEL_RE.match(line)
            if m:
                bullets.append((m.group(1), line[m.end():].strip()))
            elif line.strip():
                other.append(line)
        entries.append({"heading": heading.strip(), "bullets": bullets, "other": "\n".join(other)})
    return intro, entries


def changelog() -> tuple[str, list[dict]]:
    mtime = CHANGELOG_PATH.stat().st_mtime if CHANGELOG_PATH.exists() else 0.0
    return load_changelog(mtime)


def tag_html(label: str) -> str:
    return f'<span class="cl-tag {CHANGELOG_LABELS.get(label, "cl-maint")}">{label}</span>'


def entry_markdown(entry: dict, labels: set[str] | None = None) -> str:
    """One entry's bullets as markdown with colored tags; '' if no bullet matches `labels`."""
    rows = [f"- {tag_html(lab)}{txt}" for lab, txt in entry["bullets"] if labels is None or lab in labels]
    if not rows:
        return ""
    return "\n".join(rows) + ("\n\n" + entry["other"] if entry["other"] and labels is None else "")


def sidebar_whats_new() -> None:
    """Latest changelog entry in a sidebar expander, with a link to the full log."""
    _, entries = changelog()
    if not entries:
        return
    latest = entries[0]
    with st.sidebar.expander(f"What's new · {latest['heading'].split(' — ')[0]}", expanded=False):
        title = latest["heading"].partition(" — ")[2]
        if title:
            st.markdown(f"**{title}**")
        st.markdown(entry_markdown(latest), unsafe_allow_html=True)
        st.page_link("pages/4_Whats_new.py", label="All changes", icon=":material/history:")

