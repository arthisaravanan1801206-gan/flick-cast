import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
from movie_model import MovieInput

# 1. Instantiate a single movie object using Pydantic
sample_movie = MovieInput(
    title="Inception",
    genre=["Sci-Fi", "Action", "Thriller"],
    director="Christopher Nolan",
    lead_cast=["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Elliot Page"],
    budget_millions=160.0,
    duration_minutes=148,
    plot_logline="A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O."
)

print("--- Single Movie Input Verification ---")
print(sample_movie.to_formatted_prompt())

# 2. Demonstrate processing a collection of movies using Pandas
movies_data = [
    {
        "title": "Inception",
        "genre": ["Sci-Fi", "Action"],
        "director": "Christopher Nolan",
        "lead_cast": ["Leonardo DiCaprio"],
        "budget_millions": 160,
        "duration_minutes": 148,
        "plot_logline": "Dream heist in subconscious minds."
    },
    {
        "title": "The Room",
        "genre": ["Drama"],
        "director": "Tommy Wiseau",
        "lead_cast": ["Tommy Wiseau", "Juliette Danielle"],
        "budget_millions": 6,
        "duration_minutes": 99,
        "plot_logline": "A successful banker's life unravels when his fiancée deceives him with his best friend."
    }
]

df = pd.DataFrame(movies_data)
print("\n--- Pandas DataFrame Loaded ---")
print(df[["title", "director", "budget_millions", "duration_minutes"]])
