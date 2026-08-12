"""
Homework Hint Coach
A Streamlit app that helps students work through math & STEM homework
using progressive hints instead of handing over complete solutions.
"""

import streamlit as st
from coach_engine import get_coach_response, check_ollama_available

# --------------------------------------------------------------------------
# Page setup
# --------------------------------------------------------------------------

st.set_page_config(
    page_title="Homework Hint Coach",
    layout="centered",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #FFFFFF;
        --bg-subtle: #F7F8F5;
        --surface-tint: #EAF3EE;
        --surface-tint-border: #D7E8DD;
        --border: #E4E6E1;
        --border-strong: #D3D6CD;
        --text-primary: #1A1F1C;
        --text-secondary: #5B625C;
        --text-muted: #9CA3A0;
        --accent: #1F5D42;
        --accent-hover: #17452F;
        --accent-soft: #EAF3EE;
    }

    #MainMenu, footer, header {visibility: hidden;}

    html, body, [class*="css"] {
        font-family: 'Manrope', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background: var(--bg);
    }

    .block-container {
        max-width: 720px;
        padding-top: 2.5rem;
    }

    /* ---------- Header ---------- */
    .eyebrow {
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--accent);
        margin-bottom: 10px;
    }
    .page-title {
        font-size: 36px;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: var(--text-primary);
        margin: 0 0 10px 0;
        line-height: 1.15;
    }
    .page-subtitle {
        font-size: 16px;
        font-weight: 400;
        color: var(--text-secondary);
        line-height: 1.55;
        margin: 0 0 8px 0;
        max-width: 520px;
    }
    .header-divider {
        border: none;
        border-top: 1px solid var(--border);
        margin: 28px 0 32px 0;
    }

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] {
        background: var(--bg-subtle);
        border-right: 1px solid var(--border);
    }
    .brand-row {
        display: flex;
        align-items: center;
        gap: 9px;
        margin-bottom: 10px;
    }
    .brand-mark {
        width: 11px;
        height: 11px;
        border-radius: 3px;
        background: var(--accent);
        flex-shrink: 0;
    }
    .brand-name {
        font-size: 15px;
        font-weight: 700;
        color: var(--text-primary);
        letter-spacing: -0.01em;
    }
    .brand-desc {
        font-size: 13px;
        color: var(--text-secondary);
        line-height: 1.55;
        margin-bottom: 22px;
    }
    .sidebar-heading {
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        color: var(--text-muted);
        margin-bottom: 14px;
    }
    .step-row {
        display: flex;
        gap: 10px;
        margin-bottom: 12px;
        align-items: flex-start;
    }
    .step-num {
        font-size: 12px;
        font-weight: 700;
        color: var(--accent);
        min-width: 14px;
    }
    .step-text {
        font-size: 13px;
        color: var(--text-secondary);
        line-height: 1.5;
    }
    .stat-label {
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: var(--text-muted);
    }
    .stat-value {
        font-size: 24px;
        font-weight: 700;
        color: var(--text-primary);
        margin-top: 2px;
    }

    /* ---------- Problem card ---------- */
    .problem-card {
        background: var(--surface-tint);
        border: 1px solid var(--surface-tint-border);
        border-radius: 16px;
        padding: 20px 24px;
        margin-bottom: 32px;
    }
    .problem-card .label {
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        color: var(--accent);
        margin-bottom: 8px;
    }
    .problem-card .text {
        font-size: 16px;
        font-weight: 500;
        color: var(--text-primary);
        line-height: 1.6;
    }

    /* ---------- Section titles ---------- */
    .section-title {
        font-size: 20px;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 14px;
        letter-spacing: -0.01em;
    }

    /* ---------- Chat turns ---------- */
    .turn {
        display: flex;
        flex-direction: column;
        margin-bottom: 26px;
    }
    .turn.student { align-items: flex-end; }
    .turn.coach { align-items: flex-start; }

    .turn-label {
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 7px;
    }
    .turn.student .turn-label { color: var(--text-muted); }
    .turn.coach .turn-label { color: var(--accent); }

    .turn-bubble {
        font-size: 15.5px;
        line-height: 1.65;
        color: var(--text-primary);
        max-width: 620px;
    }
    .turn.student .turn-bubble {
        background: var(--bg-subtle);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 12px 18px;
    }
    .turn.coach .turn-bubble {
        border-left: 3px solid var(--accent);
        padding-left: 16px;
    }

    /* ---------- Inputs ---------- */
    .stTextArea textarea {
        border-radius: 12px !important;
        border: 1px solid var(--border-strong) !important;
        font-family: 'Manrope', sans-serif !important;
        font-size: 15px !important;
        color: var(--text-primary) !important;
        background: var(--bg) !important;
        transition: border-color 180ms ease, box-shadow 180ms ease;
    }
    .stTextArea textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 3px var(--accent-soft) !important;
    }

    [data-testid="stChatInput"] textarea {
        font-family: 'Manrope', sans-serif !important;
        font-size: 15px !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatInput"] {
        border-color: var(--border-strong) !important;
    }

    /* ---------- Buttons ---------- */
    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        font-family: 'Manrope', sans-serif;
        transition: background 180ms ease, border-color 180ms ease, color 180ms ease;
        padding: 0.5rem 1.15rem;
    }
    button[kind="primary"] {
        background: var(--accent);
        border: 1px solid var(--accent);
    }
    button[kind="primary"]:hover {
        background: var(--accent-hover);
        border-color: var(--accent-hover);
    }
    button[kind="secondary"] {
        background: transparent;
        border: 1px solid var(--border-strong);
        color: var(--text-primary);
    }
    button[kind="secondary"]:hover {
        border-color: var(--accent);
        color: var(--accent);
    }

    /* ---------- Misc ---------- */
    .stDivider, hr { border-color: var(--border) !important; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------------------------------------------------------------------
# Session state
# --------------------------------------------------------------------------

if "problem" not in st.session_state:
    st.session_state.problem = None
if "history" not in st.session_state:
    st.session_state.history = []  # model-facing conversation
if "attempts" not in st.session_state:
    st.session_state.attempts = 0


def start_new_problem():
    st.session_state.problem = None
    st.session_state.history = []
    st.session_state.attempts = 0


# --------------------------------------------------------------------------
# Sidebar
# --------------------------------------------------------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="brand-row">
            <div class="brand-mark"></div>
            <div class="brand-name">Homework Hint Coach</div>
        </div>
        <div class="brand-desc">
            A tutor that helps you think a problem through, instead of
            handing you the answer.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-heading">How it works</div>', unsafe_allow_html=True)
    steps = [
        "Share your homework question",
        "Try a first step on your own",
        "Get a hint, not the answer",
        "Keep going until it clicks",
    ]
    steps_html = "".join(
        f'<div class="step-row"><div class="step-num">{i+1}</div>'
        f'<div class="step-text">{s}</div></div>'
        for i, s in enumerate(steps)
    )
    st.markdown(steps_html, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:26px;'></div>", unsafe_allow_html=True)

    if st.session_state.problem:
        st.markdown(
            f"""
            <div class="stat-label">Attempts this problem</div>
            <div class="stat-value">{st.session_state.attempts}</div>
            <div style="margin-top:22px;"></div>
            """,
            unsafe_allow_html=True,
        )

    st.button(
        "Start new problem",
        on_click=start_new_problem,
        use_container_width=True,
    )

# --------------------------------------------------------------------------
# Header
# --------------------------------------------------------------------------

st.markdown(
    """
    <div class="eyebrow">Math &amp; STEM Tutor</div>
    <div class="page-title">Homework Hint Coach</div>
    <div class="page-subtitle">
        Hints that build understanding — not answers you can copy.
    </div>
    <hr class="header-divider" />
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# Ollama availability check
# --------------------------------------------------------------------------

available, _err = check_ollama_available()
if not available:
    st.error(
        "The local tutor isn't reachable right now. Make sure Ollama is "
        "running on your machine, then refresh this page."
    )
    st.stop()

# --------------------------------------------------------------------------
# Step 1: Get the homework problem
# --------------------------------------------------------------------------

if st.session_state.problem is None:
    st.markdown('<div class="section-title">What are you working on?</div>', unsafe_allow_html=True)
    problem_input = st.text_area(
        label="Homework question",
        placeholder="e.g. Solve for x: 3x + 7 = 22",
        height=110,
        label_visibility="collapsed",
    )
    col1, col2 = st.columns([1, 3])
    with col1:
        start_clicked = st.button("Get my first hint", type="primary", use_container_width=True)

    if start_clicked and problem_input.strip():
        st.session_state.problem = problem_input.strip()
        st.session_state.history.append(
            {
                "role": "user",
                "content": (
                    f"Here is my homework problem: {st.session_state.problem}\n\n"
                    "Please give me a first hint to get started, without solving it."
                ),
            }
        )
        with st.spinner("Reading your problem..."):
            reply = get_coach_response(st.session_state.history)
        st.session_state.history.append({"role": "assistant", "content": reply})
        st.rerun()
    elif start_clicked:
        st.warning("Type in a homework question first.")

# --------------------------------------------------------------------------
# Step 2: Chat / hint loop
# --------------------------------------------------------------------------

else:
    st.markdown(
        f"""
        <div class="problem-card">
            <div class="label">Your problem</div>
            <div class="text">{st.session_state.problem}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Render conversation, skipping the first scaffolding user message
    display_history = st.session_state.history[1:]
    for turn in display_history:
        role_class = "student" if turn["role"] == "user" else "coach"
        label = "You" if turn["role"] == "user" else "Coach"
        st.markdown(
            f"""
            <div class="turn {role_class}">
                <div class="turn-label">{label}</div>
                <div class="turn-bubble">{turn["content"]}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    user_input = st.chat_input("Type your attempt or next step...")
    if user_input:
        st.session_state.attempts += 1
        st.session_state.history.append({"role": "user", "content": user_input})

        with st.spinner("Thinking..."):
            reply = get_coach_response(st.session_state.history)
        st.session_state.history.append({"role": "assistant", "content": reply})
        st.rerun()
