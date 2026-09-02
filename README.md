# 🎬 Movie Recommendation System

A content-based movie recommendation system built with Python and Streamlit that recommends the **top 5 similar movies** based on a user's selected movie.

The application uses precomputed movie similarity data and integrates with the **TMDB API** to dynamically retrieve movie posters, providing an interactive recommendation experience.

---

## 📌 Overview

Recommendation systems are widely used by streaming platforms to help users discover relevant content.

This project demonstrates a **content-based recommendation system** that identifies movies similar to a selected movie using precomputed similarity scores. Recommendations are presented through a simple **Streamlit web application**, with posters retrieved dynamically from TMDB.

---

## ✨ Features

- 🎬 Select a movie from the available movie collection
- 🤖 Generate the **Top 5 similar movie recommendations**
- 🧠 Similarity-based recommendation logic
- 🖼️ Fetch movie posters dynamically using the TMDB API
- ⚡ Uses compressed similarity data to reduce storage requirements
- 🌐 Fast, interactive, and user-friendly Streamlit UI
- 🛡️ Handles API failures and missing posters with fallback images

---

## 🏗️ How It Works

The recommendation pipeline follows these steps:

```text
User selects a movie
        ↓
Find selected movie in the movie dataset
        ↓
Retrieve its similarity scores
        ↓
Rank movies based on similarity
        ↓
Select Top 5 recommendations
        ↓
Fetch movie posters from TMDB API
        ↓
Display recommendations in Streamlit
```

---

## 🗂️ Project Structure

```text
movie-recommender-streamlit/
├── app.py                        # Streamlit application and recommendation logic
├── movie_dict.pkl                # Serialized movie metadata
├── similarity_compressed.pkl.gz  # Compressed precomputed similarity matrix
├── requirements.txt              # Python dependencies
├── .gitattributes
└── README.md
```

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Requests (TMDB API calls)
- Pickle / Gzip (loading precomputed data)
- Content-Based Recommendation System

---

## 💡 Key Technical Highlights

- Implemented a **content-based recommendation system** using precomputed movie similarity scores.
- Developed an interactive **Streamlit UI** for movie selection and recommendations.
- Integrated the **TMDB REST API** to dynamically retrieve movie posters.
- Used **Pickle and Gzip** to efficiently store and load precomputed movie data and similarity information.
- Added **API request timeouts and fallback handling** for unavailable posters and API failures.

---

## ▶️ How to Run Locally

### Step 1 — Clone the Repository

```bash
git clone https://github.com/<your-username>/movie-recommender-streamlit.git
cd movie-recommender-streamlit
```

### Step 2 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Add Your TMDB API Key

This app calls the TMDB API to fetch movie posters, so you'll need your own API key ([get one free here](https://www.themoviedb.org/settings/api)).

**Do not hardcode your key in `app.py`.** Instead, use Streamlit secrets:

1. Create a file at `.streamlit/secrets.toml`:
   ```toml
   TMDB_API_KEY = "your_api_key_here"
   ```
2. Update `app.py` to read it via:
   ```python
   API_KEY = st.secrets["TMDB_API_KEY"]
   ```
3. Make sure `.streamlit/secrets.toml` is listed in `.gitignore` so it's never committed.

### Step 4 — Run the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## ⚠️ Notes

- Poster fallback images are served via a placeholder image service; if a poster occasionally fails to load, this is expected behavior for missing or unavailable posters.
- The similarity matrix is stored in gzip-compressed pickle format (`.pkl.gz`) and decompressed in memory at runtime.

---

