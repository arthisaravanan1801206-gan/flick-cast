# Flick Cast: AI Movie Rating Predictor 🎬🍿

An AI-powered web application using Google Gemini 3.6 Flash to analyze film metadata (budget, runtime, genre, director, lead cast, plot logline) and predict its IMDb user rating (1.0–10.0 scale) along with analytical justifications, key strengths, and potential risks.

## Features
- **Cinematic Web Interface**: Sleek dark mode glassmorphism UI with one-click presets, dynamic score dial, confidence badges, and factor cards.
- **REST API Backend**: Built with Python & Flask (`/api/presets`, `/api/predict`).
- **Pydantic Data Schemas**: Strict typing for input metadata and structured API JSON responses.
- **Gemini Structured Output**: Uses `response_mime_type="application/json"` and `response_schema` with low temperature (`0.2`).

## Setup & Launching the Website

1. **Install Dependencies**:
   ```powershell
   .\venv\Scripts\pip.exe install -r requirements.txt
   ```

2. **Set Environment Variable**:
   Create a `.env` file with your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **Launch the Web Application**:
   ```powershell
   .\venv\Scripts\python.exe web_app.py
   ```

4. **Open in Browser**:
   Open **http://localhost:5000** in any browser!

## Project File Structure
- `main.py`: Interactive Terminal User Interface (CLI).
- `predictor.py`: Gemini AI rating engine utilizing Structured Outputs.
- `movie_model.py`: Pydantic data schemas (`MovieInput`, `RatingPrediction`).
- `validator.py`: Input validation & rating range sanitization.
- `test_connection.py`: Verification script for API connection.
- `test_data_model.py`: Data structure verification script.
- `test_predictor.py`: Engine test runner script.
