import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from movie_model import MovieInput
from predictor import MovieRatingPredictor

# Define test movie
test_movie = MovieInput(
    title="Dune: Part Two",
    genre=["Action", "Adventure", "Sci-Fi"],
    director="Denis Villeneuve",
    lead_cast=["Timothée Chalamet", "Zendaya", "Rebecca Ferguson"],
    budget_millions=190.0,
    duration_minutes=166,
    plot_logline="Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family."
)

print("--- Testing Movie Rating Predictor ---")
print(f"Movie: {test_movie.title} ({test_movie.director})\n")

predictor = MovieRatingPredictor()
result = predictor.predict(test_movie)

print("========================================")
print(f" Predicted IMDb Rating: {result.predicted_rating} / 10.0")
print(f" Confidence Level:     {result.confidence}")
print("========================================")
print(f"\nJustification:\n{result.analytical_justification}\n")
print("Key Strengths:")
for s in result.key_strengths:
    print(f"  + {s}")
print("\nKey Risks:")
for r in result.key_risks:
    print(f"  - {r}")
