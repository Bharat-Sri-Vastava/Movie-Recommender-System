# Movie Recommender System

A content-based movie recommendation system built with machine learning and served through a web interface. This project uses the TMDB (The Movie Database) dataset to recommend movies based on similarity metrics.

## Overview

The Movie Recommender System analyzes movie attributes like genres, keywords, cast, crew, and overview text to find and recommend similar movies. When a user selects a movie, the system returns the 5 most similar movies with their posters.

## Features

- **Content-Based Filtering**: Recommends movies based on movie attributes (genres, keywords, cast, directors, overview)
- **Cosine Similarity**: Uses cosine similarity to measure the similarity between movies
- **Web Interface**: User-friendly Streamlit frontend for easy movie selection and recommendations
- **Movie Posters**: Displays poster images for recommended movies fetched from TMDB API
- **Robust Error Handling**: Gracefully handles missing poster data

## Tech Stack

### Backend & Data Processing
- **Python**: Core programming language
- **Pandas**: Data manipulation and preprocessing
- **NumPy**: Numerical computations
- **Scikit-learn**: Machine learning (TfidfVectorizer, CountVectorizer, cosine_similarity)
- **NLTK**: Natural Language Processing (stemming with PorterStemmer)

### Frontend
- **Streamlit**: Interactive web application framework

### APIs
- **TMDB API**: Movie database and poster images

## Concepts Implemented

### 1. **Data Preprocessing**
   - Merging multiple data sources (movies and credits datasets)
   - Handling missing values (dropna)
   - Data cleaning and normalization

### 2. **Feature Engineering**
   - Converting JSON-like strings to lists using `ast.literal_eval()`
   - Extracting genres, keywords, cast (top 3), and directors from complex data structures
   - Removing spaces from text fields for better matching

### 3. **Text Processing**
   - **Stop Words Removal**: Removing common English words using CountVectorizer
   - **Stemming**: Using Porter Stemmer to reduce words to their root form
   - **Text Vectorization**: Converting text to numerical vectors using CountVectorizer
   - **Tag Creation**: Combining overview, genres, keywords, cast, and crew into a unified feature

### 4. **Similarity Computation**
   - **Cosine Similarity**: Calculating similarity between movie vectors
   - Returns a similarity matrix showing relationships between all movies

### 5. **Recommendation Algorithm**
   - Finds the input movie in the dataset
   - Calculates similarity scores with all other movies
   - Returns top 5 most similar movies

## Project Structure

```
mrs/
├── app.py                    # Streamlit frontend application
├── mov_rec_sys.ipynb        # Jupyter notebook with complete implementation
├── tmdb_5000_movies.csv     # Movie dataset
├── tmdb_5000_credits.csv    # Credits dataset
├── movies.pkl               # Pickled preprocessed movie data
├── similarity.pkl           # Pickled similarity matrix
└── README.md                # Project documentation
```

## Installation & Setup

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Install Dependencies

```bash
pip install pandas numpy scikit-learn nltk streamlit requests
```

### Additional Setup
Download required NLTK data (optional, used for stemming):
```bash
python -m nltk.downloader punkt
```

## Running the Application

### Start the Streamlit App

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Usage

1. The app loads a dropdown menu with all available movies
2. Select a movie from the list
3. Click the "Search" button
4. View the 5 recommended movies with their posters displayed in columns

## How It Works

### Data Processing Pipeline

1. **Data Loading**: Load movies and credits CSV files
2. **Merging**: Combine datasets on movie title
3. **Feature Selection**: Keep only relevant columns (title, overview, genres, keywords, cast, crew)
4. **Data Cleaning**: Remove null values and duplicates
5. **Feature Extraction**: Parse JSON strings to extract genres, keywords, top 3 cast members, and directors
6. **Text Cleaning**: Remove spaces, convert to lowercase
7. **Tag Creation**: Combine all features into a single tag field

### Similarity Computation

1. **Text Vectorization**: Convert tags to numerical vectors using CountVectorizer
2. **Stop Words Removal**: Remove common English words
3. **Stemming**: Reduce words to root form using Porter Stemmer
4. **Cosine Similarity**: Calculate similarity scores between all movie vectors
5. **Storage**: Save processed data and similarity matrix as pickle files

### Recommendation Process

1. **Search**: Find the selected movie in the dataset
2. **Retrieve**: Get similarity scores for that movie
3. **Sort**: Sort by similarity in descending order
4. **Select**: Pick top 5 most similar movies (excluding the input movie)
5. **Display**: Show recommendations with posters

## Dataset

- **Source**: TMDB (The Movie Database)
- **Movies File**: 5000 movies with metadata
- **Credits File**: Cast and crew information
- **Features Used**: Genres, keywords, overview, cast, directors

## API Usage

The app fetches movie posters from TMDB API:
```
https://api.themoviedb.org/3/movie/{movie_id}
https://image.tmdb.org/t/p/w500/{poster_path}
```

## Example Recommendations

When you search for "Prisoners", the system returns movies with similar themes, cast, or genres such as:
- Incendies
- Mystic River
- Gone Girl
- Killshot
- Insomnia

## Potential Enhancements

- Add collaborative filtering for hybrid recommendations
- Implement user ratings and feedback mechanism
- Add filters for genres, release year, and ratings
- Create user profiles to track preference history
- Deploy on cloud platforms (Heroku, AWS, GCP)
- Add more metadata like director, actor, production company filtering

## Troubleshooting

### Missing Posters
If some movies don't have poster images, the system displays a placeholder image instead of crashing.

### Movie Not Found
Ensure you're typing the movie name correctly. The search is case-insensitive but requires accurate spelling.

### API Errors
Check your internet connection and ensure TMDB API is accessible.

## Files Generated

- `movies.pkl`: Serialized DataFrame containing movie titles and processed tags
- `similarity.pkl`: Serialized cosine similarity matrix for quick recommendation lookup

## License

This project uses the TMDB database. Please refer to TMDB's terms of service for usage guidelines.

## Author

Created as a machine learning project demonstrating content-based recommendation systems.

---

**Enjoy discovering your next favorite movie!** 🎬
