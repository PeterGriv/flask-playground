from flask import Flask, request

app = Flask(__name__)


notes = [
    {"id": 1, "title": "Mars", "text": "Mars is red"},
    {"id": 2, "title": "Jupiter", "text": "Big gas giant"},
]

@app.route("/")
def home():
    return "Astro Notes server is active."

@app.route("/notes")
def get_notes():   
        return notes

@app.route("/notes/<int:note_id>")
def get_note(note_id):   
    for note in notes:
        if note["id"] == note_id:
            return note
    return {"error": "id not found"}, 404

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.json
    new_note = {
        "id": len(notes) + 1,
        "title": data["title"],
        "text": data["text"],
    }
    notes.append(new_note)
    return new_note, 201

@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    for i, note in enumerate(notes):
        if note["id"] == note_id:
            deleted = notes.pop(i)
            return {"deleted": deleted}, 200

    return {"error": "id not found"}, 404

@app.route("/notes/<int:note_id>", methods=["PUT"])
def put_note(note_id, tnote):
    data = request.json
    for note in notes:
        if note["id"] == note_id:
            note["title"] = data["title"]
            note["text"] = data["text"]
            return note, 200
    return {"error": "id_note_found"}, 404 
            
@app.route("/notes/<int:note_id>", methods=["PATCH"])
def patch_note(note_id):
    data = request.json
    for note in notes:
        if note["id"] == note_id:
            for key in ("title", "text"):
                if key in data:
                    note[key] = data[key]
            return note, 200
    return {"error": "id not found"}, 404 
    
    new_note = {
    "title": "Jupiter",
    "text": "Has many moons"
    }
    note[note_id] = new_note
    return note[note_id], 201



if __name__ == "__main__":
    app.run(debug=True, port=5050)