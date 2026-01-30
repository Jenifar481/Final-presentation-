# =========================
# SILENCE ALL WARNINGS & LOGS
# =========================
import os
import warnings
import logging

warnings.filterwarnings("ignore")

# Silence logging from noisy libraries
logging.getLogger("langchain").setLevel(logging.ERROR)
logging.getLogger("langchain_core").setLevel(logging.ERROR)
logging.getLogger("langchain_community").setLevel(logging.ERROR)
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)
logging.getLogger("transformers").setLevel(logging.ERROR)
logging.getLogger("ddgs").setLevel(logging.ERROR)

# HuggingFace + tokenizers silence
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

# =========================
# IMPORTS
# =========================
import streamlit as st
from dotenv import load_dotenv
from app import orchestrator
from datetime import datetime
import time


# =========================
# LOAD ENV
# =========================
load_dotenv()

import base64

def load_logo_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="logo.png",    # <-- image path
    layout="wide"
)

st.markdown(
    """
    <style>
    /* TextArea container */
    textarea {
    background: linear-gradient(135deg, #1a1b3a, #2b2d5c) !important;
    color: #ffffff !important;
    border: 1px solid #00ddff !important;
    border-radius: 14px !important;
}

textarea:focus {
    box-shadow: 0 0 14px rgba(0,221,255,0.8) !important;
}
    </style>
    """,
    unsafe_allow_html=True
)


# =========================
# BACKGROUND STYLE
# =========================
st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(
                    circle at top left,
                    rgba(114, 9, 183, 0.35),
                    transparent 45%
                ),
                radial-gradient(
                    circle at bottom right,
                    rgba(226, 189, 107, 0.28),
                    transparent 50%
                ),
                linear-gradient(
                    135deg,
                    #4D067B,
                    #2b033f
                );
        }
    </style>
    """,
    unsafe_allow_html=True
)


top_logo_base64 = load_logo_base64("logo_.png")
title_logo_base64 = load_logo_base64("robo.png")


# =========================
# TOP HEADER LOGO
# =========================
st.markdown(
    f"""
    <div style="
        background: rgba(255,255,255,0.12);
        padding: 14px 26px;
        border-radius: 14px;
        margin-bottom: 24px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.25);
    ">
        <div style="display:flex; align-items:center; gap:16px;">
            <img
                src="data:image/png;base64,{top_logo_base64}"
                style="height:50px;"
            />
            <div>
                <div style="
                    font-size:16px;
                    font-weight:700;
                    color:#ffffff;
                ">
                    MULTI-AGENT
                </div>
                <div style="
                    font-size:12px;
                    color:#e0d6ff;
                ">
                    ORCHESTRATOR
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)




# =========================
# HEADER
# =========================
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.markdown(
        f"""
        <div style="
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 14px;
        ">
            <img src="data:image/png;base64,{title_logo_base64}"
                 style="height:42px;" />
            <h1 style="
                margin: 0;
                color: var(--text-color);
                font-weight: 700;
            ">
                Multi-Agent Research System
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )
    

now = datetime.now()
st.markdown(
    f"<p style='text-align:center; color:gray;'>🗒 ⤷{now.strftime('%A, %d %B %Y | %I:%M %p')}✦</p>",
    unsafe_allow_html=True
)
time.sleep(1)
st.markdown("---")

# =========================
# API KEY CHECK
# =========================
if not os.getenv("GROQ_API_KEY"):
    st.error("❌ GROQ_API_KEY not found in environment variables")
    st.stop()

st.markdown(
    "<h3 style='color:(#FFFFFF, #000000);'> 🔎︎ Research Topic ۫ </h3>",
    unsafe_allow_html=True
)
st.caption("Fast • Intelligent • Multi-Agent Research Engine")


# =========================
# USER INPUT
# =========================
topic = st.text_area(
    "✎ᝰ Enter a research topic",
    placeholder="E.g., Gold rates in India",height=110,
    help="Enter a topic and the agents will research, summarize, and draft an email"
)

# =========================
# RESULTS TABS (ALWAYS VISIBLE)
# =========================
tabs = st.tabs([
    "🔍 Research",
    "🧠 Critic Review",
    "🔗 Sources",
    "✅ Fact Check",
    "📊 Insights",
    "📄 Summary",
    "✉️ Email",
    "🏷️ Titles"
])

research_ph = tabs[0].empty()
critic_ph = tabs[1].empty()
sources_ph = tabs[2].empty()
fact_ph = tabs[3].empty()
insights_ph = tabs[4].empty()
summary_ph = tabs[5].empty()
email_ph = tabs[6].empty()
titles_ph = tabs[7].empty()

research_ph.info("No research yet. Start a query to see results.")
critic_ph.info("Critic review will appear here.")
sources_ph.info("Sources will be listed here.")
fact_ph.info("Fact check results will appear here.")
insights_ph.info("Insights will appear here.")
summary_ph.info("Summary will appear here.")
email_ph.info("Generated email will appear here.")
titles_ph.info("Titles will appear here.")

# =========================
# ACTION
# =========================
if st.button("🚀 Start Research"):
    if not topic.strip():
        st.warning("⚠️ Please enter a topic before starting")
    else:
        progress = st.progress(0)

        with st.spinner("🤝 Agents collaborating..."):
            try:
                progress.progress(30)
                output = orchestrator(topic)
                progress.progress(100)
            except Exception as e:
                st.error(f"❌ Research failed: {str(e)}")
                st.stop()

        # =========================
        # FILL TABS WITH RESULTS
        # =========================
        research_ph.subheader("Detailed Research")
        research_ph.write(output["research"])

        critic_ph.subheader("Critic Feedback")
        critic_ph.json(output["critic_feedback"])

        sources_ph.subheader("Sources")
        for s in output["sources"]:
            sources_ph.markdown(f"- [{s['title']}]({s['url']})")

        fact_ph.subheader("Fact Check")
        fact_ph.write(output["fact_check"])

        insights_ph.subheader("Key Insights")
        insights_ph.write(output["insights"])

        summary_ph.subheader("Summary")
        summary_ph.write(output["summary"])

        email_ph.subheader("Professional Email")
        email_ph.write(output["email"])

        titles_ph.subheader("Generated Titles")
        titles_ph.write(output["titles"])


st.markdown(
    "<hr><p style='text-align:center;color:gray;'>© 2026 Multi-Agent Research System</p>",
    unsafe_allow_html=True
)
