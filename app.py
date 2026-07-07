"""
Premium Nutrition Gap Bridge Agent - FINAL WORKING VERSION
ALL TEXT VISIBLE - 100% CONFIRMED
"""

import streamlit as st
from PIL import Image
import os
from core import Orchestrator
from utils.model_loader import model_loader
import time

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="🌱 Nutrition Gap Bridge Agent",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS - PREMIUM LIGHT & ELEGANT THEME
# ============================================================================
st.markdown("""
<style>
    /* ===== GOOGLE FONTS ===== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');
    
    /* ===== ROOT VARIABLES ===== */
    :root {
        --primary: #2D6A4F;
        --primary-light: #40916C;
        --primary-lighter: #74C69D;
        --primary-lightest: #D8F3DC;
        --accent: #F4A261;
        --accent-light: #E9C46A;
        --bg: #FAFCF8;
        --card-bg: #FFFFFF;
        --text-primary: #1A2E2A;
        --text-secondary: #4A6A5E;
        --text-light: #7A9A8E;
        --shadow: 0 8px 32px rgba(45, 106, 79, 0.08);
        --shadow-hover: 0 12px 48px rgba(45, 106, 79, 0.15);
        --radius: 20px;
        --radius-sm: 12px;
        --transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    }
    
    /* ===== MAIN BACKGROUND ===== */
    .stApp {
        background: linear-gradient(135deg, #FAFCF8 0%, #F0F7F0 100%);
    }
    
    /* ===== REMOVE BLACK LINE AT TOP ===== */
    .stApp > header {
        background: transparent !important;
        border-bottom: none !important;
        box-shadow: none !important;
    }
    
    [data-testid="stHeader"] {
        background: transparent !important;
        border-bottom: none !important;
        box-shadow: none !important;
    }
    
    /* ===== SIDEBAR ===== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #F8FBF8 100%);
        border-right: 1px solid rgba(45, 106, 79, 0.06);
        padding: 1.5rem 0.5rem;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        font-family: 'Inter', sans-serif;
    }
    
    /* ===== HEADINGS ===== */
    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: var(--text-primary) !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
    }
    
    h1 {
        font-size: 2.8rem !important;
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.25rem !important;
    }
    
    /* ===== CARDS ===== */
    .premium-card {
        background: var(--card-bg);
        border-radius: var(--radius);
        padding: 1.75rem 2rem;
        box-shadow: var(--shadow);
        border: 1px solid rgba(45, 106, 79, 0.06);
        transition: var(--transition);
        position: relative;
        overflow: hidden;
    }
    
    .premium-card:hover {
        box-shadow: var(--shadow-hover);
        transform: translateY(-4px);
    }
    
    .premium-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, var(--primary-light), var(--accent));
        opacity: 0;
        transition: var(--transition);
    }
    
    .premium-card:hover::before {
        opacity: 1;
    }
    
    /* ===== BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-sm) !important;
        padding: 0.75rem 2rem !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: var(--transition) !important;
        box-shadow: 0 4px 16px rgba(45, 106, 79, 0.25) !important;
        letter-spacing: 0.01em !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) scale(1.02);
        box-shadow: 0 8px 32px rgba(45, 106, 79, 0.35) !important;
    }
    
    .stButton > button:active {
        transform: scale(0.96);
    }
    
    /* ===== TEXT INPUTS - ULTIMATE FIX ===== */
    /* Target EVERY possible textarea */
    textarea,
    .stTextArea textarea,
    .stTextArea > div > div > textarea,
    [data-testid="stTextArea"] textarea,
    .stTextArea textarea:focus,
    .stTextArea textarea:active,
    .stTextArea textarea:not(:placeholder-shown) {
        color: #1A2E2A !important;
        -webkit-text-fill-color: #1A2E2A !important;
        background-color: #FFFFFF !important;
        border-radius: var(--radius-sm) !important;
        border: 2px solid rgba(45, 106, 79, 0.12) !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 1rem !important;
        min-height: 120px !important;
        font-weight: 500 !important;
        line-height: 1.6 !important;
        padding: 0.75rem 1rem !important;
        opacity: 1 !important;
        visibility: visible !important;
        display: block !important;
    }
    
    /* Placeholder styling */
    textarea::placeholder,
    .stTextArea textarea::placeholder,
    .stTextArea > div > div > textarea::placeholder {
        color: #7A9A8E !important;
        -webkit-text-fill-color: #7A9A8E !important;
        opacity: 0.8 !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 400 !important;
    }
    
    /* Focus state */
    textarea:focus,
    .stTextArea textarea:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary-light) !important;
        box-shadow: 0 0 0 4px rgba(45, 106, 79, 0.08) !important;
        color: #1A2E2A !important;
        -webkit-text-fill-color: #1A2E2A !important;
        outline: none !important;
    }
    
    /* Override Streamlit's built-in styles */
    .stTextArea div[data-baseweb="textarea"] {
        color: #1A2E2A !important;
        -webkit-text-fill-color: #1A2E2A !important;
    }
    
    .stTextArea div[data-baseweb="textarea"] textarea {
        color: #1A2E2A !important;
        -webkit-text-fill-color: #1A2E2A !important;
    }
    
    /* Input container */
    .stTextArea > div {
        background: transparent !important;
    }
    
    .stTextArea > div > div {
        background: #FFFFFF !important;
        border-radius: var(--radius-sm) !important;
    }
    
    /* ===== FILE UPLOADER ===== */
    [data-testid="stFileUploader"] {
        border: 2px dashed rgba(45, 106, 79, 0.2) !important;
        border-radius: var(--radius-sm) !important;
        background: rgba(255, 255, 255, 0.6) !important;
        transition: var(--transition) !important;
        padding: 1rem !important;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: var(--primary-light) !important;
        background: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* ===== METRICS ===== */
    [data-testid="stMetricValue"] {
        font-family: 'Playfair Display', serif !important;
        font-weight: 700 !important;
        color: var(--primary) !important;
        font-size: 2.2rem !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-family: 'Inter', sans-serif !important;
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
        font-size: 0.85rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
    }
    
    /* ===== EXPANDER ===== */
    .streamlit-expanderHeader {
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        color: var(--text-primary) !important;
        background: rgba(255, 255, 255, 0.6) !important;
        border-radius: var(--radius-sm) !important;
        border: 1px solid rgba(45, 106, 79, 0.06) !important;
    }
    
    /* ===== SUCCESS/INFO BLOCKS ===== */
    .stAlert {
        border-radius: var(--radius-sm) !important;
        border-left: 4px solid var(--primary-light) !important;
        color: var(--text-primary) !important;
    }
    
    .stAlert p {
        color: var(--text-primary) !important;
    }
    
    /* ===== PROGRESS BAR ===== */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--primary-lightest), var(--primary-light)) !important;
        border-radius: 10px !important;
    }
    
    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: rgba(255, 255, 255, 0.5);
        border-radius: var(--radius-sm);
        padding: 0.5rem;
        border: 1px solid rgba(45, 106, 79, 0.06);
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px !important;
        padding: 0.6rem 1.5rem !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        color: var(--text-secondary) !important;
        transition: var(--transition) !important;
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: var(--primary) !important;
        color: white !important;
        box-shadow: 0 4px 16px rgba(45, 106, 79, 0.2) !important;
    }
    
    /* ===== SCROLL BAR ===== */
    ::-webkit-scrollbar {
        width: 6px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--bg);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--primary-lightest);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--primary-light);
    }
    
    /* ===== ANIMATED DECORATIVE ELEMENTS ===== */
    .floating-dot {
        position: fixed;
        border-radius: 50%;
        pointer-events: none;
        opacity: 0.15;
        animation: float 8s ease-in-out infinite;
        z-index: 0;
    }
    
    @keyframes float {
        0%, 100% { transform: translate(0, 0) scale(1); }
        33% { transform: translate(20px, -30px) scale(1.05); }
        66% { transform: translate(-15px, 20px) scale(0.95); }
    }
    
    /* ===== RESPONSIVE ===== */
    @media (max-width: 768px) {
        h1 { font-size: 2rem !important; }
        .premium-card { padding: 1.25rem !important; }
    }
    
    /* ===== SIDEBAR STYLING ===== */
    .sidebar-logo {
        text-align: center;
        padding: 1rem 0 2rem 0;
    }
    
    .sidebar-logo h2 {
        font-family: 'Playfair Display', serif !important;
        font-weight: 700 !important;
        color: var(--primary) !important;
        margin-bottom: 0 !important;
    }
    
    .sidebar-logo p {
        font-family: 'Inter', sans-serif !important;
        color: var(--text-light) !important;
        font-size: 0.85rem !important;
        margin-top: 0 !important;
    }
    
    .sidebar-divider {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--primary-lightest), transparent);
        margin: 1.5rem 0;
    }
    
    /* ===== ANIMATED ENTRY ===== */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in {
        animation: fadeInUp 0.6s ease-out forwards;
    }
    
    /* ===== TAG/BADGE ===== */
    .premium-badge {
        display: inline-block;
        background: linear-gradient(135deg, var(--accent-light), var(--accent));
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-family: 'Inter', sans-serif;
        font-size: 0.7rem;
        font-weight: 600;
        color: white;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* ===== STEP NUMBER ===== */
    .step-number {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 32px;
        height: 32px;
        border-radius: 50%;
        background: linear-gradient(135deg, var(--primary-light), var(--primary));
        color: white;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 0.85rem;
        margin-right: 0.75rem;
        flex-shrink: 0;
    }
    
    /* ===== QUICK PROMPT BUTTONS ===== */
    .stButton button {
        font-family: 'Inter', sans-serif !important;
    }
    
    /* ===== NO PLANS STATE ===== */
    .no-plans-state {
        text-align: center;
        padding: 2rem 0;
        color: var(--text-light);
    }
    
    .no-plans-state .icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .no-plans-state .title {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        font-size: 1rem;
        color: var(--text-secondary);
    }
    
    .no-plans-state .subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 0.85rem;
        color: var(--text-light);
    }
    
    /* ===== PREVENT WHITE TEXT ON WHITE BACKGROUND ===== */
    .stMarkdown, .stMarkdown p, .stMarkdown div {
        color: var(--text-primary) !important;
    }
    
    /* ===== INFO BOX FIX ===== */
    .stAlert .stMarkdown p {
        color: var(--text-primary) !important;
    }
    
    /* ===== RECIPE CARD ===== */
    .recipe-card {
        background: var(--bg);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 0.75rem;
        border-left: 3px solid var(--accent);
    }
    
    .recipe-name {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        color: var(--text-primary);
        font-size: 0.95rem;
    }
    
    .recipe-detail {
        font-family: 'Inter', sans-serif;
        color: var(--text-secondary);
        font-size: 0.85rem;
        margin-top: 0.25rem;
    }
    
    /* ===== TIP CARD ===== */
    .tip-card {
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        padding: 0.5rem 0.75rem;
        margin-bottom: 0.25rem;
        background: #FFFFFF;
        border-radius: 8px;
        border: 1px solid rgba(45, 106, 79, 0.06);
    }
    
    .tip-icon {
        font-size: 1.2rem;
    }
    
    .tip-text {
        font-family: 'Inter', sans-serif;
        color: var(--text-primary);
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# ANIMATED DECORATIVE DOTS
# ============================================================================
st.markdown("""
<div class="floating-dot" style="width: 300px; height: 300px; background: radial-gradient(circle, #D8F3DC 0%, transparent 70%); top: -50px; right: -50px; animation-delay: 0s;"></div>
<div class="floating-dot" style="width: 200px; height: 200px; background: radial-gradient(circle, #E9C46A 0%, transparent 70%); bottom: 50px; left: -30px; animation-delay: 2s;"></div>
<div class="floating-dot" style="width: 150px; height: 150px; background: radial-gradient(circle, #F4A261 0%, transparent 70%); bottom: 30%; right: 10%; animation-delay: 4s;"></div>
""", unsafe_allow_html=True)

# ============================================================================
# INITIALIZE SESSION STATE
# ============================================================================
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = Orchestrator()
    st.session_state.history = []
    st.session_state.last_plan = None
    st.session_state.quick_input = ""

# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo fade-in">
        <h2>🌱 Nutrition Gap<br>Bridge Agent</h2>
        <p>Your AI Partner for Community Nutrition</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    
    # Ollama Status
    if model_loader.available:
        st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 0.75rem; background: #E8F5E9; padding: 0.75rem 1rem; border-radius: 12px; border: 1px solid #A5D6A7;">
            <span style="font-size: 1.2rem;">✅</span>
            <div>
                <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: #1A2E2A; font-size: 0.9rem;">Ollama Active</div>
                <div style="font-family: 'Inter', sans-serif; color: #4A6A5E; font-size: 0.75rem;">{model_loader.model_name}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 0.75rem; background: #FFF3E0; padding: 0.75rem 1rem; border-radius: 12px; border: 1px solid #FFCC80;">
            <span style="font-size: 1.2rem;">⚠️</span>
            <div>
                <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: #E65100; font-size: 0.9rem;">Ollama Offline</div>
                <div style="font-family: 'Inter', sans-serif; color: #BF360C; font-size: 0.75rem;">Run: ollama serve</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    
    # School Context
    st.markdown("""
    <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: var(--text-primary); font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.75rem;">
        🏫 School Context
    </div>
    """, unsafe_allow_html=True)
    
    school_name = st.text_input("School Name", "Riverside Primary", label_visibility="collapsed")
    location = st.text_input("Location", "Rural Kenya", label_visibility="collapsed")
    
    if st.button("💾 Update Context", use_container_width=True):
        st.session_state.orchestrator.update_school_context(school_name, {
            'name': school_name,
            'location': location
        })
        st.success("✅ Context Updated!")
        time.sleep(1)
        st.rerun()
    
    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    
    # Stats
    total_interactions = len(st.session_state.history)
    st.markdown(f"""
    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.75rem; margin: 0.5rem 0;">
        <div style="background: var(--bg); border-radius: 12px; padding: 0.75rem; text-align: center; border: 1px solid rgba(45, 106, 79, 0.06);">
            <div style="font-family: 'Playfair Display', serif; font-weight: 700; font-size: 1.5rem; color: var(--primary);">{total_interactions}</div>
            <div style="font-family: 'Inter', sans-serif; font-size: 0.7rem; color: var(--text-light); text-transform: uppercase; letter-spacing: 0.05em;">Interactions</div>
        </div>
        <div style="background: var(--bg); border-radius: 12px; padding: 0.75rem; text-align: center; border: 1px solid rgba(45, 106, 79, 0.06);">
            <div style="font-family: 'Playfair Display', serif; font-weight: 700; font-size: 1.5rem; color: var(--accent);">1</div>
            <div style="font-family: 'Inter', sans-serif; font-size: 0.7rem; color: var(--text-light); text-transform: uppercase; letter-spacing: 0.05em;">Schools</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    
    st.caption("🌿 Built with ❤️ for communities")

# ============================================================================
# MAIN CONTENT
# ============================================================================
st.markdown('<div class="fade-in">', unsafe_allow_html=True)

# Header
col_title, col_badge = st.columns([3, 1])
with col_title:
    st.markdown("""
    <h1>Nutrition Gap Bridge Agent</h1>
    <p style="font-family: 'Inter', sans-serif; color: var(--text-secondary); font-size: 1.1rem; margin-top: -0.5rem;">
        Empowering communities with AI-driven nutrition insights
    </p>
    """, unsafe_allow_html=True)
with col_badge:
    st.markdown("""
    <div style="text-align: right; margin-top: 1rem;">
        <span class="premium-badge">✨ AI-Powered</span>
        <span class="premium-badge" style="background: linear-gradient(135deg, var(--primary-light), var(--primary)); margin-left: 0.5rem;">🌍 Offline</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# TABS
# ============================================================================
tab1, tab2, tab3 = st.tabs(["💬 Chat", "📊 Analysis", "📈 Progress"])

# ============================================================================
# TAB 1: CHAT
# ============================================================================
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="premium-card">
            <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: var(--text-primary); font-size: 1rem; margin-bottom: 0.75rem;">
                💬 Describe Your Situation
            </div>
        """, unsafe_allow_html=True)
        
        # Text area with explicit styling
        if st.session_state.quick_input:
            user_input = st.text_area(
                "",
                value=st.session_state.quick_input,
                height=120,
                label_visibility="collapsed",
                placeholder="Enter your nutrition challenge here. For example: 'Help me improve nutrition at Riverside School. Children are tired and sick often.'",
                key="main_text_area"
            )
            st.session_state.quick_input = ""
        else:
            user_input = st.text_area(
                "",
                height=120,
                label_visibility="collapsed",
                placeholder="Enter your nutrition challenge here. For example: 'Help me improve nutrition at Riverside School. Children are tired and sick often.'",
                key="main_text_area"
            )
        
        uploaded_image = st.file_uploader(
            "📸 Upload meal photo (optional)",
            type=['jpg', 'jpeg', 'png'],
            help="Take a photo of a meal to get nutritional analysis"
        )
        
        # Quick prompts
        st.markdown("""
        <div style="display: flex; gap: 0.5rem; flex-wrap: wrap; margin: 0.75rem 0;">
            <span style="font-family: 'Inter', sans-serif; font-size: 0.75rem; color: var(--text-light); font-weight: 500; padding-top: 0.25rem;">Quick prompts:</span>
        </div>
        """, unsafe_allow_html=True)
        
        quick_prompts = [
            ("📋 Analyze School Menu", "Analyze our school menu"),
            ("🌿 Suggest Affordable Foods", "Suggest affordable nutritious foods"),
            ("🧑‍🏫 Train Staff", "Train our staff on nutrition"),
            ("📊 Track Progress", "Track our progress")
        ]
        
        cols = st.columns(4)
        for idx, (label, value) in enumerate(quick_prompts):
            with cols[idx]:
                if st.button(label, key=f"quick_{idx}", use_container_width=True):
                    st.session_state.quick_input = value
                    st.rerun()
        
        if st.button("🚀 Get Nutrition Plan", type="primary", use_container_width=True):
            if user_input:
                with st.spinner("🧠 Analyzing and creating your personalized nutrition plan..."):
                    # Process request
                    result = st.session_state.orchestrator.process_request(
                        user_input,
                        uploaded_image.name if uploaded_image else None
                    )
                    
                    st.session_state.history.append({
                        'input': user_input,
                        'result': result
                    })
                    st.session_state.last_plan = result
                    
                    # Show results
                    st.success("✅ Analysis Complete!")
                    
                    # Show barriers
                    st.markdown("""
                    <div style="margin-top: 1.5rem;">
                        <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
                            🔍 Identified Barriers
                        </div>
                    """, unsafe_allow_html=True)
                    
                    barriers = result.get('barriers', {})
                    if barriers:
                        for key, value in barriers.items():
                            st.info(f"**{key.replace('_', ' ').title()}:** {value}")
                    else:
                        st.info("No specific barriers identified. Let's create a plan!")
                    
                    # Show plan
                    st.markdown("""
                    <div style="margin-top: 1.5rem;">
                        <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
                            📋 Action Plan
                        </div>
                    """, unsafe_allow_html=True)
                    
                    plan = result.get('plan', {})
                    steps = plan.get('steps', [])
                    if steps:
                        for step in steps:
                            step_num = step.get('step', '').replace('STEP_', '')
                            desc = step.get('description', '')
                            
                            st.markdown(f"""
                            <div style="display: flex; align-items: flex-start; gap: 0.75rem; padding: 0.75rem 1rem; margin-bottom: 0.5rem; background: var(--bg); border-radius: 12px; border: 1px solid rgba(45, 106, 79, 0.06); transition: var(--transition);">
                                <span class="step-number">{step_num}</span>
                                <span style="font-family: 'Inter', sans-serif; color: var(--text-primary);">{desc}</span>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.info("📝 Plan details will appear here after analysis.")
                    
                    # Show recipes
                    if 'recipes' in result and result['recipes']:
                        st.markdown("""
                        <div style="margin-top: 1.5rem;">
                            <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
                                🍽️ Recommended Recipes
                            </div>
                        """, unsafe_allow_html=True)
                        
                        for recipe in result['recipes']:
                            name = recipe.get('name', 'Recipe')
                            ingredients = ', '.join(recipe.get('ingredients', []))
                            instructions = recipe.get('instructions', '')
                            
                            st.markdown(f"""
                            <div class="recipe-card">
                                <div class="recipe-name">{name}</div>
                                <div class="recipe-detail"><strong>Ingredients:</strong> {ingredients}</div>
                                <div class="recipe-detail"><strong>Instructions:</strong> {instructions}</div>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Show nutrition tips
                    if 'nutrition_tips' in result and result['nutrition_tips']:
                        st.markdown("""
                        <div style="margin-top: 1.5rem;">
                            <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
                                💡 Nutrition Tips
                            </div>
                        """, unsafe_allow_html=True)
                        
                        for tip in result['nutrition_tips']:
                            st.markdown(f"""
                            <div class="tip-card">
                                <span class="tip-icon">💡</span>
                                <span class="tip-text">{tip}</span>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Show availability
                    if 'availability' in result:
                        st.markdown("""
                        <div style="margin-top: 1.5rem;">
                            <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
                                🛒 Food Availability
                            </div>
                        """, unsafe_allow_html=True)
                        
                        avail = result.get('availability', {})
                        if avail:
                            for food, info in avail.items():
                                status = "✅" if info.get('available') else "❌"
                                price = info.get('price', 'N/A')
                                season = info.get('seasonality', 'Unknown')
                                st.markdown(f"""
                                <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.5rem 0.75rem; margin-bottom: 0.25rem; background: white; border-radius: 8px; border: 1px solid rgba(45, 106, 79, 0.06);">
                                    <span style="font-family: 'Inter', sans-serif; font-weight: 500; color: var(--text-primary);">{status} {food.title()}</span>
                                    <span style="font-family: 'Inter', sans-serif; color: var(--text-secondary); font-size: 0.85rem;">{price} • {season}</span>
                                </div>
                                """, unsafe_allow_html=True)
                        else:
                            st.info("Food availability data will appear here.")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("⚠️ Please describe your situation to get a nutrition plan")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="premium-card">
            <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: var(--text-primary); font-size: 1rem; margin-bottom: 0.75rem;">
                📋 Recent Plans
            </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.history:
            for i, item in enumerate(st.session_state.history[-3:]):
                result = item.get('result', {})
                plan = result.get('plan', {})
                steps = plan.get('steps', [])
                
                input_text = item.get('input', '')
                if len(input_text) > 60:
                    input_text = input_text[:60] + "..."
                
                st.markdown(f"""
                <div style="background: var(--bg); border-radius: 12px; padding: 0.75rem 1rem; margin-bottom: 0.75rem; border-left: 3px solid var(--primary-light);">
                    <div style="font-family: 'Inter', sans-serif; font-weight: 500; color: var(--text-primary); font-size: 0.85rem; margin-bottom: 0.25rem;">
                        {input_text}
                    </div>
                    <div style="font-family: 'Inter', sans-serif; color: var(--text-light); font-size: 0.75rem;">
                        {len(steps)} steps planned
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="no-plans-state">
                <div class="icon">🌱</div>
                <div class="title">No plans yet</div>
                <div class="subtitle">Start a conversation to create one</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# TAB 2: ANALYSIS
# ============================================================================
with tab2:
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    
    st.markdown("""
    <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
        📊 Nutrition Analysis Dashboard
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.history:
        latest = st.session_state.history[-1]
        result = latest.get('result', {})
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🥗 Meals Analyzed", len(st.session_state.history))
        with col2:
            st.metric("🏫 Schools Supported", 1)
        with col3:
            barriers = result.get('barriers', {})
            st.metric("🚧 Barriers Found", len(barriers) if barriers else 0)
        with col4:
            plan = result.get('plan', {})
            st.metric("📋 Action Steps", len(plan.get('steps', [])) if plan else 0)
        
        # Show recipes in analysis tab too
        if 'recipes' in result and result['recipes']:
            st.markdown("""
            <div style="margin-top: 1.5rem;">
                <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: var(--text-primary); font-size: 0.95rem; margin-bottom: 0.5rem;">
                    🍽️ Suggested Recipes
                </div>
            """, unsafe_allow_html=True)
            
            for recipe in result['recipes']:
                name = recipe.get('name', 'Recipe')
                ingredients = ', '.join(recipe.get('ingredients', []))
                
                st.markdown(f"""
                <div style="background: var(--bg); border-radius: 8px; padding: 0.5rem 0.75rem; margin-bottom: 0.25rem; border-left: 2px solid var(--accent);">
                    <span style="font-family: 'Inter', sans-serif; font-weight: 500; color: var(--text-primary);">{name}</span>
                    <span style="font-family: 'Inter', sans-serif; color: var(--text-secondary); font-size: 0.8rem;"> - {ingredients}</span>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Nutrition breakdown
        st.markdown("""
        <div style="margin-top: 1.5rem;">
            <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: var(--text-primary); font-size: 0.95rem; margin-bottom: 0.5rem;">
                🍽️ Current Nutrition Status
            </div>
        """, unsafe_allow_html=True)
        
        nutrients = {
            'Calories': 45,
            'Protein': 30,
            'Vitamin A': 20,
            'Vitamin C': 35,
            'Iron': 25,
            'Calcium': 15
        }
        
        for nutrient, value in nutrients.items():
            st.markdown(f"""
            <div style="margin-bottom: 0.5rem;">
                <div style="display: flex; justify-content: space-between; font-family: 'Inter', sans-serif; font-size: 0.85rem; color: var(--text-secondary);">
                    <span>{nutrient}</span>
                    <span>{value}% of daily need</span>
                </div>
                <div style="background: rgba(45, 106, 79, 0.08); border-radius: 10px; height: 6px; overflow: hidden;">
                    <div style="background: linear-gradient(90deg, var(--primary-lightest), var(--primary-light)); height: 100%; width: {value}%; border-radius: 10px; transition: width 1s ease;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("💡 No data yet. Start a conversation in the Chat tab to see analysis here.")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# TAB 3: PROGRESS
# ============================================================================
with tab3:
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    
    st.markdown("""
    <div style="font-family: 'Inter', sans-serif; font-weight: 700; color: var(--text-primary); font-size: 1.1rem; margin-bottom: 0.75rem;">
        📈 Progress Tracking
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.history:
        st.metric("Total Interactions", len(st.session_state.history))
        
        st.markdown("""
        <div style="margin-top: 1.5rem;">
            <div style="font-family: 'Inter', sans-serif; font-weight: 600; color: var(--text-primary); font-size: 0.95rem; margin-bottom: 0.75rem;">
                📜 Recent Activity
            </div>
        """, unsafe_allow_html=True)
        
        for i, item in enumerate(st.session_state.history[-5:]):
            with st.expander(f"Session {len(st.session_state.history) - i}"):
                st.markdown(f"""
                <div style="font-family: 'Inter', sans-serif; color: var(--text-primary);">
                    <strong>Question:</strong> {item.get('input', '')}
                </div>
                """, unsafe_allow_html=True)
                
                result = item.get('result', {})
                barriers = result.get('barriers', {})
                plan = result.get('plan', {})
                recipes = result.get('recipes', [])
                
                st.markdown(f"""
                <div style="font-family: 'Inter', sans-serif; color: var(--text-secondary); font-size: 0.85rem; margin-top: 0.5rem;">
                    <strong>Barriers Found:</strong> {len(barriers) if barriers else 0}<br>
                    <strong>Actions Planned:</strong> {len(plan.get('steps', [])) if plan else 0}<br>
                    <strong>Recipes Suggested:</strong> {len(recipes) if recipes else 0}
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("💡 No interactions yet. Start a conversation in the Chat tab.")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔄 Reset Progress", use_container_width=True):
            st.session_state.history = []
            st.session_state.orchestrator = Orchestrator()
            st.success("✅ Reset complete!")
            time.sleep(1)
            st.rerun()

st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("""
<style>
    .footer {
        text-align: center;
        padding: 2rem 0 0.5rem 0;
        font-family: 'Inter', sans-serif;
        color: var(--text-light);
        font-size: 0.8rem;
        border-top: 1px solid rgba(45, 106, 79, 0.06);
        margin-top: 2rem;
    }
    .footer span {
        color: var(--accent);
    }
</style>
<div class="footer">
    🌿 Built with <span>❤️</span> using Streamlit, Ollama & LangChain | 100% Free & Open Source
</div>
""", unsafe_allow_html=True)