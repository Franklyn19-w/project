from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory storage
todos = [
    {
        "id": 1, "title": "Buy groceries", "completed": False
    },
    {
        "id": 2, "title": "Finish homework", "completed": True
    },
    {
        "id": 3, "title": "Clean the room", "completed": False
    }
]

# Get all todos
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

# Get single todo by id
@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return jsonify(todo)
    return jsonify({"error": "Todo not found"}), 404

# Create a todo
@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    todo = {
        "id": len(todos) + 1,
        "title": data.get("title"),
        "completed": False
    }
    todos.append(todo)
    return jsonify(todo), 201

# Update a todo
@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    data = request.get_json()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["title"] = data.get("title", todo["title"])
            todo["completed"] = data.get("completed", todo["completed"])
            return jsonify(todo)
    return jsonify({"error": "Todo not found"}), 404

# Delete a todo
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            return jsonify(todos.pop(i))
    return jsonify({"error": "Todo not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
