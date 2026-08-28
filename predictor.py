import os
import sys
import warnings

# Suppress minor SDK warnings in CLI output
warnings.filterwarnings("ignore")

from dotenv import load_dotenv
from google import genai
from google.genai import types

from movie_model import MovieInput, RatingPrediction

# Load environment variables
load_dotenv()


class MovieRatingPredictor:
    """Core AI engine that communicates with Gemini to predict movie IMDb ratings."""

    def __init__(self, api_key: str = None, model_name: str = "gemini-3.6-flash"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not set.")
        
        self.client = genai.Client(api_key=self.api_key)
        self.model_name = model_name

        self.system_instruction = (
            "You are a veteran film critic, box-office analyst, and cinema data scientist. "
            "Your task is to predict the IMDb user rating (scale 1.0 to 10.0) for a film based strictly "
            "on its metadata (budget, genre, director track record, lead cast appeal, runtime, and logline). "
            "Be objective, analytical, and fair. Evaluate director historical performance, cast chemistry/draw, "
            "budget efficiency vs expectations, and story premise depth. Return structured JSON matching the requested schema."
        )

    def predict(self, movie: MovieInput) -> RatingPrediction:
        """Sends movie metadata to Gemini and parses the structured response."""
        prompt = (
            f"Analyze the following film metadata and predict its expected IMDb user rating:\n\n"
            f"{movie.to_formatted_prompt()}"
        )

        config = types.GenerateContentConfig(
            system_instruction=self.system_instruction,
            temperature=0.2,  # Low temperature for analytical precision & consistency
            response_mime_type="application/json",
            response_schema=RatingPrediction,
        )

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config,
            )

            # Modern google-genai SDK provides parsed pydantic object in response.parsed
            if hasattr(response, 'parsed') and response.parsed is not None:
                return response.parsed
            
            # Fallback parsing if needed
            return RatingPrediction.model_validate_json(response.text)

        except Exception as e:
            raise RuntimeError(f"Gemini API Rating Prediction Failed: {e}")
