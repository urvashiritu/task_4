from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# In-memory database
users = []
user_id_counter = 1

# Home route
@app.route('/')
def home():
    return jsonify({"message": "User API is running 🚀"})

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# GET user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    for user in users:
        if user['id'] == user_id:
            return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404

# POST - Add user
@app.route('/users', methods=['POST'])
def add_user():
    global user_id_counter

    data = request.json

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and Email are required"}), 400

    new_user = {
        "id": user_id_counter,
        "name": data["name"],
        "email": data["email"],
        "age": data.get("age", None),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    users.append(new_user)
    user_id_counter += 1

    return jsonify(new_user), 201

# PUT - Update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json

    for user in users:
        if user['id'] == user_id:
            user['name'] = data.get('name', user['name'])
            user['email'] = data.get('email', user['email'])
            user['age'] = data.get('age', user['age'])
            return jsonify(user), 200

    return jsonify({"error": "User not found"}), 404

# DELETE user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    for user in users:
        if user['id'] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted"}), 200

    return jsonify({"error": "User not found"}), 404

# Search user by name
@app.route('/search', methods=['GET'])
def search_user():
    name = request.args.get('name')

    result = [user for user in users if name.lower() in user['name'].lower()]
    
    return jsonify(result), 200

# Run app
if __name__ == '__main__':
    app.run(debug=True)