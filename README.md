# 🗺️ Road Navigation System

A web-based road navigation system that finds the shortest path between cities in Uttarakhand, India using **Dijkstra's algorithm**. The route is visualized on an interactive map powered by **Leaflet.js**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Backend-green?logo=flask)
![Leaflet](https://img.shields.io/badge/Leaflet.js-Map-brightgreen?logo=leaflet)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Shortest Path Calculation** — Uses Dijkstra's algorithm to compute the optimal route between two cities.
- **Interactive Map** — Displays the route on an OpenStreetMap-based Leaflet map with polyline visualization.
- **21 Cities Supported** — Covers major cities and towns across Uttarakhand including Dehradun, Nainital, Mussoorie, Rishikesh, and more.
- **REST API** — Flask-powered backend exposing a `/shortest-path` endpoint.

## 🏙️ Supported Cities

| Region | Cities |
|--------|--------|
| **Garhwal** | Dehradun, Haridwar, Rishikesh, Mussoorie, Roorkee, Tehri, Dhanaulti, Kotdwar, Lansdowne |
| **Kumaon** | Nainital, Haldwani, Bhimtal, Almora, Ranikhet, Pithoragarh, Ramnagar, Pantnagar, Champawat, Munsiyari |
| **Others** | Delhi, Jim Corbett |

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/roadnavigation.git
   cd roadnavigation
   ```

2. **Install dependencies**
   ```bash
   pip install flask flask-cors
   ```

3. **Start the server**
   ```bash
   python server.py
   ```

4. **Open the app**

   Open `index.html` in your browser (or serve it via a local HTTP server).

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | HTML, CSS, JavaScript |
| **Map** | Leaflet.js + OpenStreetMap |
| **Backend** | Python Flask |
| **Algorithm** | Dijkstra's Shortest Path |

## 📡 API Reference

### `POST /shortest-path`

**Request Body:**
```json
{
  "start": "Dehradun",
  "end": "Nainital"
}
```

**Response:**
```json
{
  "path": ["Dehradun", "Haridwar", "Kotdwar", "Ramnagar", "Ranikhet", "Nainital"],
  "distance": 262
}
```

## 📁 Project Structure

```
roadnavigation/
├── index.html      # Frontend UI
├── style.css       # Styling
├── script.js       # Frontend logic & map rendering
├── server.py       # Flask backend with Dijkstra's algorithm
├── requirements.txt
├── .gitignore
└── README.md
```

## 📄 License

This project is licensed under the [MIT License](LICENSE).
