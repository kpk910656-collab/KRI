import json
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

notes = []
note_id = 1

@app.route('/notes', methods=['POST'])
def create_note():
    global note_id
    data = request.json
    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400

    note = {
        "id": note_id,
        "title": data['title'],
        "content": data.get('content', "")
    }
    notes.append(note)
    note_id += 1
    return jsonify(note), 201

@app.route('/notes', methods=['GET'])
def get_notes():
    return jsonify(notes)

@app.route('/notes/<int:id>', methods=['GET'])
def get_note(id):
    for note in notes:
        if note['id'] == id:
            return jsonify(note)
    return jsonify({"error": "Note not found"}), 404


@app.route('/notes/<int:id>', methods=['PUT'])
def update_note(id):
    data = request.json
    for note in notes:
        if note['id'] == id:
            note['title'] = data.get('title', note['title'])
            note['content'] = data.get('content', note['content'])
            return jsonify(note)
    return jsonify({"error": "Note not found"}), 404


@app.route('/notes/<int:id>', methods=['DELETE'])
def delete_note(id):
    for note in notes:
        if note['id'] == id:
            notes.remove(note)
            return jsonify({"message": "Note deleted"})
    return jsonify({"error": "Note not found"}), 404
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    if not data or "title" not in data or "content" not in data:
        return jsonify({"error": "Title and content are required"}), 400

    global note_id
    note = {
        "id": note_id,
        "title": data["title"],
        "content": data["content"]
    }

    notes.append(note)
    note_id += 1

    return jsonify(note), 201
@app.route("/notes/<int:id>", methods=["PUT"])
def update_notes(id):
    data = request.get_json()
    if not data or "title" not in data or "content" not in data:
        return jsonify({"error": "Title and content are required"}), 400

    for note in notes:
        if note["id"] == id:
            note["title"] = data["title"]
            note["content"] = data["content"]
            return jsonify(note)

    return jsonify({"error": "Note not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
