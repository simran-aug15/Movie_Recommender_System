# 🎬 Movie Recommender System

A content-based movie recommendation web app built with **Python** and **Streamlit**. Enter a movie you like, and the app suggests similar movies based on content similarity (genres, cast, crew, keywords, overview).

## 🚀 Demo

Run locally with:

```bash
streamlit run app.py
```

## ✨ Features

- Search and select a movie from the dataset
- Get top 5 similar movie recommendations instantly
- Fetches and displays movie posters via the OMDB API
- Simple, interactive Streamlit UI

## 🛠️ Tech Stack

- **Python 3.x**
- **Streamlit** – web app interface
- **Pandas / NumPy** – data processing
- **Scikit-learn** – vectorization & cosine similarity for recommendations
- **Pickle** – for loading precomputed model/data files
- **OMDB API** – fetching movie posters and metadata

## 📂 Project Structure

```
movie-recommender-system/
│
├── app.py                  # Main Streamlit application
├── movie_dict.pkl          # Serialized movie data
├── similarity.pkl          # Precomputed similarity matrix
├── requirements.txt        # Python dependencies
└── README.md
```

## ⚙️ Installation

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/movie-recommender-system.git
   cd movie-recommender-system
   ```

2. Create a virtual environment (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Add your OMDB API key
   - Get a free API key from [themoviedb.org](https://www.themoviedb.org/documentation/api)
   - Add it inside `app.py` where the API request is made, or set it as an environment variable

5. Run the app
   ```bash
   streamlit run app.py
   ```

## 🧠 How It Works

1. Movie metadata (genres, cast, crew, keywords, overview) is combined into a single "tags" feature for each movie.
2. Text data is vectorized using **CountVectorizer** / **TF-IDF**.
3. **Cosine similarity** is computed between all movie vectors.
4. When a user selects a movie, the app looks up the most similar movies from the precomputed similarity matrix and displays them along with posters fetched from the TMDB API.

## 📊 Dataset

This project uses the [OMDB 5000 Movie Dataset](https://www.kaggle.com/tmdb/tmdb-movie-metadata) (movies and credits data).

## 📌 Future Improvements

- Add collaborative filtering for personalized recommendations
- Deploy on Streamlit Cloud / Heroku
- Add user ratings and reviews integration
- Improve UI/UX with more movie details

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
