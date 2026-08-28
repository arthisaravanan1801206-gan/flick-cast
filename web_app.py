import os
import sys
import warnings

# Suppress minor SDK warnings in log output
warnings.filterwarnings("ignore")

# Ensure UTF-8 output on Windows console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

from movie_model import MovieInput
from predictor import MovieRatingPredictor
from validator import validate_movie_input, sanitize_rating_prediction

app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)

# Initialize AI Predictor Engine
predictor = MovieRatingPredictor()

PRESET_MOVIES = [
    {
        "id": "oppenheimer",
        "title": "Oppenheimer",
        "genre": ["Biography", "Drama", "History"],
        "director": "Christopher Nolan",
        "lead_cast": ["Cillian Murphy", "Emily Blunt", "Matt Damon"],
        "budget_millions": 100.0,
        "duration_minutes": 180,
        "plot_logline": "The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb."
    },
    {
        "id": "dune2",
        "title": "Dune: Part Two",
        "genre": ["Action", "Adventure", "Sci-Fi"],
        "director": "Denis Villeneuve",
        "lead_cast": ["Timothée Chalamet", "Zendaya", "Rebecca Ferguson"],
        "budget_millions": 190.0,
        "duration_minutes": 166,
        "plot_logline": "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family."
    },
    {
        "id": "spiderverse",
        "title": "Spider-Man: Across the Spider-Verse",
        "genre": ["Animation", "Action", "Adventure"],
        "director": "Joaquim Dos Santos, Kemp Powers",
        "lead_cast": ["Shameik Moore", "Hailee Steinfeld", "Oscar Isaac"],
        "budget_millions": 100.0,
        "duration_minutes": 140,
        "plot_logline": "Miles Morales catapults across the Multiverse, where he encounters a team of Spider-People charged with protecting its very existence."
    },
    {
        "id": "morbius",
        "title": "Morbius",
        "genre": ["Action", "Adventure", "Horror"],
        "director": "Daniel Espinosa",
        "lead_cast": ["Jared Leto", "Matt Smith", "Adria Arjona"],
        "budget_millions": 75.0,
        "duration_minutes": 104,
        "plot_logline": "Biochemist Michael Morbius tries to cure himself of a rare blood disease, but he inadvertently infects himself with a form of vampirism."
    }
]


@app.route("/")
def index():
    """Serves the main Flick Cast Web Application UI."""
    return render_template("index.html")


@app.route("/api/presets", methods=["GET"])
def get_presets():
    """Returns pre-loaded movie metadata for fast one-click testing."""
    return jsonify({"success": True, "presets": PRESET_MOVIES})


@app.route("/api/predict", methods=["POST"])
def predict_rating():
    """API endpoint to receive movie metadata and return AI IMDb rating prediction."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "error": "No JSON payload provided."}), 400

        # Build MovieInput object
        movie = MovieInput(
            title=str(data.get("title", "")).strip(),
            genre=data.get("genre", []) if isinstance(data.get("genre"), list) else [g.strip() for g in str(data.get("genre", "")).split(",") if g.strip()],
            director=str(data.get("director", "")).strip(),
            lead_cast=data.get("lead_cast", []) if isinstance(data.get("lead_cast"), list) else [c.strip() for c in str(data.get("lead_cast", "")).split(",") if c.strip()],
            budget_millions=float(data.get("budget_millions", 0)),
            duration_minutes=int(data.get("duration_minutes", 0)),
            plot_logline=str(data.get("plot_logline", "")).strip()
        )

        # Validate input
        validate_movie_input(movie)

        # Predict using Gemini AI
        prediction = predictor.predict(movie)
        prediction = sanitize_rating_prediction(prediction)

        return jsonify({
            "success": True,
            "movie": {
                "title": movie.title,
                "director": movie.director,
                "genre": movie.genre,
                "lead_cast": movie.lead_cast,
                "budget_millions": movie.budget_millions,
                "duration_minutes": movie.duration_minutes,
                "plot_logline": movie.plot_logline
            },
            "prediction": {
                "predicted_rating": prediction.predicted_rating,
                "confidence": prediction.confidence,
                "analytical_justification": prediction.analytical_justification,
                "key_strengths": prediction.key_strengths,
                "key_risks": prediction.key_risks
            }
        })

    except ValueError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": f"Rating Prediction Error: {str(e)}"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"\n============================================================")
    print(f" 🎬 FLICK CAST WEB APPLICATION IS RUNNING!")
    print(f" 🌐 Open your web browser at: http://localhost:{port}")
    print(f"============================================================\n")
    app.run(host="0.0.0.0", port=port, debug=False)
