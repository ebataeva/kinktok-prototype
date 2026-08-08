import streamlit as st

from content import TRACKS

REQUIRED_KEYS = {
    f"{t['id']}:{i}"
    for t in TRACKS
    if t["required"]
    for i in range(len(t["lessons"]))
}


def sync_lesson(lesson_key: str, widget_key: str) -> None:
    """Keep the completed-lesson set in step with the checkbox."""
    if st.session_state[widget_key]:
        st.session_state.completed_lessons.add(lesson_key)
    else:
        st.session_state.completed_lessons.discard(lesson_key)


def track_progress(track: dict) -> tuple[int, int]:
    keys = {f"{track['id']}:{i}" for i in range(len(track["lessons"]))}
    return len(keys & st.session_state.completed_lessons), len(keys)


st.title("Curriculum")
st.write(
    "Four required tracks stand between a new account and the feed. Two optional "
    "tracks go deeper on equipment and scene construction."
)

done = len(REQUIRED_KEYS & st.session_state.completed_lessons)
total = len(REQUIRED_KEYS)

with st.container(border=True):
    if done == total:
        st.success(
            "Required curriculum complete — the feed is unlocked.",
            icon=":material/lock_open:",
        )
    else:
        st.progress(
            done / total,
            text=f"Required curriculum — {done} of {total} lessons complete",
        )
        st.caption(
            f"{total - done} lessons left before the feed unlocks. "
            "Optional tracks do not count towards this."
        )

for track in TRACKS:
    t_done, t_total = track_progress(track)
    label = f"{track['title']} — {t_done}/{t_total}"

    with st.expander(label, icon=track["icon"], expanded=track["required"]):
        header = st.container(horizontal=True, vertical_alignment="center")
        with header:
            if track["required"]:
                st.badge("Required", color="blue")
            else:
                st.badge("Optional", color="gray")
            if t_done == t_total:
                st.badge("Complete", icon=":material/check:", color="green")

        st.caption(track["summary"])

        if t_done < t_total and st.button(
            "Mark track complete",
            key=f"complete_{track['id']}",
            icon=":material/done_all:",
        ):
            for i in range(t_total):
                st.session_state[f"lesson_{track['id']}_{i}"] = True
                st.session_state.completed_lessons.add(f"{track['id']}:{i}")
            st.rerun()

        for i, lesson in enumerate(track["lessons"]):
            lesson_key = f"{track['id']}:{i}"
            widget_key = f"lesson_{track['id']}_{i}"

            with st.container(border=True):
                st.markdown(f"**{lesson['title']}**")
                st.caption(f":material/schedule: {lesson['minutes']} min read")
                st.markdown(lesson["body"])
                st.info(lesson["takeaway"], icon=":material/lightbulb:")
                st.checkbox(
                    "Mark as complete",
                    key=widget_key,
                    on_change=sync_lesson,
                    args=(lesson_key, widget_key),
                )
