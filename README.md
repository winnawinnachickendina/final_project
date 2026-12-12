# Final Project

## Project Description
I love watching movies and I like learning about them, so I decided to make my project about them. I liked how we worked with an IMDb dataset briefly in class and wanted to work more with this topic, so I have decided to make my project based on another IMDb dataset that I found on this website called Kaggle. This interests me because I want to know more about the highly ranked movies over time and so this project is just for my own knowledge as well, so I can find my next watches after I code this. I used Streamlit to display the outputs in an interactive way for the user. The user would be able to choose a decade and genre as the input. Then, my project would output the average rating of the movies given the criteria chosen, a scatterplot of the ratings of the individual movies, and the table that shows the same data underneath it.

## How to run it
To be able to run my project, you would have to install the required packages:

```bash
python -m pip install pandas streamlit plotly
```

Then start the application:

```bash
cd /workspaces/final_project
streamlit run maincode.py
```

## Data sources
The data source of this project is an IMDb dataset from a website called Kaggle when I searched up "top 1000 movies in the past 10 years dataset". The dataset is titled "IMDb Top 1000 Movies Dataset (Ratings, Cast, Genre)" and it goes beyond the past decade. However, it gives certain details about the individual movies like movie title, release year, genre, IMDb rating, runtime, director, cast, and poster link. This is helpful for reaching the output of this project. I was able to use this dataset by downloading it as a CSV. The project uses a Kaggle-hosted CSV containing the IMDb Top 1000 movies. 

## AI use statement
I used AI to understand how to run it because I know what packages I want imported, but I did not know how to run the code properly on my own, so that is also what I included in the "How to run it" section. 

I also referenced the other codes from class for how to set the foundation for my code because I knew I wanted dropdown boxes and a scatterplot and table as an output. I needed help knowing how to organize the dataset to support how I wanted the output to come out. That goes for things like trying to separate movies when they are under multiple genres, organizing the years in a way that it could be condensed by decades, and other organizational means to polish the code in ways that I was not too familiar in doing on my own. 

When testing my code out, I did come across some errors like formatting how to load the data, which I quickly resolved. I also came across keyerrors regarding year and I resolved that by asking copilot. 

I also needed help understanding what "Save its output in a format suitable for downstream use" meant from the syllabus project section, so it helped me with that. I also needed help with handling, so it did make some changes to work around my code to include how to handle errors.

Overall, I had solid understanding of how to construct the code by mainly referencing the sixth chapter that talked about visualization because that is the main part of my project. 