import pandas as pd
import streamlit as st
import plotly.express as px

# Title
st.title("IMDb Ratings by Genre and Decade")
st.write("Choose a decade and genre to compare the IMDb ratings.")

# Load the dataset
movies = pd.read_file("final_project/imdb_top_1000.csv")

# Organize the data more
genre_movies = movies.explode("Genre")
genre_movies["Decade"] = (genre_movies["Year"] // 10) * 10

# Make the dropdown boxes
decade = st.selectbox("Decade", sorted(genre_movies["Decade"].unique()))
genre = st.selectbox("Genre", sorted(genre_movies["Genre"].unique()))

# Scatterplot
fig = px.scatter(results, x="Series_Title", y="IMDB_Rating", title="IMDb Ratings")
st.plotly_chart(fig)

# Results table
st.write(results)
