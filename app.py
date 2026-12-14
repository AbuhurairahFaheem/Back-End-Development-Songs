from flask import Flask, jsonify, request

app = Flask(__name__)

SONGS = [
    {"id": 1, "title": "Midnight Echoes", "artist": "The Skyline", "lyrics": "Underneath the neon rain..."},
    {"id": 2, "title": "Golden Horizon", "artist": "Aria Cole", "lyrics": "Chasing light across the bay..."},
]


@app.get("/health")
def health():
    return jsonify({"status": "OK"}), 200


@app.get("/song")
def get_songs():
    return jsonify({"songs": SONGS, "count": len(SONGS)}), 200


@app.put("/song/<int:song_id>")
def update_song(song_id):
    data = request.get_json(silent=True) or {}
    for song in SONGS:
        if song["id"] == song_id:
            song.update({k: v for k, v in data.items() if k in {"title", "artist", "lyrics"}})
            return jsonify(song), 200
    return jsonify({"error": "Song not found"}), 404


@app.delete("/song/<int:song_id>")
def delete_song(song_id):
    for idx, song in enumerate(SONGS):
        if song["id"] == song_id:
            deleted = SONGS.pop(idx)
            return jsonify({"deleted": deleted}), 200
    return jsonify({"error": "Song not found"}), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)