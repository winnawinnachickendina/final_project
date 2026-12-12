import pandas as pd
import streamlit as st
import plotly.express as px

# Title
st.title("IMDb Ratings by Genre and Decade")
st.caption("Choose a decade and genre to compare the IMDb ratings.")

# Load the dataset
movies = pd.read_csv("imdb_top_1000.csv")
movies["Released_Year"] = pd.to_numeric(movies["Released_Year"], errors="coerce")

# Organize the data more
genre_movies = movies.explode("Genre")
genre_movies["Genre"] = genre_movies["Genre"].str.split(",")
genre_movies = genre_movies.explode("Genre")
genre_movies["Genre"] = genre_movies["Genre"].str.strip()
genre_movies["Decade"] = (genre_movies["Released_Year"] // 10) * 10

# Make the dropdown boxes
decade = st.selectbox("Decade", sorted(genre_movies["Decade"].dropna().astype(int).unique()))
genre = st.selectbox("Genre", sorted(genre_movies["Genre"].unique()))

# Filter movies by the selected decade and genre.
results = genre_movies[
    (genre_movies["Decade"] == decade) &
    (genre_movies["Genre"] == genre)
]

# Show average rating for the selected decade and genre
average_rating = results["IMDB_Rating"].mean()
st.metric("Average IMDb Rating", round(average_rating, 2))

# Scatterplot
fig = px.scatter(results, 
                 x="Series_Title", 
                 y="IMDB_Rating", 
                 title="IMDb Ratings")
st.plotly_chart(fig)

# Results as a table
st.write(results)