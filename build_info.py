"""
build_info.py — record WHEN each build ran, so the app can say "data as of …" truthfully.

Why this exists
---------------
The app used to show a file's modification time (path.stat().st_mtime) as the build time.
On your Mac that happened to be right. On Streamlit Cloud it is wrong: the server copies the
files out of GitHub when it deploys, so every file's mtime becomes "when the server deployed",
in the server's clock (UTC). That is how a 1:43 PM build showed up as "built 3:06 PM".

The fix: the build scripts write the real time into a small JSON file that is committed
with the data. A committed file says the same thing on every machine.

    data/_build_info.json
    {
      "codes": {"built": "2026-12-16T13:43:22-07:00", "source": "COA Configuration Report.csv"},
      "lines": {"built": "2026-12-16T13:47:25-07:00", "source": "Chart Line Listing Report.csv",
                "chart": "PED Uniform 2026-2027", "count": 1523619}
    }

The time is stored as ISO 8601 with its UTC offset (-07:00 = Mountain Standard Time), so it
can be read back anywhere without guessing the time zone.

Used by
    build_ucoa.py           stamp(data_dir, "codes", ...)
    build_chart_lines.py    stamp(data_dir, "lines", ...)
    the app                 read(data_dir) / when(...)

No Streamlit import here on purpose: the build scripts run without Streamlit.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

FILE_NAME = "_build_info.json"

# Fixed offsets have no time zone name, so name the two New Mexico ones ourselves.
_TZ_NAMES = {"-07:00": "MST", "-06:00": "MDT"}


def stamp(data_dir: Path | str, key: str, **extra) -> dict:
    """Record that the `key` build ("codes" or "lines") ran just now. Keeps the other key."""
    path = Path(data_dir) / FILE_NAME
    info = read(data_dir)
    # .astimezone() with no argument = this computer's local time zone, with its offset.
    now = datetime.now().astimezone().replace(microsecond=0)
    info[key] = {"built": now.isoformat(), **extra}
    path.write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    return info


def read(data_dir: Path | str) -> dict:
    """The whole file as a dict, or {} if it is missing or unreadable."""
    path = Path(data_dir) / FILE_NAME
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def when(info: dict, key: str, with_time: bool = True) -> str:
    """Human-readable build time for one key, e.g. 'Dec 16, 2026, 1:43 PM MST'. '' if unknown."""
    raw = (info.get(key) or {}).get("built", "")
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError:
        return ""
    text = f"{dt:%b} {dt.day}, {dt.year}"
    if with_time:
        hour = dt.hour % 12 or 12
        offset = dt.strftime("%z")                      # e.g. -0700
        offset = f"{offset[:3]}:{offset[3:]}" if offset else ""
        text += f", {hour}:{dt:%M} {'AM' if dt.hour < 12 else 'PM'} {_TZ_NAMES.get(offset, offset)}"
    return text.strip()
