import base64
import os
import streamlit as st
from training import recommend, new_df

# Page configuration
st.set_page_config(
    page_title="CineMatch • Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Helper function to convert local image to base64
def get_base64_image(image_filename):
    possible_paths = [
        image_filename,
        os.path.join(os.path.dirname(__file__), image_filename) if "__file__" in globals() else image_filename,
        os.path.join("D:\\recomendation system", image_filename),
    ]
    for p in possible_paths:
        if os.path.exists(p):
            with open(p, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
    return ""

# Read newly uploaded background image
bg_image_base64 = get_base64_image("Gemini_Generated_Image_jzwli1jzwli1jzwl.jpg")

# CSS Styling with dark gradient overlay and natural scroll behavior
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Background image with cinematic dark gradient overlay that scrolls along with the page */
[data-testid="stAppViewContainer"], .stApp {
    background: linear-gradient(
        135deg,
        rgba(10, 15, 29, 0.88) 0%,
        rgba(15, 23, 42, 0.85) 50%,
        rgba(26, 16, 44, 0.90) 100%
    ), url("data:image/jpeg;base64,__BG_IMAGE_DATA__") !important;
    background-size: cover !important;
    background-position: top center !important;
    background-repeat: no-repeat !important;
    background-attachment: local !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

/* Page container */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 4rem !important;
    max-width: 1120px !important;
}

/* Hero Header */
.hero-wrapper {
    text-align: center;
    padding: 1.5rem 1rem 1.8rem 1rem;
    margin-bottom: 0.5rem;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.25), rgba(168, 85, 247, 0.25));
    border: 1px solid rgba(168, 85, 247, 0.45);
    color: #e0e7ff;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 5px 16px;
    border-radius: 9999px;
    margin-bottom: 1.2rem;
    box-shadow: 0 0 20px rgba(99, 102, 241, 0.25);
}

.hero-title {
    font-size: 2.85rem;
    font-weight: 800;
    letter-spacing: -0.5px;
    margin-bottom: 0.75rem;
    background: linear-gradient(135deg, #ffffff 15%, #c7d2fe 60%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 4px 16px rgba(0, 0, 0, 0.4));
}

.hero-desc {
    font-size: 1.08rem;
    color: #cbd5e1;
    max-width: 640px;
    margin: 0 auto 1.4rem auto;
    line-height: 1.6;
    text-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
}

/* Stats strip */
.stats-row {
    display: flex;
    justify-content: center;
    gap: 1.2rem;
    flex-wrap: wrap;
    margin-bottom: 0.5rem;
}

.stat-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(15, 23, 42, 0.65);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.82rem;
    font-weight: 500;
    color: #e2e8f0;
}

.stat-indicator {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background-color: #22c55e;
    box-shadow: 0 0 10px rgba(34, 197, 94, 0.8);
}

/* Control Card Container */
.control-card {
    background: rgba(15, 23, 42, 0.72);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 18px;
    padding: 24px 28px;
    box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.6), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    margin: 1.5rem auto 2.2rem auto;
}

label[data-testid="stWidgetLabel"] p {
    color: #f1f5f9 !important;
    font-weight: 600 !important;
    font-size: 1.02rem !important;
}

/* Primary Action Button */
div.stButton > button:first-child {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%) !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.72rem 1.6rem !important;
    font-size: 1.02rem !important;
    letter-spacing: 0.3px !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: 0 6px 20px rgba(168, 85, 247, 0.4) !important;
    margin-top: 0.4rem !important;
}

div.stButton > button:first-child:hover {
    background: linear-gradient(135deg, #4f46e5 0%, #9333ea 50%, #db2777 100%) !important;
    box-shadow: 0 10px 28px rgba(168, 85, 247, 0.6) !important;
    transform: translateY(-2px) scale(1.01) !important;
}

/* Spotlight Banner */
.spotlight-banner {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.22), rgba(168, 85, 247, 0.18));
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(168, 85, 247, 0.4);
    border-left: 5px solid #818cf8;
    border-radius: 14px;
    padding: 16px 22px;
    margin-bottom: 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
}

.spotlight-title {
    font-size: 1.12rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0;
}

.spotlight-sub {
    font-size: 0.85rem;
    color: #cbd5e1;
}

.spotlight-badge {
    font-size: 0.78rem;
    font-weight: 700;
    padding: 5px 12px;
    background: linear-gradient(135deg, #6366f1, #a855f7);
    color: white;
    border-radius: 8px;
    box-shadow: 0 2px 10px rgba(99, 102, 241, 0.4);
}

/* Movie Cards */
.movie-card {
    background: linear-gradient(180deg, rgba(30, 41, 59, 0.85) 0%, rgba(15, 23, 42, 0.92) 100%);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 16px;
    padding: 20px 14px 18px 14px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: center;
    text-align: center;
    min-height: 228px;
    position: relative;
    overflow: hidden;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4);
}

.movie-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #a855f7, #ec4899);
    opacity: 0.9;
}

.movie-card:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 20px 35px -5px rgba(99, 102, 241, 0.45);
    border-color: rgba(168, 85, 247, 0.6);
}

.card-top {
    width: 100%;
    display: flex;
    justify-content: center;
    margin-bottom: 10px;
}

.rank-pill {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.3), rgba(168, 85, 247, 0.3));
    color: #e0e7ff;
    border: 1px solid rgba(168, 85, 247, 0.45);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.6px;
    padding: 3px 11px;
    border-radius: 20px;
}

.movie-icon-box {
    width: 58px;
    height: 58px;
    border-radius: 14px;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.22), rgba(236, 72, 153, 0.22));
    border: 1px solid rgba(255, 255, 255, 0.16);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.85rem;
    margin: 8px 0 14px 0;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
}

.movie-card-title {
    color: #ffffff !important;
    font-size: 0.98rem;
    font-weight: 700;
    line-height: 1.35;
    margin-bottom: 12px;
    min-height: 40px;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.4);
}

.match-tag {
    font-size: 0.74rem;
    font-weight: 600;
    color: #4ade80;
    background: rgba(34, 197, 94, 0.16);
    border: 1px solid rgba(34, 197, 94, 0.35);
    border-radius: 6px;
    padding: 3px 10px;
}

/* Workflow Guide Steps */
.steps-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    margin-top: 1rem;
}

.step-card {
    background: rgba(15, 23, 42, 0.68);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 14px;
    padding: 24px 20px;
    text-align: center;
    transition: all 0.25s ease;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
}

.step-card:hover {
    transform: translateY(-4px);
    border-color: rgba(129, 140, 248, 0.4);
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.45);
}

.step-number {
    font-size: 0.75rem;
    font-weight: 700;
    color: #a5b4fc;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.step-heading {
    font-size: 1.02rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 8px;
}

.step-detail {
    font-size: 0.84rem;
    color: #94a3b8;
    line-height: 1.5;
    margin: 0;
}

/* Footer */
.app-footer {
    text-align: center;
    color: #94a3b8;
    font-size: 0.82rem;
    margin-top: 4rem;
    padding-top: 1.4rem;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
}
</style>
""".replace("__BG_IMAGE_DATA__", bg_image_base64)

st.markdown(custom_css, unsafe_allow_html=True)

# Hero Header
st.markdown(
    """
    <div class="hero-wrapper">
        <div class="hero-badge">🎬 AI-Powered Engine</div>
        <div class="hero-title">Movie Recommendation System</div>
        <div class="hero-desc">
            Discover your next favorite cinema experience using vector similarity and machine learning content analysis.
        </div>
        <div class="stats-row">
            <span class="stat-pill"><span class="stat-indicator"></span> 4,800+ Movies Indexed</span>
            <span class="stat-pill">⚡ Instant Cosine Similarity</span>
            <span class="stat-pill">🎯 Top 5 Best Matches</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Control Section
center_left, center_mid, center_right = st.columns([1, 10, 1])

with center_mid:
    st.markdown('<div class="control-card">', unsafe_allow_html=True)
    option = st.selectbox(
        "Search or select a movie from the database:",
        options=new_df["title"].values,
        index=0,
        help="Type to search through available movies",
    )
    recommend_clicked = st.button("✨ Discover Similar Movies", type="primary", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Results Section
if recommend_clicked:
    if option in new_df["title"].values:
        st.markdown(
            f"""
            <div class="spotlight-banner">
                <div>
                    <p class="spotlight-title">Top Recommendations for "{option}"</p>
                    <span class="spotlight-sub">Ranked by algorithmic tag and metadata proximity</span>
                </div>
                <span class="spotlight-badge">5 Matched Titles</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.spinner("Analyzing similarity vectors..."):
            recommendations = recommend(option)

        if recommendations:
            cols = st.columns(len(recommendations))
            for idx, rec in enumerate(recommendations):
                with cols[idx]:
                    st.markdown(
                        f"""
                        <div class="movie-card">
                            <div class="card-top">
                                <span class="rank-pill">RANK #{idx + 1}</span>
                            </div>
                            <div class="movie-icon-box">🎬</div>
                            <div class="movie-card-title">{rec}</div>
                            <span class="match-tag">High Match</span>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
        else:
            st.warning("No recommendations found for this title.")
    else:
        st.error("Selected title was not found in the dataset.")
else:
    # High-end Feature Walkthrough (Empty state)
    st.markdown(
        """
        <div class="steps-grid">
            <div class="step-card">
                <div class="step-number">Step 01</div>
                <div class="step-heading">Select a Movie</div>
                <p class="step-detail">Choose any movie title you enjoy from our extensive curated library above.</p>
            </div>
            <div class="step-card">
                <div class="step-number">Step 02</div>
                <div class="step-heading">Vector Matching</div>
                <p class="step-detail">Our model analyzes genres, plot keywords, cast, and director metadata.</p>
            </div>
            <div class="step-card">
                <div class="step-number">Step 03</div>
                <div class="step-heading">Instant Discovery</div>
                <p class="step-detail">Receive 5 highly relevant movie suggestions with ranking metrics.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Footer
st.markdown(
    """
    <div class="app-footer">
        CineMatch Engine &bull; Built with Streamlit & Scikit-Learn &bull; Content-Based Filtering
    </div>
    """,
    unsafe_allow_html=True,
)
