// Flick Cast Frontend JavaScript Application

let presetsData = {};

// Fetch presets on load
document.addEventListener("DOMContentLoaded", async () => {
    try {
        const response = await fetch("/api/presets");
        const data = await response.json();
        if (data.success) {
            data.presets.forEach(p => {
                presetsData[p.id] = p;
            });
            // Auto-load first preset (Oppenheimer)
            loadPreset("oppenheimer");
        }
    } catch (err) {
        console.error("Failed to load presets:", err);
    }
});

function loadPreset(presetId) {
    const movie = presetsData[presetId];
    if (!movie) return;

    // Update active button state
    document.querySelectorAll(".btn-preset").forEach(btn => btn.classList.remove("active"));
    const activeBtn = Array.from(document.querySelectorAll(".btn-preset")).find(btn => btn.getAttribute("onclick")?.includes(presetId));
    if (activeBtn) activeBtn.classList.add("active");

    // Populate form fields
    document.getElementById("title").value = movie.title;
    document.getElementById("director").value = movie.director;
    document.getElementById("genre").value = movie.genre.join(", ");
    document.getElementById("lead_cast").value = movie.lead_cast.join(", ");
    document.getElementById("budget_millions").value = movie.budget_millions;
    document.getElementById("duration_minutes").value = movie.duration_minutes;
    document.getElementById("plot_logline").value = movie.plot_logline;
}

async function handleFormSubmit(event) {
    event.preventDefault();

    const title = document.getElementById("title").value.trim();
    const director = document.getElementById("director").value.trim();
    const genre = document.getElementById("genre").value.split(",").map(s => s.trim()).filter(Boolean);
    const lead_cast = document.getElementById("lead_cast").value.split(",").map(s => s.trim()).filter(Boolean);
    const budget_millions = parseFloat(document.getElementById("budget_millions").value);
    const duration_minutes = parseInt(document.getElementById("duration_minutes").value, 10);
    const plot_logline = document.getElementById("plot_logline").value.trim();

    const payload = {
        title,
        director,
        genre,
        lead_cast,
        budget_millions,
        duration_minutes,
        plot_logline
    };

    // UI state transitions
    showLoading();

    try {
        const response = await fetch("/api/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (data.success) {
            renderResults(data.movie, data.prediction);
        } else {
            alert(`Error: ${data.error}`);
            showPlaceholder();
        }
    } catch (err) {
        alert(`Network Error: ${err.message}`);
        showPlaceholder();
    }
}

function showLoading() {
    document.getElementById("result-placeholder").classList.add("hidden");
    document.getElementById("result-card").classList.add("hidden");
    document.getElementById("loading-state").classList.remove("hidden");
}

function showPlaceholder() {
    document.getElementById("loading-state").classList.add("hidden");
    document.getElementById("result-card").classList.add("hidden");
    document.getElementById("result-placeholder").classList.remove("hidden");
}

function renderResults(movie, prediction) {
    document.getElementById("loading-state").classList.add("hidden");
    document.getElementById("result-placeholder").classList.add("hidden");

    // Fill Score Header
    document.getElementById("res-score").innerText = prediction.predicted_rating.toFixed(1);
    document.getElementById("res-title").innerText = movie.title;
    document.getElementById("res-director").innerHTML = `<i class="fa-solid fa-video"></i> ${movie.director}`;

    // Confidence Tag
    const confElem = document.getElementById("res-confidence");
    confElem.innerText = `${prediction.confidence} Confidence`;
    confElem.className = `confidence-tag ${prediction.confidence.toLowerCase()}`;

    // Analytical Justification
    document.getElementById("res-justification").innerText = prediction.analytical_justification;

    // Key Strengths List
    const strengthsUl = document.getElementById("res-strengths");
    strengthsUl.innerHTML = "";
    (prediction.key_strengths || []).forEach(s => {
        const li = document.createElement("li");
        li.innerText = s;
        strengthsUl.appendChild(li);
    });

    // Key Risks List
    const risksUl = document.getElementById("res-risks");
    risksUl.innerHTML = "";
    (prediction.key_risks || []).forEach(r => {
        const li = document.createElement("li");
        li.innerText = r;
        risksUl.appendChild(li);
    });

    // Reveal Result Card
    document.getElementById("result-card").classList.remove("hidden");
}
