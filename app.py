import streamlit as st
import pickle
import requests

def fetch_poster(movie_id):
    response = requests.get('https://api.themoviedb.org/3/movie/{}?api_key=b5fda9ec32eda7aa2fd6df2f030b0bbf&language=en-US'.format(movie_id))
    data = response.json()
    if data.get('poster_path'):
        return "https://image.tmdb.org/t/p/w500/"+data['poster_path']
    else:
        return "https://via.placeholder.com/500x750?text=No+Poster"

def recommend(movie):
    matches = movies_list[movies_list['title'].str.contains(movie, case=False, na=False)]
    if matches.empty:
        print("Movie not found! Check spelling or try full title.")
        return
    
    movie_index = matches.index[0]
    distances = similarity[movie_index]
    sorted_movies = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    
    recommended_movies = []
    recommended_movies_posters = []
    for i in sorted_movies:
        movie_id=movies_list.iloc[i[0]].movie_id
        recommended_movies.append(movies_list.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies,recommended_movies_posters

movies_list = pickle.load(open('movies.pkl','rb'))
movies_titles = movies_list['title'].values

similarity=pickle.load(open('similarity.pkl','rb'))

st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    'Search for a movie',
    movies_titles)

if st.button('Search'):
    names,posters = recommend(selected_movie_name)
    col1,col2,col3,col4,col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])