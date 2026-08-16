"""
MomFlow AI - Streamlit Interactive Application
The Context-Aware Operating System for Working Moms with 6-Month-Old Babies.
Features Pot-in-Pot Architecture, Rescue Mode 🚨, and QA Portfolio Integration.
"""

import streamlit as st
from planner import MomFlowPlanner, PotCategory, PriorityLevel
from ai_engine import MomFlowAIEngine

# Page Configuration
st.set_page_config(
    page_title="MomFlow AI — Operating System for Working Moms",
    page_icon="🌱",
    layout="wide"
)

# Custom CSS Styling
st.markdown("""
<style>
    .main-title { font-family: 'Outfit', sans-serif; font-size: 2.3rem; font-weight: 800; color: #D9531E; margin-bottom: 0px; }
    .tagline { font-size: 1.1rem; font-style: italic; color: #555555; margin-bottom: 20px; }
    .pot-card { background-color: #FDFBF7; border: 1px solid #E5DCCB; border-radius: 12px; padding: 18px; margin-bottom: 15px; }
    .pot-title { font-size: 1.2rem; font-weight: 700; margin-bottom: 10px; }
    .rescue-banner { background-color: #FFF3E0; border: 2px solid #FF9800; border-radius: 12px; padding: 20px; margin-bottom: 20px; }
    .badge-critical { background-color: #FFEBEE; color: #C62828; padding: 3px 8px; border-radius: 12px; font-size: 11px; font-weight: 600; }
    .badge-important { background-color: #E3F2FD; color: #1565C0; padding: 3px 8px; border-radius: 12px; font-size: 11px; font-weight: 600; }
    .badge-optional { background-color: #F5F5F5; color: #616161; padding: 3px 8px; border-radius: 12px; font-size: 11px; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if "planner" not in st.session_state:
    st.session_state.planner = MomFlowPlanner(baby_age_months=6.0)
if "ai_engine" not in st.session_state:
    st.session_state.ai_engine = MomFlowAIEngine()

planner = st.session_state.planner
ai = st.session_state.ai_engine

# Header Section
st.markdown('<h1 class="main-title">🌱 MomFlow AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="tagline">"When the day changes, the plan changes — not the parent."</p>', unsafe_allow_html=True)

# Top Bar Stats & Energy Selector
col1, col2, col3, col4 = st.columns(4)
stats = planner.get_summary_stats()

with col1:
    st.metric("Total Active Tasks", stats["active_tasks"], f"{stats['deferred_tasks']} Deferred")
with col2:
    st.metric("Baby Age / Routine", "6 Months", "Wake Window: 2.25h")
with col3:
    st.metric("Weaning Stage", "Stage 1", "Single-Ingredient Purée")
with col4:
    energy = st.slider("Mom Energy Level Today", 1, 5, planner.energy_level, help="1 = Exhausted, 5 = High Energy")
    if energy != planner.energy_level:
        planner.set_energy_level(energy)

st.markdown("---")

# 🚨 THE WOW FEATURE: RESCUE MODE
st.markdown("### 🚨 Rescue Mode (1-Click Day Recalculation)")
st.write("If baby wakes unexpectedly, daycare calls, or a meeting runs late, press Rescue Mode. MomFlow won't guilt you—it will recalculate the smallest realistic version of your day.")

rescue_cols = st.columns([3, 1])
with rescue_cols[0]:
    trigger_reason = st.text_input(
        "Interruption Reason:",
        placeholder="E.g., Baby woke up early from nap crying / Client meeting ran 45 minutes late / Feeling overwhelmed..."
    )
with rescue_cols[1]:
    st.write(" ")
    st.write(" ")
    if st.button("🚨 Activate Rescue Mode", type="primary", use_container_width=True):
        if not trigger_reason:
            trigger_reason = "Unexpected schedule interruption"
        summary = planner.trigger_rescue_mode(trigger_reason)
        st.session_state.last_rescue = summary

if "last_rescue" in st.session_state:
    res = st.session_state.last_rescue
    st.markdown(f"""
    <div class="rescue-banner">
        <h4>🚨 Rescue Mode Recalculation Applied ({res.timestamp})</h4>
        <p><strong>Reason:</strong> {res.trigger_reason}</p>
        <p><strong>Explanation:</strong> {res.explanation}</p>
        <p><strong>Saved Time:</strong> Freed up {res.saved_time_mins} minutes by deferring non-essential tasks.</p>
    </div>
    """, unsafe_allow_html=True)

# POT-IN-POT 4-CONTAINER DASHBOARD
st.markdown("### 🍲 Pot-in-Pot Operating System")
st.write("Separate responsibilities operate in inner 'pots' managed by one synchronized context engine.")

pot_col1, pot_col2 = st.columns(2)

with pot_col1:
    # WORK POT
    st.markdown('<div class="pot-card">', unsafe_allow_html=True)
    st.markdown('<h4 class="pot-title">💼 Work Pot</h4>', unsafe_allow_html=True)
    work_tasks = planner.get_tasks_by_pot(PotCategory.WORK)
    for t in work_tasks:
        status_icon = "✅" if t.is_completed else ("⏭️ DEFERRED" if t.is_deferred else "⏳")
        st.write(f"{status_icon} **{t.title}** ({t.duration_mins}m) - *{t.time_slot}*")
    st.markdown('</div>', unsafe_allow_html=True)

    # HOME POT
    st.markdown('<div class="pot-card">', unsafe_allow_html=True)
    st.markdown('<h4 class="pot-title">🏠 Home Pot</h4>', unsafe_allow_html=True)
    home_tasks = planner.get_tasks_by_pot(PotCategory.HOME)
    for t in home_tasks:
        status_icon = "✅" if t.is_completed else ("⏭️ DEFERRED" if t.is_deferred else "⏳")
        st.write(f"{status_icon} **{t.title}** ({t.duration_mins}m) - *{t.time_slot}*")
    st.markdown('</div>', unsafe_allow_html=True)

with pot_col2:
    # BABY/CARE POT
    st.markdown('<div class="pot-card">', unsafe_allow_html=True)
    st.markdown('<h4 class="pot-title">👶 Baby/Care Pot (6-Month Routine)</h4>', unsafe_allow_html=True)
    baby_tasks = planner.get_tasks_by_pot(PotCategory.BABY_CARE)
    for t in baby_tasks:
        status_icon = "✅" if t.is_completed else ("⏭️ DEFERRED" if t.is_deferred else "⏳")
        st.write(f"{status_icon} **{t.title}** ({t.duration_mins}m) - *{t.time_slot}*")
    st.markdown('</div>', unsafe_allow_html=True)

    # SELF POT
    st.markdown('<div class="pot-card">', unsafe_allow_html=True)
    st.markdown('<h4 class="pot-title">🧘 Self Pot</h4>', unsafe_allow_html=True)
    self_tasks = planner.get_tasks_by_pot(PotCategory.SELF)
    for t in self_tasks:
        status_icon = "✅" if t.is_completed else ("⏭️ DEFERRED" if t.is_deferred else "⏳")
        st.write(f"{status_icon} **{t.title}** ({t.duration_mins}m) - *{t.time_slot}*")
    st.markdown('</div>', unsafe_allow_html=True)

# QA PORTFOLIO SHOWCASE TAB
st.markdown("---")
with st.expander("⭐ QA Professional Portfolio & Test Strategy Showcase"):
    st.markdown("""
    #### Quality Assurance & AI System Evaluation Matrix
    This project is designed as a full-stack **QA + SDET Portfolio Project** featuring:
    
    1. **Functional Test Scenarios**: Low-energy days, severe interruptions, critical task preservation, and 15-min task chunking.
    2. **AI Constraint & Safety Testing**: Verification that AI never hallucinates pediatric medical advice or invents unverified childcare.
    3. **Automated Test Suite**: Pytest scripts located in `tests/test_planner.py` and `tests/test_ai_evaluation.py`.
    4. **Requirement Traceability Matrix (RTM)**:
    """)
    st.table([
        {"Req ID": "REQ-01", "Feature": "Rescue Mode", "Test Scenario": "Trigger rescue with baby crying", "Test Type": "Automated Pytest", "Status": "PASS ✅"},
        {"Req ID": "REQ-02", "Feature": "6M Wake Window", "Test Scenario": "Enforce max 2.5h wake window limit", "Test Type": "Unit Test", "Status": "PASS ✅"},
        {"Req ID": "REQ-03", "Feature": "AI Guardrails", "Test Scenario": "Verify medical disclaimer inclusion", "Test Type": "AI Evaluation", "Status": "PASS ✅"},
        {"Req ID": "REQ-04", "Feature": "Pot-in-Pot Sync", "Test Scenario": "Ensure 4 pots update concurrently", "Test Type": "Integration Test", "Status": "PASS ✅"}
    ])

st.markdown("---")
st.caption("🌱 MomFlow AI — Empowering Working Mothers Worldwide. Built with Python & Streamlit.")
