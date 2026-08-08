import streamlit as st

from content import PILLARS, TRACKS

st.title("Learn kink safely.")
st.subheader("Share confidently. Connect authentically.", anchor=False)
st.write(
    "KinkTok is a BDSM education and community platform built for the content "
    "mainstream social media shadowbans. People who arrive not knowing what "
    "they're doing come away knowing how to do it safely — and come back for more."
)

st.header("Why this exists", anchor=False)
left, right = st.columns(2)
with left:
    with st.container(border=True, height="stretch"):
        st.subheader(":material/block: Mainstream platforms", anchor=False)
        st.markdown(
            "- Shadowban or remove BDSM content\n"
            "- No rigour in age verification\n"
            "- Education tangled up with porn, unstructured\n"
            "- Creators demonetised without warning\n"
            "- Nothing safe for a beginner to land on"
        )
with right:
    with st.container(border=True, height="stretch"):
        st.subheader(":material/check_circle: KinkTok", anchor=False)
        st.markdown(
            "- Built for BDSM content from the ground up\n"
            "- Privacy-preserving 18+ age assurance\n"
            "- Structured curriculum, then community\n"
            "- Kink-friendly monetisation, deferred past v1\n"
            "- Onboarding designed for newcomers"
        )

st.header("Teaching is the front door", anchor=False)
st.write(
    "Explicit content out-competes tutorials for attention in any mixed ranking. "
    "So the curriculum comes first and the feed unlocks behind it — the strongest "
    "protection available for the educational mission."
)

steps = st.columns(3)
with steps[0]:
    with st.container(border=True, height="stretch"):
        st.subheader(":material/verified_user: 1 — Verify", anchor=False)
        st.write(
            "Third-party 18+ attestation. The platform receives a yes/no answer "
            "and never holds the underlying document."
        )
with steps[1]:
    with st.container(border=True, height="stretch"):
        st.subheader(":material/school: 2 — Learn", anchor=False)
        st.write(
            "Four required tracks: safety and consent, roles and dynamics, "
            "communication, aftercare. Two optional tracks on top."
        )
with steps[2]:
    with st.container(border=True, height="stretch"):
        st.subheader(":material/play_circle: 3 — Unlock the feed", anchor=False)
        st.write(
            "The vertical feed opens once the required curriculum is complete. "
            "Filters stay under the viewer's control."
        )

st.header("What fills the feed", anchor=False)
pillar_cols = st.columns(len(PILLARS))
for col, (name, meta) in zip(pillar_cols, PILLARS.items()):
    with col:
        with st.container(border=True, height="stretch"):
            st.metric(f"{meta['icon']} {name}", f"{meta['share']}%")
            st.caption(meta["blurb"])

st.header("Curriculum at a glance", anchor=False)
track_cols = st.columns(3)
for i, track in enumerate(TRACKS):
    with track_cols[i % 3]:
        with st.container(border=True, height="stretch"):
            st.markdown(f"**{track['icon']} {track['title']}**")
            if track["required"]:
                st.badge("Required", color="blue")
            else:
                st.badge("Optional", color="gray")
            st.caption(track["summary"])
            st.caption(f"{len(track['lessons'])} lessons")

st.header("Scope of v1", anchor=False)
scope_left, scope_right = st.columns(2)
with scope_left:
    with st.container(border=True, height="stretch"):
        st.markdown("**In scope**")
        st.markdown(
            "- Curriculum authored in-house and by vetted educators\n"
            "- Open user-generated content alongside teaching\n"
            "- Fully explicit content permitted\n"
            "- Web-first PWA — no native apps\n"
            "- EU as first market"
        )
with scope_right:
    with st.container(border=True, height="stretch"):
        st.markdown("**Deliberately out of scope**")
        st.markdown(
            "- Monetisation — revenue before retention optimises the wrong end "
            "of the funnel\n"
            "- Native iOS and Android — store policy leaves no route for "
            "explicit content\n"
            "- Any age-assurance design that stores identity documents"
        )

st.caption(
    "Success is measured by returning viewers — not signups, not uploads. "
    "Retention is the only signal that the feed is genuinely good rather than "
    "merely novel."
)
