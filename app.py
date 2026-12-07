"""Real Estate Portal - Streamlit entry point.

Run locally with:  streamlit run app.py
All app files sit next to this one (no sub-folders needed).
"""
import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

st.set_page_config(
    page_title="Real Estate Portal",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

PAGES = [
    # (file, title, icon, section)
    ("page_home.py", "Home", "🏠", "Explore"),
    ("page_browse.py", "Browse Properties", "🔎", "Explore"),
    ("page_map.py", "Map View", "🗺️", "Explore"),
    ("page_shortlist.py", "My Shortlist", "❤️", "Explore"),
    ("page_post_property.py", "Post Property", "➕", "Sell or Rent Out"),
    ("page_emi_calculator.py", "EMI Calculator", "🧮", "Tools"),
    ("page_market_insights.py", "Market Insights", "📊", "Tools"),
]
REQUIRED = ["portal_data.py", "portal_ui.py", "properties.csv"] + [p[0] for p in PAGES]

missing = [name for name in REQUIRED if not (APP_DIR / name).is_file()]
if missing:
    st.error(
        "Some app files are missing from the repository, so the portal can't start.\n\n"
        + "\n".join(f"- `{name}`" for name in missing)
        + "\n\nUpload them to the same place as `app.py` (the top level of the repo), "
        "commit, and the app will restart by itself."
    )
    st.stop()

from portal_data import init_session  # noqa: E402  (imported after the file check)
from portal_ui import inject_css  # noqa: E402

init_session()
inject_css()

sections: dict[str, list] = {}
for file, title, icon, section in PAGES:
    sections.setdefault(section, []).append(
        st.Page(file, title=title, icon=icon, default=(file == "page_home.py"))
    )

page = st.navigation(sections)

with st.sidebar:
    st.caption(f"♥ {len(st.session_state.shortlist)} saved properties")

page.run()
