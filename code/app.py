from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os

app = Flask(__name__)

class Task:
    def __init__(self, name, priority, task_id=None):
        if not name.strip():
            raise ValueError("Task name cannot be empty")
        self.name = name
        try:
            self.priority = int(priority)
            if not 1 <= self.priority <= 5:
                raise ValueError("Priority must be between 1 and 5")
        except ValueError:
            raise ValueError("Priority must be a valid integer between 1 and 5")
        self.id = task_id

    def to_dict(self):
        return {"id": self.id, "name": self.name, "priority": self.priority}

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for task_data in data:
                    task = Task(task_data['name'], task_data['priority'], task_data['id'])
                    self.tasks.append(task)
                    self.next_id = max(self.next_id, task.id + 1)

    def save_tasks(self):
        with open(self.filename, 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f)

    def add_task(self, name, priority):
        task = Task(name, priority, self.next_id)
        self.next_id += 1
        self.tasks.append(task)
        self.tasks.sort(key=lambda x: x.priority, reverse=True)
        self.save_tasks()

    def remove_task(self, task_id):
        self.tasks = [task for task in self.tasks if task.id != task_id]
        self.save_tasks()

    def get_tasks(self):
        return sorted(self.tasks, key=lambda x: x.priority, reverse=True)

manager = TaskManager()

@app.route('/')
def index():
    return render_template('index.html', tasks=manager.get_tasks())

@app.route('/add', methods=['POST'])
def add_task():
    try:
        name = request.form['name']
        priority = request.form['priority']
        manager.add_task(name, priority)
        return redirect(url_for('index'))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route('/remove/<int:task_id>')
def remove_task(task_id):
    manager.remove_task(task_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)