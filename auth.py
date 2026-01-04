from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from db_connect import execute_query

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role')
    phone = data.get('phone')
    gender = data.get('gender')
    insurance_id = data.get('insurance_id', None)
    license_no = data.get('license_no', None)

    existing_user = execute_query("SELECT * FROM users WHERE Email = %s", (email,))
    if existing_user:
        return jsonify({"status": "error", "message": "Email already registered"}), 400

    hashed_password = generate_password_hash(password)
    sql_user = "INSERT INTO users (Name, Email, Password, Role_type, Phone, Gender) VALUES (%s, %s, %s, %s, %s, %s)"
    user_id = execute_query(sql_user, (name, email, hashed_password, role, phone, gender))

    if not user_id:
        return jsonify({"status": "error", "message": "Failed to create user"}), 500

    if role == 'Client':
        execute_query("INSERT INTO clients (User_ID, Insurance_ID) VALUES (%s, %s)", (user_id, insurance_id))
    elif role == 'Counselor':
        execute_query("INSERT INTO counselors (User_ID, License_No) VALUES (%s, %s)", (user_id, license_no))

    return jsonify({"status": "success", "message": "User registered successfully", "user_id": user_id})

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    users = execute_query("SELECT * FROM users WHERE Email = %s", (email,))
    if not users:
        return jsonify({"status": "error", "message": "User not found"}), 404

    user = users[0]
    if check_password_hash(user['Password'], password):
        specific_id = None
        if user['Role_type'] == 'Client':
            res = execute_query("SELECT Client_ID FROM clients WHERE User_ID = %s", (user['User_ID'],))
            if res: specific_id = res[0]['Client_ID']
        elif user['Role_type'] == 'Counselor':
            res = execute_query("SELECT Counselor_ID FROM counselors WHERE User_ID = %s", (user['User_ID'],))
            if res: specific_id = res[0]['Counselor_ID']

        return jsonify({
            "status": "success", 
            "message": "Login successful",
            "user": {"user_id": user['User_ID'], "name": user['Name'], "role": user['Role_type'], "role_specific_id": specific_id}
        })
    else:
        return jsonify({"status": "error", "message": "Invalid password"}), 401