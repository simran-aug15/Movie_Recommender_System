import streamlit as st
import pickle
import pandas as pd
import requests

# OMDb API key
API_KEY = "961c2841"
# Fetch poster from OMDb
def fetch_poster(movie_title):
    url = f"https://www.omdbapi.com/?t={movie_title}&apikey={API_KEY}"
    data = requests.get(url).json()
    print(data)
    if data.get("Response") == "True":
        return data.get("Poster")
    else:
        return None

# Example:  new_df[new_df['title']=='Batman Begins'].index[0] = gives 119 index value of movie
# This function is for recommendation of movies
def recommend(movie):
     movie_index=movies[movies['title']==movie].index[0]   # Same as example this works
     distances=similarity[movie_index]   # This will give the distance between the movies
     movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]  # We will use this where we are telling we donot want to sort on 1st number but we want to sort on the basis of 2ndnumber
     recommended_movies=[]   # Empty list
     recommended_posters=[]   #Empty list
     for i in movies_list:
            movie_title=movies.iloc[i[0]].title            
            recommended_movies.append(movie_title)
            recommended_posters.append(fetch_poster(movie_title))#fetch poster from API
            print(recommended_movies)
     return recommended_movies,recommended_posters     

# Import the dataset and display as the dataframe
movies_dict=pickle.load(open('movies_dict.pkl','rb'))  
movies=pd.DataFrame(movies_dict)   


# Import dataset
similarity=pickle.load(open('similarity.pkl','rb')) 
st.title("Movie Recommender System")


#Created a selection box 
selected_movie_name=st.selectbox("Select a Movie 🎬🎬 ",movies['title'].values)

#Button for recommendation
if st.button("Recommend"):
    movie_names,movie_posters=recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(movie_names[0])
        st.image(movie_posters[0])

    with col2:
        st.text(movie_names[1])
        st.image(movie_posters[1])

    with col3:
        st.text(movie_names[2])
        st.image(movie_posters[2])

    with col4:
        st.text(movie_names[3])
        st.image(movie_posters[3])

    with col5:
        st.text(movie_names[4])
        st.image(movie_posters[4])
   