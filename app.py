import streamlit as st
import pandas as pd
import urllib.parse

st.set_page_config(page_title="Smart Dining Pune", page_icon="🌿", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Serif+Display&display=swap');

* { font-family: 'DM Sans', sans-serif; }

/* ── MAIN: soft blue-white background, pastel blue accent only ── */
.stApp {
    background-color: #eef2f7;
    color: #1e1e2e;
}

/* ── SIDEBAR: blue and white ── */
[data-testid="stSidebar"] {
    background-color: #d6ebf5;
    border-right: 2px solid #aed4e6;
}
[data-testid="stSidebar"] label {
    color: #3a6a7a !important;
    font-size: 11px;
    letter-spacing: 1px;
    font-weight: 600;
}
[data-testid="stSelectbox"] > div > div {
    background-color: #ffffff !important;
    border: 1.5px solid #aed4e6 !important;
    border-radius: 10px !important;
    color: #1e1e2e !important;
}
[data-testid="stSlider"] > div > div > div > div {
    background-color: #5a8fa3 !important;
}
[data-testid="stButton"] > button {
    background-color: #5a8fa3;
    color: #ffffff;
    border: none;
    border-radius: 25px;
    width: 100%;
    letter-spacing: 1.5px;
    font-size: 12px;
    font-weight: 600;
    padding: 12px;
    transition: all 0.3s ease;
}
[data-testid="stButton"] > button:hover {
    background-color: #3d7a91;
    color: #ffffff;
}
h1, h2, h3 { color: #1e1e2e !important; }

/* ── HERO ── */
.hero-tag {
    font-size: 11px;
    color: #5a8fa3;
    letter-spacing: 3px;
    font-weight: 600;
    margin-bottom: 12px;
    text-transform: uppercase;
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: 52px;
    font-weight: 400;
    color: #1e1e2e;
    line-height: 1.15;
    margin: 0 0 16px 0;
}
.hero-sub {
    font-size: 15px;
    color: #5a7a8a;
    margin: 0 0 6px 0;
    font-weight: 300;
}
.hero-divider {
    height: 2px;
    background: linear-gradient(90deg, #aed4e6, #eef2f7);
    margin: 32px 0;
    border: none;
    border-radius: 2px;
}

/* ── CARDS: white + blue accent only ── */
.rest-card {
    background: #ffffff;
    border: 1.5px solid #c8dff0;
    border-radius: 18px;
    padding: 24px 28px;
    margin-bottom: 16px;
    transition: box-shadow 0.3s ease, transform 0.2s ease;
    border-left: 5px solid #aed4e6;
}
.rest-card:hover {
    box-shadow: 0 6px 24px rgba(90,143,163,0.15);
    transform: translateY(-2px);
}
.rest-rank { font-size: 11px; color: #9bbdcc; letter-spacing: 2px; margin-bottom: 6px; font-weight: 600; }
.rest-name { font-family: 'DM Serif Display', serif; font-size: 22px; color: #1e1e2e; margin: 0 0 4px 0; }
.rest-location { font-size: 13px; color: #7a9aaa; margin: 0 0 14px 0; }
.rest-cuisine {
    display: inline-block;
    background: #d6ebf5;
    color: #3a6a7a;
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 11px;
    letter-spacing: 1px;
    margin-bottom: 18px;
    border: 1px solid #aed4e6;
    font-weight: 500;
}
.metrics-row { display: flex; gap: 10px; margin-bottom: 18px; }
.metric-box {
    flex: 1;
    background: #d6ebf5;
    border: 1.5px solid #aed4e6;
    border-radius: 12px;
    padding: 10px 12px;
    text-align: center;
}
.metric-label { font-size: 9px; color: #5a8fa3; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 4px; font-weight: 600; }
.metric-value { font-size: 18px; font-weight: 600; color: #1e1e2e; }
.metric-value.blue { color: #3a7a9a; }
.nav-btn {
    display: inline-block;
    background: #eef2f7;
    color: #5a8fa3;
    border: 1.5px solid #aed4e6;
    border-radius: 20px;
    padding: 8px 18px;
    font-size: 12px;
    letter-spacing: 1px;
    text-decoration: none;
    font-weight: 500;
    transition: all 0.2s ease;
}
.nav-btn:hover { background: #5a8fa3; color: #ffffff; border-color: #5a8fa3; }

/* ── BEST CARD: deep blue ── */
.best-card {
    background: linear-gradient(135deg, #2c4a5a 0%, #1e3a4a 100%);
    border-radius: 22px;
    padding: 36px 40px;
    margin-bottom: 32px;
    border: 2px solid #aed4e6;
    box-shadow: 0 8px 32px rgba(90,143,163,0.2);
}
.best-tag { font-size: 10px; color: #aed4e6; letter-spacing: 3px; text-transform: uppercase; margin-bottom: 10px; font-weight: 600; }
.best-name { font-family: 'DM Serif Display', serif; font-size: 36px; color: #f0f8ff; margin: 0 0 6px 0; font-weight: 400; }
.best-loc { font-size: 13px; color: #aed4e6; margin-bottom: 28px; }
.best-metrics { display: flex; gap: 14px; margin-bottom: 28px; }
.best-metric {
    flex: 1;
    background: rgba(174,212,230,0.15);
    border: 1.5px solid rgba(174,212,230,0.3);
    border-radius: 14px;
    padding: 16px;
    text-align: center;
}
.best-metric-label { font-size: 9px; color: #aed4e6; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 8px; font-weight: 600; }
.best-metric-value { font-size: 24px; font-weight: 600; color: #f0f8ff; }
.best-nav-btn {
    display: inline-block;
    background: #aed4e6;
    color: #1e3a4a;
    border-radius: 25px;
    padding: 12px 28px;
    font-size: 13px;
    letter-spacing: 1px;
    text-decoration: none;
    font-weight: 600;
}
.best-nav-btn:hover { background: #c8e8f8; }

/* ── STAT BOXES: all blue tones ── */
.stat-box {
    background: #ffffff;
    border: 2px solid #aed4e6;
    border-radius: 16px;
    padding: 28px;
    text-align: center;
}
.stat-label { font-size: 10px; color: #5a8fa3; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 10px; font-weight: 600; }
.stat-value { font-family: 'DM Serif Display', serif; font-size: 38px; color: #1e1e2e; font-weight: 400; }

/* ── MISC ── */
.section-label { font-size: 10px; color: #9bbdcc; letter-spacing: 3px; text-transform: uppercase; margin-bottom: 20px; font-weight: 600; }
.no-results { text-align: center; padding: 80px 20px; color: #9bbdcc; }
.footer { text-align: center; padding: 32px 0 16px; color: #9bbdcc; font-size: 11px; letter-spacing: 2px; }
.footer a { color: #5a8fa3; text-decoration: none; }
.gh-btn {
    display: block;
    text-align: center;
    padding: 11px;
    background: #5a8fa3;
    color: #ffffff !important;
    border-radius: 20px;
    font-size: 12px;
    letter-spacing: 1px;
    text-decoration: none;
    margin-top: 24px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
}
.gh-btn:hover { background: #3d7a91; }
</style>
""", unsafe_allow_html=True)


# ── LOAD & CLEAN DATA ────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv('zomato_outlet_final.csv', encoding='latin-1')
    df['rest_name'] = df['rest_name'].str.replace(r'\r\r\n\s*\.\.\.', '', regex=True).str.strip()
    df['cost'] = df['cost'].str.replace('Rs. ', '').str.replace(',', '').str.strip()
    df['cost'] = pd.to_numeric(df['cost'], errors='coerce')
    df['dine_reviews'] = df['dine_reviews'].str.extract(r'(\d+)').astype(float)
    df = df.dropna(subset=['dine_rating', 'cost'])
    df['value_score'] = (df['dine_rating'] / (df['cost'] / 100)).round(2)
    return df

df = load_data()

all_locations = sorted(df['loc'].dropna().unique().tolist())
all_cuisines = sorted(set(
    c.strip()
    for cuisines in df['cuisine'].dropna()
    for c in cuisines.split(',')
    if c.strip()
))

def maps_url(name, location):
    query = urllib.parse.quote(f"{name} {location} Pune")
    return f"https://www.google.com/maps/search/?api=1&query={query}"

def render_card(row, rank):
    name    = row['rest_name']
    loc     = row['loc']
    cuisine = row['cuisine'].strip().strip(',').split(',')[0].strip()
    rating  = row['dine_rating']
    cost    = int(row['cost'])
    score   = row['value_score']
    gmap    = maps_url(name, loc)
    st.markdown(f"""
    <div class="rest-card">
        <p class="rest-rank">NO. {rank:02d}</p>
        <p class="rest-name">{name}</p>
        <p class="rest-location">📍 {loc}</p>
        <span class="rest-cuisine">{cuisine}</span>
        <div class="metrics-row">
            <div class="metric-box">
                <div class="metric-label">Rating</div>
                <div class="metric-value">⭐ {rating}</div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Cost for 2</div>
                <div class="metric-value">₹{cost}</div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Value Score</div>
                <div class="metric-value blue">{score}</div>
            </div>
        </div>
        <a href="{gmap}" target="_blank" class="nav-btn">🗺 Navigate</a>
    </div>
    """, unsafe_allow_html=True)

def render_best_card(row):
    name   = row['rest_name']
    loc    = row['loc']
    rating = row['dine_rating']
    cost   = int(row['cost'])
    score  = row['value_score']
    gmap   = maps_url(name, loc)
    st.markdown(f"""
    <div class="best-card">
        <p class="best-tag">🏆 Best Value Pick</p>
        <p class="best-name">{name}</p>
        <p class="best-loc">📍 {loc}</p>
        <div class="best-metrics">
            <div class="best-metric">
                <div class="best-metric-label">Rating</div>
                <div class="best-metric-value">⭐ {rating}</div>
            </div>
            <div class="best-metric">
                <div class="best-metric-label">Cost for 2</div>
                <div class="best-metric-value">₹{cost}</div>
            </div>
            <div class="best-metric">
                <div class="best-metric-label">Value Score</div>
                <div class="best-metric-value">{score}</div>
            </div>
        </div>
        <a href="{gmap}" target="_blank" class="best-nav-btn">🗺 Open in Google Maps</a>
    </div>
    """, unsafe_allow_html=True)


# ── SIDEBAR ──────────────────────────────────────────────────────────────────
st.sidebar.markdown("""
<div style="padding: 8px 0 20px 0;">
    <p style="font-size:10px; color:#3a6a7a; letter-spacing:3px; margin:0; text-transform:uppercase; font-weight:700;">🌿 Smart Dining</p>
    <p style="font-size:13px; color:#5a8fa3; margin:6px 0 0 0; font-weight:400;">Set your preferences</p>
</div>
<hr style="border:none; border-top:2px solid #aed4e6; margin-bottom:20px;">
""", unsafe_allow_html=True)

st.sidebar.markdown("<p style='color:#3a6a7a; font-size:10px; letter-spacing:2px; text-transform:uppercase; font-weight:700;'>📍 Area</p>", unsafe_allow_html=True)
location = st.sidebar.selectbox("", all_locations, label_visibility="collapsed")

st.sidebar.markdown("<p style='color:#3a6a7a; font-size:10px; letter-spacing:2px; text-transform:uppercase; margin-top:14px; font-weight:700;'>🍴 Cuisine</p>", unsafe_allow_html=True)
cuisine = st.sidebar.selectbox(" ", all_cuisines, label_visibility="collapsed")

st.sidebar.markdown("<p style='color:#3a6a7a; font-size:10px; letter-spacing:2px; text-transform:uppercase; margin-top:14px; font-weight:700;'>💰 Max Budget for 2 (₹)</p>", unsafe_allow_html=True)
max_budget = st.sidebar.slider("", 100, 5000, 500, step=100, label_visibility="collapsed")

st.sidebar.markdown("<p style='color:#3a6a7a; font-size:10px; letter-spacing:2px; text-transform:uppercase; margin-top:14px; font-weight:700;'>⭐ Minimum Rating</p>", unsafe_allow_html=True)
min_rating = st.sidebar.slider(" ", 3.0, 5.0, 3.8, step=0.1, label_visibility="collapsed")

st.sidebar.markdown("<hr style='border:none; border-top:2px solid #aed4e6; margin:20px 0;'>", unsafe_allow_html=True)
find = st.sidebar.button("Find Restaurants")

st.sidebar.markdown("""
<a href="https://github.com/swaralimunkampalli-blip/" target="_blank" class="gh-btn">⭐ &nbsp; GitHub</a>
""", unsafe_allow_html=True)


# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="padding: 48px 0 24px 0;">
    <p class="hero-tag">🌿 Smart Dining Pune</p>
    <h1 class="hero-title">Zomato Value-for-money Restaurant Finder.</h1>
    <p class="hero-sub">No more scrolling zomato for 20 mins!</p>
    <p class="hero-sub">Filtered by your budget, area and taste.</p>
</div>
<hr class="hero-divider">
""", unsafe_allow_html=True)


# ── RESULTS ──────────────────────────────────────────────────────────────────
if find:
    filtered = df[df['loc'].str.contains(location, case=False, na=False)]
    filtered = filtered[filtered['cuisine'].str.contains(cuisine, case=False, na=False)]
    filtered = filtered[filtered['cost'] <= max_budget]
    filtered = filtered[filtered['dine_rating'] >= min_rating]
    filtered = filtered.sort_values('value_score', ascending=False)
    result   = filtered[['rest_name', 'loc', 'cuisine', 'dine_rating', 'cost', 'value_score']].head(5)

    if len(result) == 0:
        st.markdown("""
        <div class="no-results">
            <p style="font-size:40px;">🍃</p>
            <p style="font-size:15px; color:#5a8fa3;">No restaurants found.<br>Try loosening your filters a bit.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        render_best_card(result.iloc[0])
        st.markdown("<p class='section-label'>All Recommendations</p>", unsafe_allow_html=True)
        for rank, (_, row) in enumerate(result.iterrows(), 1):
            render_card(row, rank)
else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""<div class="stat-box"><div class="stat-label">Restaurants</div><div class="stat-value">5,433</div></div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class="stat-box"><div class="stat-label">Areas in Pune</div><div class="stat-value">80+</div></div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class="stat-box"><div class="stat-label">Cuisines</div><div class="stat-value">50+</div></div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; margin-top:64px; color:#9bbdcc;">
        <p style="font-size:13px; letter-spacing:2px; text-transform:uppercase;">Use the filters on the left to get started 🌿</p>
    </div>
    """, unsafe_allow_html=True)


# ── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<hr class="hero-divider" style="margin-top:48px;">
<div class="footer">
    Built by &nbsp;<a href="https://github.com/swaralimunkampalli-blip/">Swarali</a>
    &nbsp;·&nbsp; Data: Zomato Pune
</div>
""", unsafe_allow_html=True)
