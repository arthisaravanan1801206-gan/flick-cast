import urllib.request
import json

# Test /api/presets
print("Testing GET /api/presets...")
req = urllib.request.Request("http://localhost:5000/api/presets")
with urllib.request.urlopen(req) as res:
    data = json.loads(res.read().decode('utf-8'))
    print("Presets API Success:", data["success"])
    print("Presets Count:", len(data["presets"]))

# Test POST /api/predict
print("\nTesting POST /api/predict...")
payload = {
    "title": "Interstellar",
    "genre": ["Sci-Fi", "Drama", "Adventure"],
    "director": "Christopher Nolan",
    "lead_cast": ["Matthew McConaughey", "Anne Hathaway"],
    "budget_millions": 165.0,
    "duration_minutes": 169,
    "plot_logline": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival."
}

req_predict = urllib.request.Request(
    "http://localhost:5000/api/predict",
    data=json.dumps(payload).encode('utf-8'),
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(req_predict) as res:
    result = json.loads(res.read().decode('utf-8'))
    print("Predict API Success:", result["success"])
    print("Predicted Rating:", result["prediction"]["predicted_rating"])
    print("Confidence:", result["prediction"]["confidence"])
    print("Justification:", result["prediction"]["analytical_justification"])
