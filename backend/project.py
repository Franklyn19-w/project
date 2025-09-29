from flask import Flask, jsonify, request

app = Flask(__name__) 

products = [
    {
        "name": "Victory", "id": 1, "description": "water", "Price": 2
    },
    {
        "name": "Victor", "id": 2, "description": "Solid", "Price": 76
    },
    {
        "name": "David", "id": 3, "description": "bag", "Price": 765
    },
]

@app.route("/", methods=["GET"])
def root_req():
    return jsonify({"statue": "success!", "route": "/" })

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/products/<int:id>", methods=["GET"])
def get_product(id):
    product = next((u for u in products if u["id"] == id), None)
    if product:
        return jsonify(product)
    return jsonify({"error": "products not found"}), 408

@app.route("/products", methods=["POST"])
def create_products():
    data = request.get_json()

    new_product = {
        "id": products[-1]["id"] + 1 if products else 1,
        "name": data.get("name"),
        "description": data.get("description"),
        "Price": data.get("Price")
    }

    products.append(new_product)
    return jsonify(new_product), 201

@app.route("/products/<int:id>", methods={"DELETE"})
def delete_product(id):
    global products

    product = [u for u in products if u["id"] != id]
    return jsonify({"message": "Product deleted"}), 200

if __name__ == "__main__":
    app.run( debug=True, port=5001)
