from flask import Flask, request, jsonify, render_template
from models import db, Task

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    task = Task(
        title=data["title"],
        assigned_to=data["assigned_to"],
        deadline=data["deadline"]
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created"}), 201

@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.all()
    result = []

    for t in tasks:
        result.append({
            "id": t.id,
            "title": t.title,
            "assigned_to": t.assigned_to,
            "deadline": t.deadline,
            "status": t.status
        })

    return jsonify(result)

@app.route("/tasks/<int:id>/status", methods=["PUT"])
def update_status(id):
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json()
    task.status = data["status"]
    db.session.commit()

    return jsonify({"message": "Status updated"})

if __name__ == "__main__":
    app.run(debug=True)
