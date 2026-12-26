import streamlit as st
import pickle
import pandas as pd
import requests
import socket
import gzip

socket.setdefaulttimeout(10)

st.set_page_config(
    page_title="CineMatch — Content-Based Movie Recommender",
    page_icon="🎬",
    layout="wide",
)

API_KEY = st.secrets["TMDB_API_KEY"]

# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------
@st.cache_data
def load_data():
    movie_dict = pickle.load(open("movie_dict.pkl", "rb"))
    movies = pd.DataFrame(movie_dict)
    with gzip.open("similarity_compressed.pkl.gz", "rb") as f:
        similarity = pickle.load(f)
    return movies, similarity


movies, similarity = load_data()


# ---------------------------------------------------------------------------
# TMDB helpers
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def fetch_movie_details(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
        response = requests.get(url, timeout=10)
        data = response.json()

        poster_path = data.get("poster_path")
        poster = "https://image.tmdb.org/t/p/w500" + poster_path if poster_path else None

        overview = data.get("overview") or "No description available."
        if len(overview) > 110:
            overview = overview[:107].rsplit(" ", 1)[0] + "…"

        genres = [g["name"].upper() for g in data.get("genres", [])][:2]
        rating = data.get("vote_average")
        year = (data.get("release_date") or "")[:4]

        return {
            "poster": poster,
            "overview": overview,
            "genres": genres,
            "rating": f"{rating:.1f}" if rating else "N/A",
            "year": year or "—",
        }
    except Exception:
        return {
            "poster": None,
            "overview": "No description available.",
            "genres": [],
            "rating": "N/A",
            "year": "—",
        }


def get_movie_id(title):
    return movies[movies["title"] == title].iloc[0].movie_id


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]

    results = []
    for i, score in movies_list:
        row = movies.iloc[i]
        details = fetch_movie_details(row.movie_id)
        details["title"] = row.title
        details["match"] = max(1, round(score * 100))
        results.append(details)
    return results


PLACEHOLDER = "https://placehold.co/500x750/1a1a24/6b6b78?text=No+Poster"

# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(1100px 500px at 8% -5%, rgba(124, 58, 90, 0.18), transparent 60%),
            radial-gradient(900px 500px at 100% 15%, rgba(190, 90, 40, 0.10), transparent 55%),
            #0a0a10;
    }

    #MainMenu, footer, header {visibility: hidden;}
    .block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1180px; }

    /* ---------- Header ---------- */
    .cm-logo-row { display: flex; align-items: center; gap: 14px; }
    .cm-logo-box {
        width: 46px; height: 46px; border-radius: 12px;
        background: linear-gradient(145deg, #f6b74a, #e08a2c);
        display: flex; align-items: center; justify-content: center;
        font-size: 22px; flex-shrink: 0;
        box-shadow: 0 4px 16px rgba(230, 150, 40, 0.35);
    }
    .cm-title { font-family: 'Bebas Neue', sans-serif; font-size: 32px; color: #f5f4f2;
        letter-spacing: 1px; line-height: 1; margin: 0; }
    .cm-subtitle { font-size: 11px; letter-spacing: 3px; color: #8b8b96; margin-top: 3px; }
    .cm-index-badge {
        border: 1px solid rgba(255,255,255,0.12); background: rgba(255,255,255,0.03);
        color: #b7b7c2; font-size: 13px; padding: 9px 18px; border-radius: 999px;
        display: inline-block; float: right; margin-top: 8px;
    }

    /* ---------- Hero card ---------- */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #121219;
        border: 1px solid rgba(255,255,255,0.08) !important;
        border-radius: 20px;
    }
    .cm-eyebrow {
        display: inline-flex; align-items: center; gap: 6px;
        background: rgba(240, 169, 58, 0.10); color: #f0a93a;
        border: 1px solid rgba(240, 169, 58, 0.25);
        font-size: 12px; font-weight: 600; letter-spacing: 1.5px;
        padding: 6px 14px; border-radius: 999px; margin-bottom: 18px;
    }
    .cm-hero-heading {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 46px; line-height: 1.02; color: #f5f4f2;
        letter-spacing: 0.5px; margin: 0 0 16px 0;
    }
    .cm-hero-desc { color: #97979f; font-size: 15px; line-height: 1.6; max-width: 480px; margin-bottom: 4px; }

    /* ---------- Selected preview ---------- */
    .cm-selected-card {
        display: flex; gap: 16px; background: rgba(255,255,255,0.025);
        border: 1px solid rgba(255,255,255,0.07); border-radius: 16px; padding: 14px;
        height: 100%;
    }
    .cm-selected-poster { position: relative; width: 96px; height: 140px; flex-shrink: 0; border-radius: 10px; overflow: hidden; }
    .cm-selected-poster img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .cm-mini-badge {
        position: absolute; top: 6px; font-size: 10px; font-weight: 700; color: #fff;
        background: rgba(0,0,0,0.55); padding: 2px 6px; border-radius: 6px; backdrop-filter: blur(2px);
    }
    .cm-mini-year { left: 6px; }
    .cm-mini-rating { right: 6px; color: #f0a93a; }
    .cm-selected-label { font-size: 10px; letter-spacing: 2px; color: #7a7a84; margin-bottom: 4px; }
    .cm-selected-title { font-family: 'Bebas Neue', sans-serif; font-size: 22px; color: #f5f4f2; letter-spacing: 0.5px; line-height: 1.1; }
    .cm-selected-meta { color: #f0a93a; font-size: 13px; margin: 4px 0 8px 0; }
    .cm-selected-overview { color: #9a9aa4; font-size: 13px; line-height: 1.5; }

    /* ---------- Section heading ---------- */
    .cm-section-heading { color: #f5f4f2; font-size: 20px; font-weight: 700; margin: 42px 0 18px 2px; }

    /* ---------- Recommendation cards ---------- */
    .cm-card { margin-bottom: 6px; }
    .cm-poster-wrap {
        position: relative; width: 100%; aspect-ratio: 2 / 3; border-radius: 14px;
        overflow: hidden; border: 1px solid rgba(255,255,255,0.07);
        background: #17171f;
    }
    .cm-poster-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .cm-poster-overlay {
        position: absolute; left: 0; right: 0; bottom: 0; padding: 14px 12px 12px 12px;
        background: linear-gradient(180deg, transparent, rgba(0,0,0,0.85) 65%);
    }
    .cm-poster-overlay .t { font-family: 'Bebas Neue', sans-serif; font-size: 19px; color: #fff; letter-spacing: 0.3px; line-height: 1.05; }
    .cm-poster-overlay .g { font-size: 10px; letter-spacing: 1px; color: #c7c7cf; margin-top: 3px; }
    .cm-card-title { color: #f0f0f2; font-size: 14.5px; font-weight: 600; margin-top: 10px; }
    .cm-card-meta { color: #7a7a84; font-size: 12.5px; margin-top: 2px; }
    .cm-card-meta b { color: #f0a93a; font-weight: 600; }

    .cm-empty-state { color: #7a7a84; font-size: 14px; text-align: center; padding: 40px 0 8px 0; }

    /* ---------- Streamlit widget overrides ---------- */
    div.stButton > button {
        background: linear-gradient(145deg, #f6b74a, #e08a2c) !important;
        color: #201200 !important; font-weight: 700 !important; border: none !important;
        border-radius: 12px !important; padding: 0.6rem 1.4rem !important;
        box-shadow: 0 6px 18px rgba(230, 150, 40, 0.25) !important;
    }
    div.stButton > button:hover { filter: brightness(1.06); }

    /* ---------- Movie dropdown ---------- */
    div[data-baseweb="select"] > div {
        background: #17171f !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 12px !important;
        color: #e8e8ec !important;
    }

    /* ---------- Filter text field ---------- */
    div[data-testid="stTextInput"] div[data-baseweb="input"],
    div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
        background: #17171f !important;
        border-radius: 12px !important;
    }
    div[data-testid="stTextInput"] div[data-baseweb="input"] {
        border: 1px solid rgba(255,255,255,0.10) !important;
    }
    div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
        border-color: #f0a93a !important;
    }
    .stTextInput input {
        background: transparent !important;
        color: #e8e8ec !important;
        -webkit-text-fill-color: #e8e8ec !important;
        caret-color: #f0a93a !important;
    }
    .stTextInput input::placeholder {
        color: #6b6b76 !important;
        -webkit-text-fill-color: #6b6b76 !important;
    }
    label { color: #9a9aa4 !important; font-size: 13px !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
h_left, h_right = st.columns([3, 2])
with h_left:
    st.markdown(
        """
        <div class="cm-logo-row">
            <div class="cm-logo-box">🎬</div>
            <div>
                <p class="cm-title">CINEMATCH</p>
                <div class="cm-subtitle">CONTENT-BASED MOVIE RECOMMENDER</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with h_right:
    st.markdown(
        f"""<div class="cm-index-badge">{len(movies)} titles indexed · cosine similarity</div>""",
        unsafe_allow_html=True,
    )

st.write("")

# ---------------------------------------------------------------------------
# Hero / selection card
# ---------------------------------------------------------------------------
with st.container(border=True):
    st.markdown('<div style="padding: 30px 34px;">', unsafe_allow_html=True)
    col_form, col_preview = st.columns([1.3, 1], gap="large")

    with col_form:
        st.markdown('<div class="cm-eyebrow">✨ Top 5 similar picks</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="cm-hero-heading">PICK ONE MOVIE.<br>DISCOVER FIVE YOU\'LL LOVE NEXT.</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="cm-hero-desc">Every title is vectorised from its genres, themes, and creative '
            "signals. We score the whole catalogue with cosine similarity and surface the closest "
            "matches instantly.</p>",
            unsafe_allow_html=True,
        )
        st.write("")

        query = st.text_input("Filter", placeholder="Filter the catalogue...", label_visibility="collapsed")
        all_titles = sorted(movies["title"].values)
        filtered_titles = [t for t in all_titles if query.lower() in t.lower()] if query else all_titles
        if not filtered_titles:
            filtered_titles = all_titles

        sel_col, btn_col = st.columns([2, 1])
        with sel_col:
            selected_movie_name = st.selectbox(
                "Movie", filtered_titles, label_visibility="collapsed"
            )
        with btn_col:
            recommend_clicked = st.button("Recommend", use_container_width=True)

    with col_preview:
        sel_details = fetch_movie_details(get_movie_id(selected_movie_name))
        poster_url = sel_details["poster"] or PLACEHOLDER
        genre_line = " · ".join(sel_details["genres"]) if sel_details["genres"] else "—"
        st.markdown(
            f"""
            <div class="cm-selected-card">
                <div class="cm-selected-poster">
                    <img src="{poster_url}" />
                    <div class="cm-mini-badge cm-mini-year">{sel_details['year']}</div>
                    <div class="cm-mini-badge cm-mini-rating">★ {sel_details['rating']}</div>
                </div>
                <div>
                    <div class="cm-selected-label">SELECTED</div>
                    <div class="cm-selected-title">{selected_movie_name}</div>
                    <div class="cm-selected-meta">★ {sel_details['rating']} · {sel_details['year']}</div>
                    <div class="cm-selected-overview">{sel_details['overview']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Recommendations
# ---------------------------------------------------------------------------
if recommend_clicked:
    st.markdown(
        f'<div class="cm-section-heading">Because you picked {selected_movie_name}</div>',
        unsafe_allow_html=True,
    )

    with st.spinner("Finding similar movies..."):
        results = recommend(selected_movie_name)

    cols = st.columns(5, gap="medium")
    for col, movie in zip(cols, results):
        poster_url = movie["poster"] or PLACEHOLDER
        genre_line = " · ".join(movie["genres"]) if movie["genres"] else ""
        with col:
            st.markdown(
                f"""
                <div class="cm-card">
                    <div class="cm-poster-wrap">
                        <img src="{poster_url}" />
                        <div class="cm-mini-badge cm-mini-year">{movie['year']}</div>
                        <div class="cm-mini-badge cm-mini-rating">★ {movie['rating']}</div>
                        <div class="cm-poster-overlay">
                            <div class="t">{movie['title']}</div>
                            <div class="g">{genre_line}</div>
                        </div>
                    </div>
                    <div class="cm-card-title">{movie['title']}</div>
                    <div class="cm-card-meta"><b>{movie['match']}% match</b> · {movie['year']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
else:
    st.markdown(
        '<div class="cm-empty-state">Select a movie and hit <b style="color:#f0a93a;">Recommend</b> '
        "to see your top 5 matches.</div>",
        unsafe_allow_html=True,
    )