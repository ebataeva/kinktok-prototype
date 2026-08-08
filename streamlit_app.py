"""KinkTok — clickable prototype.

Entry point: sets up shared session state, gates the app behind 18+ age
assurance, and wires navigation. Teaching is the front door: the feed stays
locked until the required curriculum tracks are complete (PROJECT.md key
decisions).
"""

import streamlit as st

from content import TRACKS, WARNING_CATEGORIES

st.set_page_config(
    page_title="KinkTok — learn kink safely",
    page_icon=":material/school:",
    layout="wide",
)

REQUIRED_TRACKS = [t for t in TRACKS if t["required"]]
REQUIRED_LESSON_KEYS = {
    f"{t['id']}:{i}" for t in REQUIRED_TRACKS for i in range(len(t["lessons"]))
}

# --- Shared state, initialised once ---------------------------------------
DEFAULTS = {
    "age_verified": False,
    "completed_lessons": set(),
    "hidden_warnings": [],
    "liked": set(),
    "saved": set(),
    "feed_index": 0,
}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


def onboarding_complete() -> bool:
    """Feed unlocks only once every required track is finished."""
    return REQUIRED_LESSON_KEYS.issubset(st.session_state.completed_lessons)


def onboarding_progress() -> tuple[int, int]:
    done = len(REQUIRED_LESSON_KEYS & st.session_state.completed_lessons)
    return done, len(REQUIRED_LESSON_KEYS)


# --- Age gate --------------------------------------------------------------
if not st.session_state.age_verified:
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.title("KinkTok")
        st.caption("Learn kink safely. Share confidently. Connect authentically.")

        with st.container(border=True):
            st.subheader("Age assurance", anchor=False)
            st.write(
                "This platform is for adults only. Access requires a verified 18+ "
                "attestation."
            )
            st.write(
                "Verification runs through a third-party age-assurance provider. "
                "KinkTok receives a yes/no attestation and never sees or stores "
                "your identity document."
            )
            st.info(
                "Prototype — the button below simulates a returned attestation. "
                "Nothing is collected, transmitted, or stored.",
                icon=":material/science:",
            )
            if st.button(
                "Continue with simulated 18+ attestation",
                type="primary",
                icon=":material/verified_user:",
                width="stretch",
            ):
                st.session_state.age_verified = True
                st.rerun()
            st.caption(
                "EU first market · GDPR-grade data handling · DSA reporting "
                "obligations · Germany's age-assurance regime as the design target"
            )
    st.stop()

# --- Navigation ------------------------------------------------------------
pages = [
    st.Page("app_pages/home.py", title="Home", icon=":material/home:"),
    st.Page("app_pages/learn.py", title="Learn", icon=":material/school:"),
    st.Page("app_pages/feed.py", title="Feed", icon=":material/play_circle:"),
    st.Page("app_pages/creators.py", title="Educators", icon=":material/badge:"),
    st.Page("app_pages/trust.py", title="Trust & safety", icon=":material/shield:"),
]

page = st.navigation(pages, position="top")

# --- Sidebar: account state and global filters -----------------------------
with st.sidebar:
    st.subheader("KinkTok", anchor=False)
    st.badge("18+ verified", icon=":material/verified_user:", color="green")

    done, total = onboarding_progress()
    st.write("**Onboarding**")
    st.progress(done / total, text=f"{done} of {total} required lessons")
    if onboarding_complete():
        st.badge("Feed unlocked", icon=":material/lock_open:", color="green")
    else:
        st.badge("Feed locked", icon=":material/lock:", color="orange")

    st.write("**Content filters**")
    st.multiselect(
        "Hide content tagged",
        options=WARNING_CATEGORIES,
        key="hidden_warnings",
        placeholder="Nothing hidden",
        help="User-controlled. Filters apply to the feed immediately.",
    )

    st.caption("Prototype v0.1 · seed content · no real accounts")

page.run()
