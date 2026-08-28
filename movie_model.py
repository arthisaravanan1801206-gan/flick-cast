from typing import List, Optional
from pydantic import BaseModel, Field


class MovieInput(BaseModel):
    """Input metadata schema for a movie to evaluate."""
    title: str = Field(..., description="Movie title")
    genre: List[str] = Field(..., description="List of genres (e.g., ['Sci-Fi', 'Action'])")
    director: str = Field(..., description="Director name")
    lead_cast: List[str] = Field(..., description="Top lead actors/actresses")
    budget_millions: float = Field(..., description="Estimated production budget in USD millions")
    duration_minutes: int = Field(..., description="Runtime in minutes")
    plot_logline: str = Field(..., description="1-2 sentence plot summary")

    def to_formatted_prompt(self) -> str:
        """Format movie metadata into a clean text block for prompt injection."""
        return (
            f"Title: {self.title}\n"
            f"Genre(s): {', '.join(self.genre)}\n"
            f"Director: {self.director}\n"
            f"Lead Cast: {', '.join(self.lead_cast)}\n"
            f"Budget: ${self.budget_millions} Million USD\n"
            f"Duration: {self.duration_minutes} minutes\n"
            f"Plot Logline: {self.plot_logline}"
        )


class RatingPrediction(BaseModel):
    """Structured response schema returned by Gemini API."""
    predicted_rating: float = Field(
        ..., 
        description="Predicted IMDb rating from 1.0 to 10.0", 
        ge=1.0, 
        le=10.0
    )
    confidence: str = Field(..., description="Confidence level: High, Medium, or Low")
    analytical_justification: str = Field(
        ..., 
        description="Concise 2-3 sentence breakdown justifying the rating based on director history, cast draw, budget efficiency, and plot premise"
    )
    key_strengths: List[str] = Field(..., description="2-3 key positive factors driving the rating")
    key_risks: List[str] = Field(..., description="1-2 potential risks or weak spots")
