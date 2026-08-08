"""Seed content for the KinkTok prototype.

Everything here is placeholder data for demonstration purposes. No real users,
no real creators, no media files — the prototype ships with text only.
"""

# Content pillars and their share of the feed (PROJECT.md §5)
PILLARS = {
    "Educational": {
        "share": 60,
        "icon": ":material/school:",
        "color": "blue",
        "blurb": "Tutorials, guides, safety, role-play",
    },
    "Community": {
        "share": 30,
        "icon": ":material/groups:",
        "color": "violet",
        "blurb": "User experiences, discussions, Q&A",
    },
    "Entertainment": {
        "share": 10,
        "icon": ":material/theater_comedy:",
        "color": "orange",
        "blurb": "Creative expression",
    },
}

# The six curriculum tracks from PROJECT.md §4, Phase 1
TRACKS = [
    {
        "id": "safety",
        "title": "Safety & consent",
        "icon": ":material/health_and_safety:",
        "summary": "The frameworks everything else rests on: SSC, RACK, PRICK, "
        "safewords, and how to stop a scene.",
        "required": True,
        "lessons": [
            {
                "title": "SSC, RACK, PRICK — three consent frameworks",
                "minutes": 6,
                "body": "**SSC** (Safe, Sane, Consensual) is the oldest shorthand — it asks "
                "whether an activity is physically safe, whether both people are in a "
                "clear headspace, and whether everyone actively agreed.\n\n"
                "**RACK** (Risk-Aware Consensual Kink) replaces *safe* with *risk-aware*, "
                "because almost nothing is literally safe. What matters is that both people "
                "understand the specific risks and choose them.\n\n"
                "**PRICK** (Personal Responsibility, Informed, Consensual Kink) adds that each "
                "person owns their own limits and their own homework. Nobody outsources their "
                "safety to their partner.",
                "takeaway": "Pick the framework your partner also uses, and say which one out loud "
                "during negotiation.",
            },
            {
                "title": "Safewords that actually work",
                "minutes": 5,
                "body": "The traffic-light system is standard because it is hard to misuse: "
                "**green** means keep going, **yellow** means slow down or check in, "
                "**red** means full stop, right now, no discussion.\n\n"
                "Pick a non-verbal signal too. Gags, headspace, and adrenaline all take speech "
                "away. Two common ones: holding an object that gets dropped, or three sharp taps "
                "on your partner's body.\n\n"
                "A safeword only works if calling it is *never* punished, sulked about, or "
                "renegotiated afterwards.",
                "takeaway": "Agree on a verbal safeword AND a non-verbal one before the first scene.",
            },
            {
                "title": "Consent is ongoing, not a one-time signature",
                "minutes": 7,
                "body": "Consent given on Tuesday does not cover Saturday. Consent to one activity "
                "does not extend to the activity next to it. Consent while sober is not consent "
                "while drunk.\n\n"
                "Build check-ins into the scene itself so stopping does not require breaking the "
                "mood: a squeeze of the hand, a scale of one to ten, a quiet 'colour?'.\n\n"
                "Withdrawal of consent mid-scene is normal and expected. Plan for it the way you "
                "plan for anything else.",
                "takeaway": "Schedule at least one deliberate check-in in every scene longer than "
                "fifteen minutes.",
            },
        ],
    },
    {
        "id": "roles",
        "title": "Roles & dynamics",
        "icon": ":material/swap_horiz:",
        "summary": "Dominant, submissive, switch, top, bottom — what the words mean "
        "and how power exchange is structured.",
        "required": True,
        "lessons": [
            {
                "title": "Top and bottom vs. Dominant and submissive",
                "minutes": 5,
                "body": "**Top** and **bottom** describe who is doing an action and who is "
                "receiving it in a given moment. They are physical roles.\n\n"
                "**Dominant** and **submissive** describe where authority sits. They are "
                "psychological roles.\n\n"
                "The two axes are independent. A bottom can direct the entire scene; a Dominant "
                "can be the one being touched. Confusing the pair is the single most common "
                "beginner mistake.",
                "takeaway": "Say which axis you mean. 'I bottom, but I'm not submissive' is a "
                "complete and coherent sentence.",
            },
            {
                "title": "Switches, and why the label is not indecision",
                "minutes": 4,
                "body": "A **switch** moves between roles — by partner, by mood, by scene. It is "
                "a stable identity, not a phase or a failure to choose.\n\n"
                "Switching well takes more negotiation, not less: you are agreeing on which role "
                "each person holds *this time*, and how you signal a handover.",
                "takeaway": "If either partner switches, name the roles for the specific scene "
                "during negotiation.",
            },
            {
                "title": "Scene, relationship, and 24/7 dynamics",
                "minutes": 6,
                "body": "Power exchange comes in scopes. **Scene-only** starts and ends with the "
                "scene. **Relationship** dynamics carry agreed rules into daily life in a bounded "
                "way. **24/7** or total power exchange is continuous.\n\n"
                "Wider scope means more that can go wrong and more that has to be explicit — "
                "including how the dynamic pauses for illness, work, family, and crisis.\n\n"
                "Beginners should start scene-only. Scope can always expand later; unwinding a "
                "dynamic that expanded too fast is much harder.",
                "takeaway": "Write down how your dynamic pauses before you write down how it works.",
            },
        ],
    },
    {
        "id": "communication",
        "title": "Communication & negotiation",
        "icon": ":material/forum:",
        "summary": "Limits, checklists, and the conversation that happens before "
        "anything else happens.",
        "required": True,
        "lessons": [
            {
                "title": "Hard limits, soft limits, and the grey zone",
                "minutes": 6,
                "body": "A **hard limit** is a no that does not move. It needs no justification and "
                "is not a negotiating position.\n\n"
                "A **soft limit** is a maybe — something conditional on mood, trust, partner, or "
                "preparation. Soft limits are where most negotiation actually happens.\n\n"
                "Pushing on a hard limit is a consent violation, full stop. Pushing on a soft "
                "limit without asking first is also a violation, just a less obvious one.",
                "takeaway": "Both partners list hard limits before either lists desires.",
            },
            {
                "title": "Running a negotiation conversation",
                "minutes": 8,
                "body": "A workable structure, in order:\n\n"
                "1. **Health and context** — injuries, medication, mental-health factors, anything "
                "physically load-bearing.\n"
                "2. **Hard limits**, both directions.\n"
                "3. **Wants**, ranked, not exhaustive.\n"
                "4. **Risk** — what specifically could go wrong with the activities on the table.\n"
                "5. **Signals** — safewords, check-ins, non-verbal fallbacks.\n"
                "6. **Aftercare** — what each person needs afterwards.\n"
                "7. **Debrief** — when you will talk about how it went.\n\n"
                "Have this conversation clothed, sober, and not immediately before the scene.",
                "takeaway": "Negotiate on a different day than you play, at least the first time.",
            },
            {
                "title": "Yes/no/maybe checklists",
                "minutes": 4,
                "body": "A checklist turns a vague conversation into a specific one. You each fill "
                "one out separately, then compare — which removes the pressure to answer in front "
                "of someone you want to impress.\n\n"
                "The useful part is not the overlap. It is the mismatches, and the reasons behind "
                "them.",
                "takeaway": "Fill it out alone, compare together, revisit every few months.",
            },
        ],
    },
    {
        "id": "aftercare",
        "title": "Aftercare & emotional safety",
        "icon": ":material/favorite:",
        "summary": "Drop, decompression, and what both partners need once the "
        "scene ends.",
        "required": True,
        "lessons": [
            {
                "title": "What aftercare is for",
                "minutes": 5,
                "body": "Intense scenes flood the body with adrenaline, endorphins, and oxytocin. "
                "When those drain away, mood can crash — this is **drop**, and it can arrive "
                "hours or days later.\n\n"
                "Aftercare is the deliberate landing: water, warmth, food, quiet, physical "
                "contact or deliberate space, and reassurance that the dynamic has ended and the "
                "relationship has not.\n\n"
                "Aftercare needs are individual. Some people want to be held; some need to be "
                "left completely alone. Neither is wrong.",
                "takeaway": "Ask what your partner needs afterwards *before* they need it.",
            },
            {
                "title": "Top drop is real",
                "minutes": 4,
                "body": "The person who ran the scene can crash too — often harder, and usually "
                "with guilt attached, because the culture around it talks far less about it.\n\n"
                "Tops need aftercare. If the structure of your dynamic makes that awkward to ask "
                "for, that is a flaw in the structure.",
                "takeaway": "Build aftercare for both people into the plan, not just for the bottom.",
            },
            {
                "title": "Debriefing without blame",
                "minutes": 5,
                "body": "Debrief a day or two later, once both people are level. Three questions "
                "cover most of it: what worked, what you would change, what you would not repeat.\n\n"
                "Keep it descriptive rather than evaluative. 'The blindfold made me lose track of "
                "where you were' is usable. 'You were bad at it' is not.",
                "takeaway": "Debrief on a delay, not in the afterglow and not in the drop.",
            },
        ],
    },
    {
        "id": "tools",
        "title": "Tools & equipment",
        "icon": ":material/build:",
        "summary": "Rope, restraints, and impact toys — materials, anatomy, and "
        "the failure modes that send people to hospital.",
        "required": False,
        "lessons": [
            {
                "title": "Restraint safety and circulation",
                "minutes": 7,
                "body": "Anything that binds can cut off circulation or compress a nerve. Nerve "
                "damage is the most common serious rope injury and it can happen in minutes, "
                "without pain as a warning.\n\n"
                "Check regularly: colour, temperature, and the bottom's ability to move fingers "
                "and toes on request. Numbness, tingling, or loss of grip strength means release "
                "**now**, not at the end of the scene.\n\n"
                "Keep safety shears within arm's reach of every tie, every time. Not in a drawer.",
                "takeaway": "Shears within reach, circulation checks every few minutes, numbness "
                "means immediate release.",
            },
            {
                "title": "Impact play and body mapping",
                "minutes": 8,
                "body": "The body divides into areas that tolerate impact and areas that do not.\n\n"
                "**Generally safe:** buttocks, upper back across the shoulder blades, thighs.\n\n"
                "**Avoid:** the kidneys (lower back, below the ribs), the spine, the tailbone, "
                "joints, the neck, and the head.\n\n"
                "Warm up gradually — light and fast before heavy and slow. Skipping the warm-up "
                "is what turns a bruise into an injury.",
                "takeaway": "Learn the kidney line before you pick up an implement.",
            },
            {
                "title": "Materials, cleaning, and cross-contamination",
                "minutes": 5,
                "body": "Porous materials — natural rope, leather, untreated wood, jelly toys — "
                "cannot be fully sterilised. Assign them to one person or accept the risk "
                "knowingly.\n\n"
                "Non-porous silicone, glass, and steel can be properly cleaned and shared. Anything "
                "that breaks skin is single-person, no exceptions.\n\n"
                "Store dry. Damp rope and leather grow things.",
                "takeaway": "Porous gear is personal gear. Non-porous gear can be shared if it is "
                "properly cleaned.",
            },
        ],
    },
    {
        "id": "roleplay",
        "title": "Role-play scenarios",
        "icon": ":material/masks:",
        "summary": "Building a scene: premise, arc, characters, and how to exit "
        "cleanly.",
        "required": False,
        "lessons": [
            {
                "title": "Structure of a scene",
                "minutes": 6,
                "body": "Scenes have an arc: **setup**, **escalation**, **peak**, **descent**, "
                "**aftercare**. Beginners tend to plan the peak and forget everything around it.\n\n"
                "The descent matters as much as the climb. Dropping straight from peak intensity "
                "to lights-on-scene-over is the fastest route to a bad drop.",
                "takeaway": "Plan the descent with the same care as the peak.",
            },
            {
                "title": "Character, premise, and staying in role",
                "minutes": 6,
                "body": "A premise gives the scene somewhere to go: an interrogation, an "
                "inspection, a lesson. Agree beforehand on who each person is, what they want, and "
                "how far the fiction extends.\n\n"
                "Agree on how to step *out* of role without ending the scene — a gesture, a change "
                "in tone of voice, using each other's real names. Distinguish this from your "
                "safeword, which ends things entirely.",
                "takeaway": "Have a way to break character that is not your safeword.",
            },
            {
                "title": "Consensual non-consent, carefully",
                "minutes": 7,
                "body": "CNC scenes play with resistance and refusal inside a frame that both "
                "people agreed to in advance. The fiction is that consent is absent; the reality is "
                "that consent is unusually explicit.\n\n"
                "Because 'no' and 'stop' are inside the fiction, the safeword has to be something "
                "outside it — and the non-verbal fallback becomes essential rather than optional.\n\n"
                "This is advanced material. It requires established trust, a rehearsed stop signal, "
                "and a debrief that is scheduled, not optional.",
                "takeaway": "CNC needs a safeword the fiction cannot swallow, and a scheduled debrief.",
            },
        ],
    },
]

# Verified educators — placeholder profiles
CREATORS = [
    {
        "handle": "@ropeworks",
        "name": "Rope Works Collective",
        "verified": True,
        "credential": "Certified rigging instructor · 9 years teaching",
        "tracks": ["tools", "safety"],
        "bio": "Rope safety, anatomy, and tension mechanics. Nerve damage is the "
        "topic we will not stop talking about.",
        "lessons": 34,
        "returning_viewers": "71%",
    },
    {
        "handle": "@consentlab",
        "name": "Consent Lab",
        "verified": True,
        "credential": "Sex educators, MSc Psychology · peer-reviewed curriculum",
        "tracks": ["safety", "communication"],
        "bio": "Negotiation scripts, checklists, and the research behind them. "
        "We cite our sources.",
        "lessons": 41,
        "returning_viewers": "68%",
    },
    {
        "handle": "@aftercare.eu",
        "name": "Aftercare EU",
        "verified": True,
        "credential": "Trauma-informed practitioner · community moderator",
        "tracks": ["aftercare"],
        "bio": "Drop, decompression, and the part of the scene nobody films. "
        "Top drop included.",
        "lessons": 22,
        "returning_viewers": "74%",
    },
    {
        "handle": "@switchtheory",
        "name": "Switch Theory",
        "verified": True,
        "credential": "Community educator · 6 years workshops",
        "tracks": ["roles", "roleplay"],
        "bio": "Role vocabulary, power exchange structures, and scene design for "
        "people who move between roles.",
        "lessons": 28,
        "returning_viewers": "63%",
    },
    {
        "handle": "@firstscene",
        "name": "First Scene",
        "verified": False,
        "credential": "Community contributor",
        "tracks": ["roleplay", "communication"],
        "bio": "Beginner diaries and honest post-mortems. Community pillar, not "
        "curriculum — moderated, not vetted.",
        "lessons": 17,
        "returning_viewers": "49%",
    },
]

# Feed items — pillar mix approximates the 60/30/10 split
FEED = [
    {
        "id": 1,
        "title": "The kidney line, in thirty seconds",
        "creator": "@ropeworks",
        "pillar": "Educational",
        "track": "tools",
        "duration": "0:31",
        "warnings": ["Impact play"],
        "hook": "Below the ribs, above the hips — that band is where your kidneys "
        "sit, and it is the most commonly hit unsafe target in impact play.",
        "likes": 12400,
        "saves": 3180,
    },
    {
        "id": 2,
        "title": "Green, yellow, red — and the tap that replaces them",
        "creator": "@consentlab",
        "pillar": "Educational",
        "track": "safety",
        "duration": "0:47",
        "warnings": [],
        "hook": "A safeword you cannot say is not a safeword. Here is the "
        "non-verbal fallback, and when to drill it.",
        "likes": 28900,
        "saves": 9640,
    },
    {
        "id": 3,
        "title": "I bottom. I am not submissive.",
        "creator": "@switchtheory",
        "pillar": "Educational",
        "track": "roles",
        "duration": "0:52",
        "warnings": [],
        "hook": "Two axes, not one. Who does the thing, and who holds the "
        "authority — they come apart more often than people expect.",
        "likes": 19200,
        "saves": 5410,
    },
    {
        "id": 4,
        "title": "My first negotiation went badly. Here is the transcript.",
        "creator": "@firstscene",
        "pillar": "Community",
        "track": "communication",
        "duration": "1:24",
        "warnings": ["Discussion of consent violation"],
        "hook": "I said yes to things I had not thought about because I did not "
        "want to seem inexperienced. Here is what I would say now.",
        "likes": 41300,
        "saves": 14900,
    },
    {
        "id": 5,
        "title": "Top drop, and why nobody warned you",
        "creator": "@aftercare.eu",
        "pillar": "Educational",
        "track": "aftercare",
        "duration": "1:08",
        "warnings": ["Mental health"],
        "hook": "The person who ran the scene crashes too. Usually with guilt "
        "attached. Usually alone.",
        "likes": 33700,
        "saves": 16200,
    },
    {
        "id": 6,
        "title": "Circulation check: colour, temperature, grip",
        "creator": "@ropeworks",
        "pillar": "Educational",
        "track": "tools",
        "duration": "0:39",
        "warnings": ["Restraint"],
        "hook": "Three things, every few minutes. Numbness means release now — "
        "not at the end of the scene.",
        "likes": 22100,
        "saves": 8730,
    },
    {
        "id": 7,
        "title": "Q&A: how do you pause a 24/7 dynamic for a family funeral?",
        "creator": "@switchtheory",
        "pillar": "Community",
        "track": "roles",
        "duration": "1:47",
        "warnings": [],
        "hook": "Community question. The answer is that you write the pause "
        "clause before you need it.",
        "likes": 15800,
        "saves": 6100,
    },
    {
        "id": 8,
        "title": "Breaking character without breaking the scene",
        "creator": "@switchtheory",
        "pillar": "Educational",
        "track": "roleplay",
        "duration": "0:58",
        "warnings": ["Role-play"],
        "hook": "Your safeword ends everything. You also need something smaller — "
        "a gesture that steps out of the fiction and back in.",
        "likes": 17600,
        "saves": 7200,
    },
    {
        "id": 9,
        "title": "Rope, dried badly, three months later",
        "creator": "@ropeworks",
        "pillar": "Entertainment",
        "track": "tools",
        "duration": "0:22",
        "warnings": [],
        "hook": "A short, unglamorous look at what damp storage does to natural "
        "fibre. Store it dry.",
        "likes": 9400,
        "saves": 1850,
    },
    {
        "id": 10,
        "title": "Reading a yes/no/maybe list with someone new",
        "creator": "@consentlab",
        "pillar": "Community",
        "track": "communication",
        "duration": "1:33",
        "warnings": [],
        "hook": "The overlap is not the interesting part. The mismatches are — "
        "and so are the reasons behind them.",
        "likes": 24500,
        "saves": 11300,
    },
]

# Content-warning categories users can filter on
WARNING_CATEGORIES = [
    "Impact play",
    "Restraint",
    "Role-play",
    "Mental health",
    "Discussion of consent violation",
]

TRACKS_BY_ID = {t["id"]: t for t in TRACKS}
CREATORS_BY_HANDLE = {c["handle"]: c for c in CREATORS}
