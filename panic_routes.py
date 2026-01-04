from flask import Blueprint, request, jsonify
from db_connect import execute_query

panic_bp = Blueprint('panic', __name__)

@panic_bp.route('/alert', methods=['POST'])
def send_panic_alert():
    data = request.json
    user_id = data.get('user_id')

    if not user_id:
        return jsonify({"status": "error", "message": "User ID is required"}), 400

    # 1. Get Client_ID and Name from User_ID
    client_info = execute_query("SELECT c.Client_ID, u.Name FROM clients c JOIN users u ON c.User_ID = u.User_ID WHERE c.User_ID = %s", (user_id,))
    if not client_info:
        return jsonify({"status": "error", "message": "Client not found"}), 404
    
    client_id = client_info[0]['Client_ID']
    client_name = client_info[0]['Name']

    # 2. Log the panic event
    execute_query("INSERT INTO panic_logs (Client_ID, Log_Timestamp, Trigger_Cause) VALUES (%s, NOW(), %s)", 
                  (client_id, 'Panic Button Pressed'))

    # 3. Get all counselor User_IDs
    counselors = execute_query("SELECT User_ID FROM counselors")
    if not counselors:
        return jsonify({"status": "error", "message": "No counselors found to notify"}), 500

    # 4. Create a notification for each counselor
    notification_content = f"URGENT: Client {client_name} (User ID: {user_id}) has requested immediate help via the Panic Room."
    for counselor in counselors:
        counselor_user_id = counselor['User_ID']
        execute_query("INSERT INTO notifications (User_ID, Content, Type, Is_Read) VALUES (%s, %s, %s, %s)",
                      (counselor_user_id, notification_content, 'Panic', False))

    return jsonify({"status": "success", "message": "Counselors have been notified."})
