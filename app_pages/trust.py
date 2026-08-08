import streamlit as st

from content import WARNING_CATEGORIES

st.title("Trust & safety")
st.write(
    "An adult platform in the EU carries obligations that shape the architecture "
    "rather than sit on top of it. This page is the prototype's summary of those "
    "obligations and how the product answers them."
)

tab_age, tab_moderation, tab_filters, tab_compliance = st.tabs(
    ["Age assurance", "Moderation", "Viewer controls", "Compliance"]
)

with tab_age:
    st.subheader("Verify without holding the document", anchor=False)
    st.write(
        "Storing scans of identity documents creates a GDPR liability and a "
        "breach target. The platform therefore never holds one."
    )
    st.markdown(
        "- Verification runs through a third-party age-assurance provider or a "
        "zero-knowledge attestation\n"
        "- KinkTok receives a yes/no answer and an expiry, nothing else\n"
        "- Germany's regime is the strictest in the EU and is the design target\n"
        "- Re-verification is time-bounded, not permanent"
    )
    st.warning(
        "Age assurance must be genuinely effective *and* privacy-preserving. "
        "A design that satisfies only one of those fails.",
        icon=":material/gpp_maybe:",
    )

with tab_moderation:
    st.subheader("What gets reviewed, and by whom", anchor=False)
    layers = st.columns(3)
    with layers[0]:
        with st.container(border=True, height="stretch"):
            st.markdown("**:material/bolt: Automated**")
            st.caption(
                "Mandatory CSAM detection on every upload. Non-negotiable and "
                "architecture-shaping."
            )
    with layers[1]:
        with st.container(border=True, height="stretch"):
            st.markdown("**:material/person_search: Human review**")
            st.caption(
                "Documented performer consent, and documented consent "
                "specifically for scenes depicting restraint or impact."
            )
    with layers[2]:
        with st.container(border=True, height="stretch"):
            st.markdown("**:material/flag: Reports**")
            st.caption(
                "In-product reporting with a DSA-compliant escalation path and "
                "a decision the reporter can appeal."
            )
    st.caption(
        "Curriculum content passes an accuracy review as well as a policy "
        "review. Community content passes policy review only."
    )

with tab_filters:
    st.subheader("Filters belong to the viewer", anchor=False)
    st.write(
        "Content warnings are applied at upload and enforced at view time. The "
        "viewer decides what to hide — the platform does not decide for them."
    )
    st.write("**Categories in use**")
    row = st.container(horizontal=True)
    with row:
        for category in WARNING_CATEGORIES:
            st.badge(category, color="orange")

    active = st.session_state.hidden_warnings
    if active:
        st.success(
            "Currently hiding: " + ", ".join(active),
            icon=":material/filter_alt:",
        )
    else:
        st.caption(
            "Nothing hidden right now. Change this in the sidebar — it applies "
            "to the feed immediately."
        )

with tab_compliance:
    st.subheader("EU first, and why", anchor=False)
    st.write(
        "The EU is the lowest-friction first market relative to US §2257 "
        "record-keeping and a state-law patchwork. One regulatory framework, "
        "clearly written."
    )
    st.markdown(
        "- **GDPR** — data minimisation, right to erasure, no identity documents "
        "at rest\n"
        "- **DSA** — notice-and-action, transparency reporting, appealable "
        "moderation decisions\n"
        "- **Age assurance** — per-country rules, designed against the strictest\n"
        "- **Consent records** — documented performer consent, retained "
        "separately from profile data\n"
        "- **Hosting and CDN** — provider terms must permit legal adult content, "
        "which eliminates several defaults\n"
        "- **Payments** — adult-friendly processors only; relevant to "
        "architecture even though monetisation is out of v1"
    )
    st.error(
        "External dependency: a specialist lawyer must review age assurance, "
        "DSA compliance, and consent record-keeping before public launch. The "
        "build cannot resolve this on its own.",
        icon=":material/gavel:",
    )
