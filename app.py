
from flask import Flask, jsonify, request

# Initialize Flask application
app = Flask(__name__)


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Flask Backend!",
        "status": "success"
    })


# Health check route
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Backend is running properly"
    })


#POST route to handle data submission

# POST route - Register a user
@app.route("/register", methods=["POST"])
def register():

    # Receive JSON data from frontend
    data = request.get_json()

    # Extract information
    name = data.get("name")
    role = data.get("role")

    # Validate input
    if not name or not role:
        return jsonify({
            "error": "Name and role are required"
        }), 400

    # Send response
    return jsonify({
        "message": "User registered successfully!",
        "user": {
            "name": name,
            "role": role
        }
    }), 201



# Start server
if __name__ == "__main__":
    app.run(debug=True)
