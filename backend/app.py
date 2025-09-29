from flask import Flask, jsonify, request

app = Flask(__name__) 

users = [
    { 
        "id": 1, "name": "Alice", "age": 23 
    },
     { 
        "id": 2, "name": "John", "age": 65
    },
     {
        "id": 3, "name": "Mark", "age": 29
    },
]

@app.route("/", methods=["GET"])
def root_req():
    return jsonify({"statue": "success!", "route": "/" })

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

@app.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 408

@app.route("/user", methods=["POST"])
def create_user():
    data = request.get_json()

    new_user = {
        "id": users[-1]["id"] + 1 if users else 1,
        "name": data.get("name"),
        "age": data.get("age")
    }

    users.append(new_user)
    return jsonify(new_user),201

@app.route("/user/<int:user_id>", methods={"DELETE"})
def delete_user(user_id):
    global users

    users= [u for u in users if u["id"] != user_id]
    return jsonify({"message": "User deleted"}), 200


if __name__ == "__main__":
    app.run( debug=True, port=5001)