
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []
task_id = 1

@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    global task_id
    task_name = request.form.get("task")

    if task_name and task_name.strip():
        tasks.append({
            "id": task_id,
            "name": task_name.strip(),
            "completed": False
        })
        task_id += 1

    return redirect(url_for("home"))

@app.route("/complete/<int:id>")
def complete_task(id):
    for task in tasks:
        if task["id"] == id:
            task["completed"] = not task["completed"]
            break
    return redirect(url_for("home"))

@app.route("/delete/<int:id>")
def delete_task(id):
    global tasks
    tasks = [task for task in tasks if task["id"] != id]
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
