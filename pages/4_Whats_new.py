"""
pages/4_Whats_new.py — the changelog, readable by anyone who uses the tool.

Renders CHANGELOG.md from the project folder (parsing lives in ui_common.py, so the sidebar
"What's new" box on the home page and this page read it the same way). Every change carries a
label — App, Data · codes, Data · chart lines, Rules, Maintenance — and the filter lets an SBO
who only cares about new funds and lines see just those.

To add an entry, edit CHANGELOG.md (instructions are in a comment at its top). No code change.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))          # lets this page import modules from the project folder

import streamlit as st

from ui_common import CHANGELOG_LABELS, changelog, data_as_of, entry_markdown, setup_page, tag_html

setup_page("What's new")

asof = data_as_of()
st.caption(
    f"Codes last pulled from OBMS **{asof['codes'] or 'date not on record'}** · "
    f"chart lines **{asof['lines'] or 'date not on record'}**."
)

intro, entries = changelog()
if not entries:
    st.info("No changelog found.")
    st.stop()

with st.expander("What the labels mean", expanded=False):
    st.markdown(intro, unsafe_allow_html=True)

# st.pills: a row of toggle buttons. selection_mode="multi" returns the list of labels that
# are switched on. Default = all on, so the page opens showing everything.
picked = st.pills("Show", list(CHANGELOG_LABELS), selection_mode="multi",
                  default=list(CHANGELOG_LABELS), format_func=lambda x: x)
labels = set(picked or [])
everything = labels == set(CHANGELOG_LABELS)

shown = 0
for entry in entries:
    md = entry_markdown(entry, None if everything else labels)
    if not md:
        continue                       # nothing in this entry under the chosen labels
    date, _, title = entry["heading"].partition(" — ")
    st.markdown(f"#### {date}" + (f" · {title}" if title else ""))
    st.markdown(md, unsafe_allow_html=True)
    shown += 1

if shown == 0:
    st.info("Nothing under those labels. Switch one back on above.")
