import streamlit as st

from content import FEED, PILLARS, TRACKS, TRACKS_BY_ID

REQUIRED_KEYS = {
    f"{t['id']}:{i}"
    for t in TRACKS
    if t["required"]
    for i in range(len(t["lessons"]))
}

st.title("Feed")

# --- Gate: teaching is the front door -------------------------------------
if not REQUIRED_KEYS.issubset(st.session_state.completed_lessons):
    remaining = len(REQUIRED_KEYS - st.session_state.completed_lessons)
    with st.container(border=True):
        st.subheader(":material/lock: Feed locked", anchor=False)
        st.write(
            f"{remaining} required lessons remain. The feed opens once the "
            "required curriculum is complete."
        )
        st.caption(
            "Explicit content out-competes tutorials for attention in any mixed "
            "ranking, so the curriculum is not optional and not skippable."
        )
        if st.button(
            "Go to the curriculum", type="primary", icon=":material/school:"
        ):
            st.switch_page("app_pages/learn.py")
    st.stop()

# --- Filters ---------------------------------------------------------------
pillar_choice = st.segmented_control(
    "Pillars",
    options=list(PILLARS),
    selection_mode="multi",
    default=list(PILLARS),
    label_visibility="collapsed",
)
selected_pillars = pillar_choice or list(PILLARS)

hidden = set(st.session_state.hidden_warnings)
visible = [
    item
    for item in FEED
    if item["pillar"] in selected_pillars and not (set(item["warnings"]) & hidden)
]

filtered_out = len(FEED) - len(visible)
if filtered_out:
    st.caption(f"{filtered_out} of {len(FEED)} posts hidden by your filters.")

if not visible:
    st.warning(
        "Every post is filtered out. Loosen the pillar selection or the content "
        "filters in the sidebar.",
        icon=":material/filter_alt_off:",
    )
    st.stop()

# Keep the cursor in range when filters shrink the list
st.session_state.feed_index = min(st.session_state.feed_index, len(visible) - 1)
index = st.session_state.feed_index
item = visible[index]

player, rail = st.columns([2, 1], gap="medium")

# --- The post ---------------------------------------------------------------
with player:
    with st.container(border=True):
        meta = st.container(horizontal=True, vertical_alignment="center")
        with meta:
            st.badge(
                item["pillar"],
                icon=PILLARS[item["pillar"]]["icon"],
                color=PILLARS[item["pillar"]]["color"],
            )
            st.badge(
                TRACKS_BY_ID[item["track"]]["title"],
                icon=TRACKS_BY_ID[item["track"]]["icon"],
                color="gray",
            )

        with st.container(
            border=True,
            height=300,
            horizontal_alignment="center",
            vertical_alignment="center",
        ):
            st.subheader(item["title"], anchor=False, text_alignment="center")
            st.caption(
                f":material/play_arrow: {item['duration']} · vertical video · "
                "placeholder frame",
                text_alignment="center",
            )

        if item["warnings"]:
            revealed_key = f"revealed_{item['id']}"
            st.warning(
                "Content warning: " + ", ".join(item["warnings"]),
                icon=":material/report:",
            )
            if not st.session_state.get(revealed_key):
                if st.button(
                    "Show this post", key=f"reveal_{item['id']}", icon=":material/visibility:"
                ):
                    st.session_state[revealed_key] = True
                    st.rerun()
            else:
                st.write(item["hook"])
        else:
            st.write(item["hook"])

        st.caption(f"{item['creator']} · post {index + 1} of {len(visible)}")

        actions = st.container(horizontal=True)
        with actions:
            liked = item["id"] in st.session_state.liked
            saved = item["id"] in st.session_state.saved
            if st.button(
                f"{item['likes'] + (1 if liked else 0):,}",
                key=f"like_{item['id']}",
                icon=":material/favorite:",
                type="primary" if liked else "secondary",
            ):
                st.session_state.liked.symmetric_difference_update({item["id"]})
                st.rerun()
            if st.button(
                f"{item['saves'] + (1 if saved else 0):,}",
                key=f"save_{item['id']}",
                icon=":material/bookmark:",
                type="primary" if saved else "secondary",
            ):
                st.session_state.saved.symmetric_difference_update({item["id"]})
                st.rerun()

    nav = st.container(horizontal=True, horizontal_alignment="distribute")
    with nav:
        if st.button(
            "Previous", icon=":material/keyboard_arrow_up:", disabled=index == 0
        ):
            st.session_state.feed_index -= 1
            st.rerun()
        if st.button(
            "Next",
            icon=":material/keyboard_arrow_down:",
            type="primary",
            disabled=index >= len(visible) - 1,
        ):
            st.session_state.feed_index += 1
            st.rerun()

# --- Up next ---------------------------------------------------------------
with rail:
    st.subheader("Up next", anchor=False)
    for i, other in enumerate(visible):
        if i == index:
            continue
        with st.container(border=True):
            st.markdown(f"**{other['title']}**")
            st.caption(
                f"{other['creator']} · {other['duration']} · {other['pillar']}"
            )
            if other["warnings"]:
                st.caption(":material/report: " + ", ".join(other["warnings"]))
            if st.button("Play", key=f"jump_{other['id']}", icon=":material/play_arrow:"):
                st.session_state.feed_index = i
                st.rerun()

    st.subheader("Saved", anchor=False)
    saved_items = [f for f in FEED if f["id"] in st.session_state.saved]
    if saved_items:
        for s in saved_items:
            st.caption(f":material/bookmark: {s['title']}")
    else:
        st.caption("Nothing saved yet.")
