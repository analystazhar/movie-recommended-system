import streamlit as st
import pickle
import pandas as pd
def recommend(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distances=similarity[movie_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    movie_recommended=[]
    for i in movies_list:
        movie_recommended.append(movies.iloc[i[0]].title)
    return movie_recommended
    
movies_dict=pickle.load(open("movie_dict.pkl","rb"))
movies=pd.DataFrame(movies_dict)

similarity =pickle.load(open("similarity.pkl","rb")) 
st.title("Movie Recommended System")

# Create a selectbox
selected_movie = st.selectbox(
    "Choose a movie:",   # label shown above the box
    movies['title'].values            # options
)
if st.button("recommend"):
    recommendations=recommend(selected_movie)
    for i in recommendations:
        st.write(i)