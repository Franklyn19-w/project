from flask import Flask, jsonify, request

app = Flask(__name__)

# Preloaded todos so you can test immediately
todos = [
    {"id": 1, "title": "Buy groceries", "completed": False},
    {"id": 2, "title": "Finish homework", "completed": True},
    {"id": 3, "title": "Clean the room", "completed": False}
]

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

if __name__ == "__main__":
    app.run(debug=True)
