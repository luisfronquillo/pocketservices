import os

from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/")
def hello_world():
    """Example Hello World route."""
    name = os.environ.get("NAME", "World")
    return f"Hello {name}!"


@app.route("/login", methods=["POST"])
def login():
    """Endpoint to handle user login."""
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    print("data request->",data)

    # Placeholder for Firestore authentication logic
    # Replace this with your actual Firestore code
    # Example:
    # user = db.collection("wallet.users").document(email).get().to_dict()
    # if user and user["password"] == password:
    #   return jsonify({"message": "Login successful"}), 200
    if email == "test@example.com" and password == "password123":
        return jsonify({"message": "Login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 404


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 3000)))