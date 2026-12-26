# 🎬 Movie Recommendation System

A **content-based movie recommendation system** built with **Python and Streamlit** that recommends the **Top 5 similar movies** based on a user's selected movie.

The application uses precomputed movie similarity data and integrates with the **TMDB API** to dynamically retrieve movie posters, creating an interactive and user-friendly recommendation experience.


## 📌 Overview

Recommendation systems are widely used by streaming platforms to help users discover movies relevant to their interests.

This project demonstrates a **content-based recommendation approach** where movies are recommended based on precomputed similarity scores. Users can select a movie from the available collection, and the application returns the **Top 5 most similar movies**, along with their posters retrieved dynamically from TMDB.

The application is deployed using **Streamlit Community Cloud**.

---

## ✨ Features

* 🎬 Select a movie from the available movie collection
* 🤖 Generate the **Top 5 similar movie recommendations**
* 🧠 Content-based similarity recommendation logic
* 🖼️ Dynamically retrieve movie posters using the **TMDB API**
* ⚡ Use compressed similarity data to reduce storage requirements
* 🌐 Interactive and user-friendly Streamlit interface
* 🛡️ Handle API failures and unavailable posters with fallback images
* ☁️ Deployed on Streamlit Community Cloud

---

## 🏗️ How It Works

The recommendation pipeline follows these steps:

```text
User selects a movie
        ↓
Find selected movie in the movie dataset
        ↓
Retrieve its precomputed similarity scores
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
│
├── app.py                        # Streamlit application and recommendation logic
├── movie_dict.pkl                # Serialized movie metadata
├── similarity_compressed.pkl.gz  # Compressed precomputed similarity data
├── requirements.txt              # Python dependencies
├── .gitattributes
└── README.md
```

> The `.streamlit/secrets.toml` file is intentionally excluded from the repository because it contains the TMDB API key.

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Pandas**
* **Requests**
* **TMDB REST API**
* **Pickle**
* **Gzip**
* **Content-Based Recommendation**

---

## 💡 Key Technical Highlights

* Implemented a **content-based recommendation system** using precomputed movie similarity scores.
* Built an interactive **Streamlit web application** for movie selection and recommendations.
* Integrated the **TMDB REST API** to dynamically retrieve movie posters.
* Used **Pickle and Gzip compression** to efficiently store and load movie similarity data.
* Added **API request timeouts and fallback handling** for unavailable posters and API failures.
* Used **Streamlit Secrets** to securely manage the TMDB API key during deployment.

---

## ▶️ How to Run Locally

### Step 1 — Clone the Repository

```bash
git clone https://github.com/rabia020/movie-recommender-streamlit.git
cd movie-recommender-streamlit
```

### Step 2 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Add Your TMDB API Key

The application uses the TMDB API to retrieve movie posters, so you need a TMDB API key.

You can obtain one from:

https://www.themoviedb.org/settings/api

**Do not hardcode your API key in `app.py`.**

Create the following file:

```text
.streamlit/secrets.toml
```

Add:

```toml
TMDB_API_KEY = "your_api_key_here"
```

The application reads the key using:

```python
API_KEY = st.secrets["TMDB_API_KEY"]
```

Make sure the following is included in `.gitignore`:

```gitignore
.streamlit/secrets.toml
```

This prevents your API key from being committed to GitHub.

### Step 4 — Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## ☁️ Streamlit Cloud Deployment

The application is deployed using **Streamlit Community Cloud**.

When deploying your own copy, add the following secret in the Streamlit Cloud app settings:

```toml
TMDB_API_KEY = "your_api_key_here"
```

The API key should **not** be uploaded to GitHub.

---

## ⚠️ Notes

* Movie posters are retrieved dynamically from TMDB.
* A fallback image is displayed when a poster is unavailable or the API request fails.
* The similarity data is stored in gzip-compressed pickle format (`.pkl.gz`) and loaded into memory when the application runs.
* The TMDB API key is managed through Streamlit Secrets rather than being stored in the source code.

---

## 🔗 Project Links

**GitHub Repository:**
https://github.com/rabia020/movie-recommender-streamlit

**Live Demo:**
[Try the Movie Recommendation System Live](https://movie-recommender-app-qu9udexetdakz9ihyjmuaa.streamlit.app/)

---

## 👩‍💻 Author

**Rabia Haq**

BS Computer Science | AI & Data Projects
