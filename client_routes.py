from flask import Blueprint, request, jsonify
from db_connect import execute_query

client_bp = Blueprint('client', __name__)

# --- PROFILE DATA ---
@client_bp.route('/profile/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    # 1. Get Basic User Info
    user_res = execute_query("SELECT Name, Email, Phone, Gender, Role_type FROM users WHERE User_ID = %s", (user_id,))
    if not user_res:
        return jsonify({"status": "error", "message": "User not found"}), 404
    
    profile_data = user_res[0]
    
    # 2. Get Client Specific Info (Insurance)
    if profile_data['Role_type'] == 'Client':
        client_res = execute_query("SELECT Insurance_ID FROM clients WHERE User_ID = %s", (user_id,))
        if client_res:
            profile_data['Insurance_ID'] = client_res[0]['Insurance_ID']
            
    return jsonify({"status": "success", "profile": profile_data})

# --- JOURNAL ROUTES ---
@client_bp.route('/journal/add', methods=['POST'])
def add_journal():
    data = request.json
    query = "INSERT INTO journals (Client_ID, Log_Timestamp, Entry_Text) VALUES (%s, NOW(), %s)"
    execute_query(query, (data.get('client_id'), data.get('text')))
    return jsonify({"status": "success", "message": "Journal saved"})

@client_bp.route('/journal/list/<int:client_id>', methods=['GET'])
def list_journals(client_id):
    query = "SELECT Log_Timestamp, Entry_Text FROM journals WHERE Client_ID = %s ORDER BY Log_Timestamp DESC"
    logs = execute_query(query, (client_id,))
    if logs:
        for log in logs: log['Log_Timestamp'] = str(log['Log_Timestamp'])
    return jsonify({"status": "success", "logs": logs or []})

# --- MOOD ROUTES ---
@client_bp.route('/mood/add', methods=['POST'])
def add_mood():
    data = request.json
    query = "INSERT INTO mood_logs (Client_ID, Log_Timestamp, Mood_Score, Note) VALUES (%s, NOW(), %s, %s)"
    execute_query(query, (data.get('client_id'), data.get('score'), data.get('note')))
    return jsonify({"status": "success", "message": "Mood tracked"})

@client_bp.route('/mood/list/<int:client_id>', methods=['GET'])
def list_moods(client_id):
    query = "SELECT Log_Timestamp, Mood_Score, Note FROM mood_logs WHERE Client_ID = %s ORDER BY Log_Timestamp DESC LIMIT 7"
    logs = execute_query(query, (client_id,))
    if logs:
        for log in logs: log['Log_Timestamp'] = str(log['Log_Timestamp'])
    return jsonify({"status": "success", "logs": logs or []})

# --- NOTIFICATION ROUTES ---
@client_bp.route('/notifications/<int:user_id>', methods=['GET'])
def get_notifications(user_id):
    query = "SELECT Content, Type, Time, Is_Read FROM notifications WHERE User_ID = %s ORDER BY Time DESC"
    notifs = execute_query(query, (user_id,))
    if notifs:
        for n in notifs: n['Time'] = str(n['Time'])
    return jsonify({"status": "success", "notifications": notifs or []})

# --- REVIEWS/TESTIMONIALS ---
@client_bp.route('/reviews', methods=['GET'])
def get_reviews():
    query = """
        SELECT 
            r.Rating,
            r.Comment,
            client_user.Name AS Client_Name,
            counselor_user.Name AS Counselor_Name
        FROM reviews r
        JOIN clients cl ON r.Client_ID = cl.Client_ID
        JOIN users client_user ON cl.User_ID = client_user.User_ID
        JOIN counselors co ON r.Counselor_ID = co.Counselor_ID
        JOIN users counselor_user ON co.User_ID = counselor_user.User_ID
        ORDER BY r.Review_ID DESC
    """
    reviews = execute_query(query)
    return jsonify({"status": "success", "reviews": reviews or []})

# --- ASSIGNED RESOURCES ---
@client_bp.route('/resources/<int:client_id>', methods=['GET'])
def get_assigned_resources(client_id):
    query = """
        SELECT DISTINCT ar.Resource_Name, a.Appointment_ID, a.Status, a.Slot_ID
        FROM appointment_resources ar
        JOIN appointments a ON ar.Appointment_ID = a.Appointment_ID
        WHERE a.Client_ID = %s
        ORDER BY a.Appointment_ID DESC
    """
    resources = execute_query(query, (client_id,))
    return jsonify({"status": "success", "resources": resources or []})

# --- PAYMENT HISTORY ---
@client_bp.route('/payments/<int:client_id>', methods=['GET'])
def get_payment_history(client_id):
    query = """
        SELECT 
            p.Payment_ID,
            p.Amount,
            p.Payment_Method,
            p.Payment_Date,
            p.Payment_Status,
            a.Appointment_ID,
            s.Date AS Appointment_Date,
            s.Start_Time AS Appointment_Time,
            u.Name AS Counselor_Name
        FROM payments p
        JOIN appointments a ON p.Appointment_ID = a.Appointment_ID
        JOIN available_slots s ON a.Slot_ID = s.Slot_ID
        JOIN counselors c ON s.Counselor_ID = c.Counselor_ID
        JOIN users u ON c.User_ID = u.User_ID
        WHERE a.Client_ID = %s
        ORDER BY p.Payment_Date DESC
    """
    payments = execute_query(query, (client_id,))
    if payments:
        for payment in payments:
            payment['Payment_Date'] = payment['Payment_Date'].strftime('%Y-%m-%d %H:%M:%S')
            payment['Appointment_Date'] = str(payment['Appointment_Date'])
            payment['Appointment_Time'] = str(payment['Appointment_Time'])
    return jsonify({"status": "success", "payments": payments or []})

# --- TEST RESULTS ---
@client_bp.route('/test_results/<int:client_id>', methods=['GET'])
def get_test_results(client_id):
    query = """
        SELECT Result_ID, Test_Type, Result_Date, Score_Data
        FROM test_results
        WHERE Client_ID = %s
        ORDER BY Result_Date DESC
    """
    results = execute_query(query, (client_id,))
    if results:
        for res in results:
            res['Result_Date'] = str(res['Result_Date'])
            # Score_Data is already JSON, no need to str() it
    return jsonify({"status": "success", "test_results": results or []})