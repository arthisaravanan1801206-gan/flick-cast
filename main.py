import sys
import os

# Ensure UTF-8 output on Windows console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from movie_model import MovieInput, RatingPrediction
from predictor import MovieRatingPredictor
from validator import validate_movie_input, sanitize_rating_prediction

PRESET_MOVIES = [
    MovieInput(
        title="Oppenheimer",
        genre=["Biography", "Drama", "History"],
        director="Christopher Nolan",
        lead_cast=["Cillian Murphy", "Emily Blunt", "Matt Damon"],
        budget_millions=100.0,
        duration_minutes=180,
        plot_logline="The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb."
    ),
    MovieInput(
        title="Dune: Part Two",
        genre=["Action", "Adventure", "Sci-Fi"],
        director="Denis Villeneuve",
        lead_cast=["Timothée Chalamet", "Zendaya", "Rebecca Ferguson"],
        budget_millions=190.0,
        duration_minutes=166,
        plot_logline="Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family."
    ),
    MovieInput(
        title="Morbius",
        genre=["Action", "Adventure", "Horror"],
        director="Daniel Espinosa",
        lead_cast=["Jared Leto", "Matt Smith", "Adria Arjona"],
        budget_millions=75.0,
        duration_minutes=104,
        plot_logline="Biochemist Michael Morbius tries to cure himself of a rare blood disease, but he inadvertently infects himself with a form of vampirism."
    )
]


def display_banner():
    print("=" * 60)
    print("      🎬 FLICK CAST: AI MOVIE RATING PREDICTOR 🍿")
    print("=" * 60)
    print(" Predict IMDb ratings & get deep analytical justifications")
    print(" Powered by Google Gemini 3.6 Flash")
    print("=" * 60)


def print_prediction_result(movie: MovieInput, result: RatingPrediction):
    print("\n" + "─" * 60)
    print(f" 🎥 MOVIE: {movie.title.upper()} ({movie.director})")
    print("─" * 60)
    print(f" ⭐ Predicted IMDb Rating : {result.predicted_rating:.1f} / 10.0")
    print(f" 🎯 Confidence Level      : {result.confidence}")
    print("─" * 60)
    print(" 📌 ANALYTICAL JUSTIFICATION:")
    print(f"    {result.analytical_justification}")
    print("\n ✨ KEY STRENGTHS:")
    for s in result.key_strengths:
        print(f"    [+] {s}")
    print("\n ⚠️ KEY RISKS / WEAKNESSES:")
    for r in result.key_risks:
        print(f"    [-] {r}")
    print("─" * 60 + "\n")


def evaluate_movie(predictor: MovieRatingPredictor, movie: MovieInput):
    try:
        validate_movie_input(movie)
        print(f"\n[AI ANALYZING] Processing metadata for '{movie.title}'...")
        prediction = predictor.predict(movie)
        prediction = sanitize_rating_prediction(prediction)
        print_prediction_result(movie, prediction)
    except Exception as e:
        print(f"\n[ERROR] Could not complete rating evaluation: {e}\n")


def get_custom_movie_input() -> MovieInput:
    print("\n--- Enter Custom Movie Metadata ---")
    title = input("Movie Title: ").strip()
    director = input("Director: ").strip()
    genres_raw = input("Genres (comma-separated, e.g. Action, Sci-Fi): ").strip()
    genres = [g.strip() for g in genres_raw.split(",") if g.strip()]
    cast_raw = input("Lead Cast (comma-separated, e.g. Tom Cruise, Zendaya): ").strip()
    cast = [c.strip() for c in cast_raw.split(",") if c.strip()]
    
    while True:
        try:
            budget = float(input("Budget (in USD Millions, e.g. 150): ").strip())
            break
        except ValueError:
            print("Invalid budget number. Please enter a valid number.")

    while True:
        try:
            duration = int(input("Duration (in minutes, e.g. 120): ").strip())
            break
        except ValueError:
            print("Invalid duration number. Please enter a whole number.")

    plot = input("Plot Logline (1-2 sentences): ").strip()

    return MovieInput(
        title=title,
        genre=genres,
        director=director,
        lead_cast=cast,
        budget_millions=budget,
        duration_minutes=duration,
        plot_logline=plot
    )


def main():
    display_banner()

    try:
        predictor = MovieRatingPredictor()
    except Exception as e:
        print(f"[FATAL ERROR] Initialization failed: {e}")
        return

    while True:
        print("\nMain Menu:")
        print(" [1] Select a Preset Movie to Predict")
        print(" [2] Enter Custom Movie Metadata")
        print(" [3] Exit")
        
        choice = input("\nSelect an option (1-3): ").strip()

        if choice == "1":
            print("\nSelect a Preset Movie:")
            for idx, m in enumerate(PRESET_MOVIES, 1):
                print(f"  {idx}. {m.title} ({', '.join(m.genre)}) - Dir: {m.director}")
            
            sub_choice = input(f"\nSelect a movie (1-{len(PRESET_MOVIES)}): ").strip()
            if sub_choice.isdigit() and 1 <= int(sub_choice) <= len(PRESET_MOVIES):
                movie = PRESET_MOVIES[int(sub_choice) - 1]
                evaluate_movie(predictor, movie)
            else:
                print("Invalid selection.")

        elif choice == "2":
            custom_movie = get_custom_movie_input()
            evaluate_movie(predictor, custom_movie)

        elif choice == "3":
            print("\nThank you for using Flick Cast! Goodbye! 🎬🍿\n")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
