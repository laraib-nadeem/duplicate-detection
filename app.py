from collections import Counter
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")
    if origin in ("http://localhost:8000", "http://127.0.0.1:8000"):
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers.add("Vary", "Origin")
    return response


def valid_request(data):
    return (
        isinstance(data, dict)
        and isinstance(data.get("items"), list)
        and all(isinstance(item, str) for item in data["items"])
    )


def find_duplicates(items):
    counts = Counter(items)
    return [
        {"item": item, "count": count}
        for item, count in counts.items()
        if count > 1
    ]


@app.post("/duplicates/detect")
def detect_duplicates():
    data = request.get_json(silent=True)
    if not valid_request(data):
        return jsonify({"error": "Invalid request"}), 400

    duplicates = find_duplicates(data["items"])
    return jsonify({"duplicates": duplicates}), 200


@app.post("/duplicates/remove")
def remove_duplicates():
    data = request.get_json(silent=True)
    if not valid_request(data):
        return jsonify({"error": "Invalid request"}), 400

    items = list(dict.fromkeys(data["items"]))
    return jsonify({
        "items": items,
        "removed_count": len(data["items"]) - len(items)
    }), 200


if __name__ == "__main__":
    app.run(port=5003, debug=False)