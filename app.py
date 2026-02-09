from flask import Flask, request, render_template_string, redirect, url_for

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
    if "title" not in data or "text" not in data:
        return {"error": "title and text required"}, 400 
    new_note = {
        "id": max([n["id"] for n in notes], default=0) + 1,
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
def put_note(note_id):
    data = request.json
    for note in notes:
        if note["id"] == note_id:
            note["title"] = data["title"]
            note["text"] = data["text"]
            return note, 200
    return {"error": "id_not_found"}, 404 
            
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

@app.route("/new", methods=["GET"])
def new_note_form():
    html = """
    <h1>New note</h1>
    <form method="POST" action="/new">
      <label>Title</label><br>
      <input name="title" required><br><br>

      <label>Text</label><br>
      <textarea name="text" rows="4" cols="40" required></textarea><br><br>

      <button type="submit">Add note</button>
    </form>

    <p><a href="/notes-view">Back to notes</a></p>
    """
    return render_template_string(html)


@app.route("/new", methods=["POST"])
def new_note_submit():
    title = request.form.get("title", "").strip()
    text = request.form.get("text", "").strip()

    if not title or not text:
        return "error: title and text required", 400

    new_note = {
        "id": max([n["id"] for n in notes], default=0) + 1,
        "title": title,
        "text": text,
    }
    notes.append(new_note)

    return redirect(url_for("notes_view"))

@app.route("/notes-view", methods=["GET"])
def notes_view():
    items = "".join(f"<li>#{n['id']} <b>{n['title']}</b> — {n['text']}</li>" for n in notes)
    html = f"""
    <h1>Astro Notes</h1>
    <p><a href="/new">+ Add new note</a></p>
    <ul>
      {items}
    </ul>
    """
    return render_template_string(html)


if __name__ == "__main__":
    app.run(debug=True, port=5050)