import streamlit as st

from content import CREATORS, TRACKS_BY_ID

st.title("Educators")
st.write(
    "Curriculum is authored in-house and by vetted educators. The team sets the "
    "safety floor and controls accuracy; educators bring credibility and depth."
)

only_verified = st.toggle("Verified educators only", value=False)
people = [c for c in CREATORS if c["verified"] or not only_verified]

cols = st.columns(2, gap="medium")
for i, creator in enumerate(people):
    with cols[i % 2]:
        with st.container(border=True, height="stretch"):
            name_row = st.container(horizontal=True, vertical_alignment="center")
            with name_row:
                st.markdown(f"**{creator['name']}**")
                if creator["verified"]:
                    st.badge(
                        "Verified educator",
                        icon=":material/verified:",
                        color="green",
                    )
                else:
                    st.badge("Community", icon=":material/group:", color="gray")

            st.caption(f"{creator['handle']} · {creator['credential']}")
            st.write(creator["bio"])

            tag_row = st.container(horizontal=True)
            with tag_row:
                for track_id in creator["tracks"]:
                    track = TRACKS_BY_ID[track_id]
                    st.badge(track["title"], icon=track["icon"], color="blue")

            stats = st.columns(2)
            stats[0].metric("Lessons", creator["lessons"])
            stats[1].metric(
                "Returning viewers",
                creator["returning_viewers"],
                help="The v1 success metric — not signups, not uploads.",
            )

st.header("How vetting works", anchor=False)
steps = st.columns(3)
with steps[0]:
    with st.container(border=True, height="stretch"):
        st.markdown("**:material/description: 1 — Application**")
        st.caption(
            "Teaching history, credentials where they exist, and two sample "
            "lessons reviewed against the safety floor."
        )
with steps[1]:
    with st.container(border=True, height="stretch"):
        st.markdown("**:material/fact_check: 2 — Review**")
        st.caption(
            "In-house review for factual accuracy on anatomy, risk, and consent. "
            "Disputed claims go back with sources requested."
        )
with steps[2]:
    with st.container(border=True, height="stretch"):
        st.markdown("**:material/verified: 3 — Badge**")
        st.caption(
            "The verified badge applies to curriculum content only. Community "
            "posts from the same account stay unbadged."
        )

st.caption(
    "A verified badge is a claim about review, not about the person. Community "
    "contributors are moderated but not vetted, and the interface says so on "
    "every post."
)
