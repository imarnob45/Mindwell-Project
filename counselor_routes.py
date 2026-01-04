from flask import Blueprint, request, jsonify
from db_connect import execute_query

counselor_bp = Blueprint('counselor', __name__)

@counselor_bp.route('/add-specialization', methods=['POST'])
def add_specialization():
    data = request.json
    execute_query("INSERT INTO counselor_specializations (Counselor_ID, Specialization) VALUES (%s, %s)", 
                  (data.get('counselor_id'), data.get('specialization')))
    return jsonify({"status": "success", "message": "Specialization added"})

@counselor_bp.route('/add-slot', methods=['POST'])
def add_slot():
    data = request.json
    query = "INSERT INTO available_slots (Counselor_ID, Date, Start_Time, End_Time, Is_booked) VALUES (%s, %s, %s, %s, 0)"
    slot_id = execute_query(query, (data.get('counselor_id'), data.get('date'), data.get('start_time'), data.get('end_time')))
    return jsonify({"status": "success", "message": "Slot created", "slot_id": slot_id})

@counselor_bp.route('/list', methods=['GET'])
def list_counselors():
    counselors = execute_query("""
        SELECT u.Name, u.Email, u.Gender, c.Counselor_ID, c.Avg_Rating, c.License_No
        FROM users u JOIN counselors c ON u.User_ID = c.User_ID
    """)
    if counselors:
        for doc in counselors:
            specs = execute_query("SELECT Specialization FROM counselor_specializations WHERE Counselor_ID = %s", (doc['Counselor_ID'],))
            doc['specializations'] = [item['Specialization'] for item in specs] if specs else []
    return jsonify({"status": "success", "counselors": counselors})

@counselor_bp.route('/get-slots/<int:counselor_id>', methods=['GET'])
def get_slots(counselor_id):
    slots = execute_query("SELECT Slot_ID, Date, Start_Time, End_Time FROM available_slots WHERE Counselor_ID = %s AND Is_booked = 0 ORDER BY Date, Start_Time", (counselor_id,))
    if slots:
        for slot in slots:
            slot['Start_Time'] = str(slot['Start_Time'])
            slot['End_Time'] = str(slot['End_Time'])
            slot['Date'] = str(slot['Date'])
    return jsonify({"status": "success", "slots": slots or []})

@counselor_bp.route('/assign_resource', methods=['POST'])
def assign_resource():
    data = request.json
    appointment_id = data.get('appointment_id')
    resource_name = data.get('resource_name')

    if not all([appointment_id, resource_name]):
        return jsonify({"status": "error", "message": "Missing appointment_id or resource_name"}), 400

    try:
        execute_query("INSERT INTO appointment_resources (Appointment_ID, Resource_Name) VALUES (%s, %s)",
                      (appointment_id, resource_name))
        return jsonify({"status": "success", "message": "Resource assigned successfully."})
    except Exception as e:
        # Handle cases where appointment_id might not exist or other DB errors
        return jsonify({"status": "error", "message": str(e)}), 500