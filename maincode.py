import pandas as pd
import streamlit as st
import plotly.express as px

# Title
st.title("IMDb Ratings by Genre and Decade")
st.caption("Choose a decade and genre to compare the IMDb ratings.")

# Load the dataset
try:
    movies = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    st.error("The dataset file could not be found.")
    st.stop()
except pd.errors.EmptyDataError:
    st.error("The dataset file is empty.")
    st.stop()

required_columns = {"Released_Year", "Genre", "Series_Title", "IMDB_Rating"}
missing_columns = required_columns.difference(movies.columns)
if missing_columns:
    st.error(f"The dataset is missing columns: {', '.join(sorted(missing_columns))}")
    st.stop()

movies["Released_Year"] = pd.to_numeric(movies["Released_Year"], errors="coerce")
movies["IMDB_Rating"] = pd.to_numeric(movies["IMDB_Rating"], errors="coerce")

# Organize the data more
genre_movies = movies.explode("Genre")
genre_movies["Genre"] = genre_movies["Genre"].str.split(",")
genre_movies = genre_movies.explode("Genre")
genre_movies["Genre"] = genre_movies["Genre"].str.strip()
genre_movies["Decade"] = (genre_movies["Released_Year"] // 10) * 10

try:
    genre_movies.to_csv("genre_movies_processed.csv", index=False)
except OSError as error:
    st.error(f"The processed CSV could not be saved: {error}")
    st.stop()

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
st.metric(
    "Average IMDb Rating",
    "N/A" if pd.isna(average_rating) else round(average_rating, 2),
)

# Scatterplot
fig = px.scatter(results, 
                 x="Series_Title", 
                 y="IMDB_Rating", 
                 title="IMDb Ratings")
st.plotly_chart(fig)

# Results as a table
st.write(results)

# Download button for filtered results
st.download_button(
    "Download filtered results as CSV",
    data=results.to_csv(index=False),
    file_name=f"{decade}s_{genre.lower().replace(' ', '_')}_movies.csv",
    mime="text/csv",
)