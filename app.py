from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

tasks = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "add":
            task = request.form.get("task", "").strip()
            if task:
                tasks.append({
                    "name": task,
                    "completed": False
                })
        elif action in ("complete", "delete"):
            try:
                index = int(request.form.get("index", ""))
            except ValueError:
                return redirect(url_for("home"))

            if 0 <= index < len(tasks):
                if action == "complete":
                    tasks[index]["completed"] = True
                else:
                    tasks.pop(index)

        return redirect(url_for("home"))

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=len(tasks),
        completed_tasks=sum(task["completed"] for task in tasks),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)