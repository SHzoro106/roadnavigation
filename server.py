from flask import Flask, request, jsonify
from flask_cors import CORS
import traceback

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

graph = {
    "Dehradun": {"Haridwar": 52, "Rishikesh": 45, "Mussoorie": 35, "Roorkee": 67},
    "Haridwar": {"Dehradun": 52, "Rishikesh": 20, "Kotdwar": 65, "Roorkee": 30},
    "Rishikesh": {"Dehradun": 45, "Haridwar": 20, "Mussoorie": 77, "Tehri": 85},
    "Nainital": {"Haldwani": 35, "Ranikhet": 60, "Bhimtal": 22, "Almora": 63},
    "Haldwani": {"Nainital": 35, "Pantnagar": 25},
    "Bhimtal": {"Nainital": 22, "Almora": 55},
    "Pithoragarh": {"Ranikhet": 120, "Champawat": 90, "Munsiyari": 135},
    "Ramnagar": {"Ranikhet": 90, "Kotdwar": 85, "Jim Corbett": 12},
    "Ranikhet": {"Nainital": 60, "Pithoragarh": 120, "Ramnagar": 90, "Almora": 50},
    "Mussoorie": {"Rishikesh": 77, "Dehradun": 35, "Dhanaulti": 25},
    "Kotdwar": {"Haridwar": 65, "Ramnagar": 85, "Lansdowne": 40},
    "Roorkee": {"Haridwar": 30, "Dehradun": 67},
    "Lansdowne": {"Kotdwar": 40},
    "Delhi": {"Dehradun": 250, "Haridwar": 220},
    "Tehri": {"Rishikesh": 85},
    "Dhanaulti": {"Mussoorie": 25},
    "Almora": {"Bhimtal": 55, "Ranikhet": 50, "Nainital": 63},
    "Pantnagar": {"Haldwani": 25},
    "Jim Corbett": {"Ramnagar": 12},
    "Champawat": {"Pithoragarh": 90},
    "Munsiyari": {"Pithoragarh": 135}
}

def dijkstra(graph, start, end):
    if start not in graph or end not in graph:
        return {"error": "Invalid locations"}, 400

    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous_nodes = {}
    unvisited = set(graph.keys())

    while unvisited:
        current = min(unvisited, key=lambda node: distances[node])
        unvisited.remove(current)

        if distances[current] == float('inf'):
            break

        for neighbor, weight in graph[current].items():
            alternative_route = distances[current] + weight
            if alternative_route < distances[neighbor]:
                distances[neighbor] = alternative_route
                previous_nodes[neighbor] = current

    path = []
    current = end
    while current in previous_nodes:
        path.insert(0, current)
        current = previous_nodes[current]
    path.insert(0, start)

    if distances[end] == float('inf'):
        return {"error": "No path exists between the locations"}, 400

    return {"path": path, "distance": distances[end]}

@app.route("/shortest-path", methods=["POST"])
def shortest_path():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data received"}), 400

        start = data.get("start", "").strip().title()
        end = data.get("end", "").strip().title()

        if not start or not end:
            return jsonify({"error": "Missing start or end location"}), 400

        print(f"Calculating route: {start} → {end}")

        result = dijkstra(graph, start, end)
        if "error" in result:
            return jsonify(result), 400

        return jsonify(result)

    except Exception as e:
        print("Error occurred:", traceback.format_exc())
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
