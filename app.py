import streamlit as st
import streamlit.components.v1 as components

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="AI ATS Resume Scanner Hub",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------
# URLs
# -----------------------------
VERSION_1_URL = "https://resume-analyseryogi.streamlit.app/"
VERSION_2_URL = "https://cuzw6obmhuehxa6bpk4pnw.streamlit.app/"

# -----------------------------
# Session State
# -----------------------------
if "view" not in st.session_state:
    st.session_state.view = "home"

if "current_url" not in st.session_state:
    st.session_state.current_url = ""

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown(
    """
    <style>
        .main {
            padding-top: 1rem;
        }

        .hero {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0ea5e9 100%);
            padding: 2rem 2rem;
            border-radius: 24px;
            color: white;
            box-shadow: 0 12px 35px rgba(0,0,0,0.18);
            margin-bottom: 1.2rem;
        }

        .hero h1 {
            font-size: 2.3rem;
            margin-bottom: 0.3rem;
        }

        .hero p {
            font-size: 1rem;
            opacity: 0.92;
            margin-bottom: 0;
        }

        .card {
            background: white;
            border: 1px solid rgba(15, 23, 42, 0.08);
            border-radius: 22px;
            padding: 1.3rem;
            box-shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
            height: 100%;
        }

        .card-title {
            font-size: 1.35rem;
            font-weight: 700;
            margin-bottom: 0.3rem;
            color: #0f172a;
        }

        .card-subtitle {
            color: #475569;
            margin-bottom: 1rem;
        }

        .tag {
            display: inline-block;
            background: #e0f2fe;
            color: #0369a1;
            padding: 0.35rem 0.75rem;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 600;
            margin-bottom: 0.9rem;
        }

        .small-note {
            color: #64748b;
            font-size: 0.92rem;
        }

        .frame-wrap {
            background: #ffffff;
            border-radius: 22px;
            padding: 0.9rem;
            box-shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
            border: 1px solid rgba(15, 23, 42, 0.08);
        }

        .footer-note {
            text-align: center;
            color: #64748b;
            font-size: 0.85rem;
            margin-top: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Helpers
# -----------------------------
def go_home():
    st.session_state.view = "home"
    st.session_state.current_url = ""

def open_version(url: str):
    st.session_state.view = "viewer"
    st.session_state.current_url = url

def render_home():
    st.markdown(
        """
        <div class="hero">
            <h1>AI-Powered ATS Resume Scanner Hub</h1>
            <p>College project showcase with version-based demos, clean UI, and quick navigation.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1.15, 0.85], gap="large")

    with col1:
        st.markdown(
            """
            <div class="card">
                <div class="tag">Project Concept</div>
                <div class="card-title">Smart ATS Resume Screening Platform</div>
                <div class="card-subtitle">
                    This hub lets you showcase two deployed versions of your project. 
                    Use it as a polished college-level project landing page.
                </div>
                <p class="small-note">
                    Features: resume parsing, ATS scoring, JD matching, candidate ranking,
                    and shortlist-ready presentation.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="card">
                <div class="tag">Navigation</div>
                <div class="card-title">Choose a Version</div>
                <div class="card-subtitle">
                    Click a button below to open the deployed demo inside a responsive container.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button("Version 1", use_container_width=True):
                open_version(VERSION_1_URL)
        with btn_col2:
            if st.button("Version 2", use_container_width=True):
                open_version(VERSION_2_URL)

        st.markdown(
            """
            <div style="margin-top: 0.9rem;" class="small-note">
                Tip: If iframe embedding is blocked by the external app, use the open link shown in the viewer.
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="footer-note">Made for presentation, deployment, and college project demo use.</div>', unsafe_allow_html=True)


def render_viewer():
    url = st.session_state.current_url

    top_left, top_right = st.columns([0.2, 0.8], gap="small")
    with top_left:
        if st.button("← Back to Home", use_container_width=True):
            go_home()
            st.rerun()

    st.markdown(
        f"""
        <div class="hero" style="margin-top: 0.8rem;">
            <h1>Project Viewer</h1>
            <p>Embedded demo container for: <b>{url}</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2 = st.columns([0.75, 0.25], gap="large")
    with c2:
        st.markdown("### Open in a new tab")
        st.markdown(
            f"""
            <a href="{url}" target="_blank"
               style="
                    display:block;
                    text-align:center;
                    text-decoration:none;
                    background:#0f172a;
                    color:white;
                    padding:0.8rem 1rem;
                    border-radius:14px;
                    font-weight:600;
                    margin-bottom:0.7rem;">
               Open Link
            </a>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <div class="card">
                <div class="tag">Note</div>
                <div class="small-note">
                    Some Streamlit apps may block iframe embedding. The open-link button always works.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c1:
        st.markdown('<div class="frame-wrap">', unsafe_allow_html=True)

        # Responsive embedded container
        components.iframe(url, height=900, scrolling=True)

        st.markdown('</div>', unsafe_allow_html=True)


# -----------------------------
# Main Router
# -----------------------------
if st.session_state.view == "home":
    render_home()
else:
    render_viewer()