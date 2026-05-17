from flask import Flask, jsonify, render_template, request

from agents.planner import run_planner


app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/run")
def run():
    data = request.get_json(silent=True) or {}
    task = data.get("task", "").strip()

    if not task:
        return jsonify({"error": "Please enter a task."}), 400

    plan = run_planner(task)
    return jsonify({"plan": plan})


if __name__ == "__main__":
    app.run(debug=True)
