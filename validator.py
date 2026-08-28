from movie_model import MovieInput, RatingPrediction


def validate_movie_input(movie: MovieInput) -> None:
    """Validates movie input metadata prior to API submission."""
    if not movie.title.strip():
        raise ValueError("Movie title cannot be empty.")
    if movie.budget_millions < 0:
        raise ValueError("Budget cannot be negative.")
    if movie.duration_minutes <= 0:
        raise ValueError("Duration must be greater than 0 minutes.")
    if not movie.genre:
        raise ValueError("At least one genre must be specified.")
    if not movie.lead_cast:
        raise ValueError("At least one lead cast member must be specified.")


def sanitize_rating_prediction(prediction: RatingPrediction) -> RatingPrediction:
    """Ensures rating is bounded within the valid IMDb 1.0 to 10.0 range."""
    prediction.predicted_rating = round(
        max(1.0, min(10.0, prediction.predicted_rating)), 1
    )
    return prediction
