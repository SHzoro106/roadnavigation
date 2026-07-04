let map;
let routeLayer;

document.addEventListener("DOMContentLoaded", function() {
    map = L.map('map').setView([30.3165, 78.0322], 7);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap'
    }).addTo(map);
});

async function findRoute() {
    try {
        let start = document.getElementById("start").value.trim();
        let end = document.getElementById("end").value.trim();
        
        if (!start || !end) {
            alert("Please enter both start and destination locations.");
            return;
        }

        start = start.charAt(0).toUpperCase() + start.slice(1).toLowerCase();
        end = end.charAt(0).toUpperCase() + end.slice(1).toLowerCase();

        console.log("Requesting route:", {start, end});

        const response = await fetch("http://127.0.0.1:5000/shortest-path", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ start, end })
        });

        const data = await response.json();
        
        if (!response.ok || data.error) {
            throw new Error(data.error || "Failed to fetch route");
        }

        document.getElementById("result").innerText = 
            `Shortest Path: ${data.path.join(" → ")} | Distance: ${data.distance} km`;
        
        drawPath(data.path);
        
    } catch (error) {
        console.error("Route error:", error);
        alert(`Error: ${error.message}`);
    }
}

function drawPath(path) {
    if (routeLayer) {
        map.removeLayer(routeLayer);
    }

    const coordinates = {
        "Dehradun": [30.3165, 78.0322], "Haridwar": [29.9457, 78.1642],
        "Rishikesh": [30.0869, 78.2676], "Mussoorie": [30.4590, 78.0642],
        "Roorkee": [29.8543, 77.8880], "Nainital": [29.3919, 79.4542],
        "Haldwani": [29.2196, 79.5120], "Bhimtal": [29.3432, 79.5630],
        "Pithoragarh": [29.5829, 80.2183], "Ramnagar": [29.3926, 79.1283],
        "Ranikhet": [29.6426, 79.4322], "Kotdwar": [29.7460, 78.5326],
        "Lansdowne": [29.8364, 78.6868], "Delhi": [28.7041, 77.1025],
        "Tehri": [30.3839, 78.4809], "Dhanaulti": [30.4556, 78.2723],
        "Almora": [29.5973, 79.6609], "Pantnagar": [29.0500, 79.5167],
        "Jim Corbett": [29.5324, 78.9419], "Champawat": [29.3358, 80.0786],
        "Munsiyari": [30.0690, 80.2386]
    };

    const latLngs = path.map(city => coordinates[city]).filter(coord => coord !== null);

    routeLayer = L.polyline(latLngs, { color: 'red', weight: 5, opacity: 0.7 }).addTo(map);
    map.fitBounds(routeLayer.getBounds());
}
