# Movie Recommendation System

## Project Overview
This project implements an Item-Based Collaborative Filtering Movie Recommendation System using Python and Machine Learning.

The system recommends similar movies based on user rating patterns using Cosine Similarity.

## Dataset
- Dataset: MovieLens 100K
- Total Ratings: 100,000
- Unique Users: 943
- Unique Movies: 1,682

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

## Machine Learning Techniques
- Exploratory Data Analysis (EDA)
- User-Movie Interaction Matrix
- Item-Based Collaborative Filtering
- Cosine Similarity

## Project Workflow
1. Downloaded and loaded the MovieLens dataset.
2. Explored ratings and movie information.
3. Merged ratings with movie titles.
4. Created a User-Movie Interaction Matrix.
5. Calculated movie similarity using Cosine Similarity.
6. Built a movie recommendation function.
7. Visualized movie similarities using a heatmap.
8. Tested recommendations with multiple movies.

## Sample Recommendations

**Input: Toy Story (1995)**
- Star Wars (1977)
- Return of the Jedi (1983)
- Independence Day (ID4) (1996)
- Rock, The (1996)
- Mission: Impossible (1996)

**Input: Star Wars (1977)**
- Return of the Jedi (1983)
- Raiders of the Lost Ark (1981)
- Empire Strikes Back, The (1980)
- Toy Story (1995)
- Godfather, The (1972)

## Limitations
- Cold Start Problem for new users and movies.
- Does not consider movie genres or descriptions.
- Popular movies may dominate recommendations.
- Similarity matrix requires more memory as the dataset grows.

## Future Improvements
- User-Based Collaborative Filtering.
- Hybrid Recommendation System.
- Genre-based recommendations.
- Streamlit web application.

## Project Type
Machine Learning | Recommendation Systems | Collaborative Filtering

**Note:** This is an educational project built using the MovieLens 100K dataset.
