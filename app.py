from flask import Flask, request, redirect, jsonify
from markupsafe import escape

app = Flask(__name__)

# Les données sont stockées en mémoire
students = [
    {"id": 1, "name": "Ahmed"},
    {"id": 2, "name": "Sarra"},
    {"id": 3, "name": "Youssef"},
]

next_id = 4


@app.route("/")
def home():
    html = """
    <html>
    <head>
        <meta charset="utf-8">
        <title>Cloud Student Manager</title>
    </head>
    <body>
        <h1>Cloud Student Manager</h1>
        <h2>Liste des étudiants</h2>
        <ul>
    """

    for student in students:
        html += f"""
        <li>
            {escape(student['name'])}
            <a href="/delete/{student['id']}">Supprimer</a>
        </li>
        """

    html += f"""
        </ul>
        <p><strong>Nombre total d'étudiants : {len(students)}</strong></p>

        <h3>Ajouter un étudiant</h3>
        <form action="/add" method="post">
            <input type="text" name="name"
                   placeholder="Nom de l'étudiant" required>
            <button type="submit">Ajouter</button>
        </form>
    </body>
    </html>
    """

    return html


@app.route("/add", methods=["POST"])
def add_student():
    global next_id

    name = request.form.get("name", "").strip()

    if name:
        students.append({"id": next_id, "name": name})
        next_id += 1

    return redirect("/")


@app.route("/delete/<int:student_id>")
def delete_student(student_id):
    global students

    students = [s for s in students if s["id"] != student_id]

    return redirect("/")


@app.route("/health")
def health():
    return jsonify({"status": "OK"})


if __name__ == "__main__":
    app.run(debug=True)