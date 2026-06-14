import streamlit as st
import time
import json
from datetime import datetime

from pipeline import run_research_pipeline

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="AI Research Multi-Agent System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}

.stApp{
    background:#0E1117;
    color:white;
}

.big-title{
    font-size:50px;
    font-weight:800;
    text-align:center;
    background: linear-gradient(
    90deg,
    #00DBDE,
    #FC00FF
    );
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.sub-title{
    text-align:center;
    color:#aaaaaa;
    margin-bottom:30px;
}

.agent-card{
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:20px;
    padding:20px;
    backdrop-filter: blur(10px);
}

.metric-card{
    background:#161B22;
    padding:20px;
    border-radius:15px;
    text-align:center;
}

.status-green{
    color:#00ff88;
    font-weight:bold;
}

.status-orange{
    color:#ffb347;
    font-weight:bold;
}

.status-red{
    color:#ff5555;
    font-weight:bold;
}

.report-box{
    background:#161B22;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    "<div class='big-title'>🤖 Multi-Agent Research System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>Search Agent • Reader Agent • Writer Agent • Critic Agent</div>",
    unsafe_allow_html=True
)

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("⚙️ Control Panel")

    topic = st.text_area(
        "Research Topic",
        height=120,
        placeholder="Example: Future of Quantum Computing"
    )

    st.markdown("---")

    st.subheader("📊 System")

    st.info(
        """
        Agents:
        
        🔍 Search Agent
        
        🌐 Reader Agent
        
        ✍️ Writer Agent
        
        🧠 Critic Agent
        """
    )

    run_btn = st.button(
        "🚀 Start Research",
        use_container_width=True
    )

# ==========================================================
# AGENT DASHBOARD
# ==========================================================

col1,col2,col3,col4 = st.columns(4)

with col1:
    search_card = st.empty()

with col2:
    reader_card = st.empty()

with col3:
    writer_card = st.empty()

with col4:
    critic_card = st.empty()

search_card.markdown("""
<div class="agent-card">
<h3>🔍 Search Agent</h3>
Status: Waiting
</div>
""", unsafe_allow_html=True)

reader_card.markdown("""
<div class="agent-card">
<h3>🌐 Reader Agent</h3>
Status: Waiting
</div>
""", unsafe_allow_html=True)

writer_card.markdown("""
<div class="agent-card">
<h3>✍️ Writer Agent</h3>
Status: Waiting
</div>
""", unsafe_allow_html=True)

critic_card.markdown("""
<div class="agent-card">
<h3>🧠 Critic Agent</h3>
Status: Waiting
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ==========================================================
# MAIN EXECUTION
# ==========================================================

if run_btn:

    if not topic:

        st.warning("Please enter a topic.")
        st.stop()

    progress = st.progress(0)

    status_text = st.empty()

    logs = st.expander("📜 Live Agent Logs", expanded=True)

    with logs:

        log_container = st.empty()

    log_data = ""

    def add_log(text):

        nonlocal_log = text

        return nonlocal_log

    # ----------------------------------
    # SEARCH
    # ----------------------------------

    search_card.markdown("""
    <div class="agent-card">
    <h3>🔍 Search Agent</h3>
    <span class="status-orange">
    Running...
    </span>
    </div>
    """, unsafe_allow_html=True)

    status_text.info("Search Agent Gathering Information")

    progress.progress(15)

    time.sleep(1)

    # ----------------------------------
    # READER
    # ----------------------------------

    reader_card.markdown("""
    <div class="agent-card">
    <h3>🌐 Reader Agent</h3>
    <span class="status-orange">
    Running...
    </span>
    </div>
    """, unsafe_allow_html=True)

    progress.progress(35)

    time.sleep(1)

    # ----------------------------------
    # WRITER
    # ----------------------------------

    writer_card.markdown("""
    <div class="agent-card">
    <h3>✍️ Writer Agent</h3>
    <span class="status-orange">
    Running...
    </span>
    </div>
    """, unsafe_allow_html=True)

    progress.progress(55)

    time.sleep(1)

    # ----------------------------------
    # EXECUTE PIPELINE
    # ----------------------------------

    with st.spinner("Running Multi-Agent Workflow..."):

        result = run_research_pipeline(topic)

    progress.progress(80)

    # ----------------------------------
    # CRITIC
    # ----------------------------------

    critic_card.markdown("""
    <div class="agent-card">
    <h3>🧠 Critic Agent</h3>
    <span class="status-orange">
    Running...
    </span>
    </div>
    """, unsafe_allow_html=True)

    time.sleep(1)

    progress.progress(100)

    status_text.success("Research Completed Successfully")

    # ======================================================
    # COMPLETE STATUS
    # ======================================================

    search_card.markdown("""
    <div class="agent-card">
    <h3>🔍 Search Agent</h3>
    <span class="status-green">
    Completed
    </span>
    </div>
    """, unsafe_allow_html=True)

    reader_card.markdown("""
    <div class="agent-card">
    <h3>🌐 Reader Agent</h3>
    <span class="status-green">
    Completed
    </span>
    </div>
    """, unsafe_allow_html=True)

    writer_card.markdown("""
    <div class="agent-card">
    <h3>✍️ Writer Agent</h3>
    <span class="status-green">
    Completed
    </span>
    </div>
    """, unsafe_allow_html=True)

    critic_card.markdown("""
    <div class="agent-card">
    <h3>🧠 Critic Agent</h3>
    <span class="status-green">
    Completed
    </span>
    </div>
    """, unsafe_allow_html=True)

    # ======================================================
    # METRICS
    # ======================================================

    st.markdown("---")
    st.subheader("📊 Research Metrics")

    m1,m2,m3,m4 = st.columns(4)

    with m1:
        st.metric(
            "Topic Length",
            len(topic)
        )

    with m2:
        st.metric(
            "Search Characters",
            len(result["search_results"])
        )

    with m3:
        st.metric(
            "Report Characters",
            len(result["report"])
        )

    with m4:
        st.metric(
            "Timestamp",
            datetime.now().strftime("%H:%M")
        )

    st.markdown("---")

    # ======================================================
    # TABS
    # ======================================================

    tab1,tab2,tab3,tab4 = st.tabs([
        "🔍 Search Results",
        "🌐 Scraped Content",
        "📄 Final Report",
        "🧠 Critic Review"
    ])

    with tab1:

        st.text_area(
            "",
            result["search_results"],
            height=500
        )

    with tab2:

        st.text_area(
            "",
            result["scraped_content"],
            height=500
        )

    with tab3:

        st.markdown(result["report"])

        st.download_button(
            "⬇ Download Report",
            result["report"],
            file_name="research_report.md"
        )

    with tab4:

        st.markdown(result["feedback"])

    st.markdown("---")

    st.subheader("🗂 Full Pipeline State")

    st.json(result)

    st.download_button(
        "⬇ Download JSON",
        json.dumps(result, indent=4),
        file_name="research_state.json",
        mime="application/json"
    )