from flask import Blueprint, request, jsonify
from db_connect import execute_query

booking_bp = Blueprint('booking', __name__)

@booking_bp.route('/book', methods=['POST'])
def book_appointment():
    data = request.json
    slot_id = data.get('slot_id')
    
    check = execute_query("SELECT Is_booked FROM available_slots WHERE Slot_ID = %s", (slot_id,))
    if not check or check[0]['Is_booked'] == 1:
        return jsonify({"status": "error", "message": "Slot unavailable"}), 400

    appt_id = execute_query("INSERT INTO appointments (Client_ID, Slot_ID) VALUES (%s, %s)", (data.get('client_id'), slot_id))
    
    if appt_id:
        execute_query("INSERT INTO payments (Appointment_ID, Amount, Payment_Method, Payment_Status) VALUES (%s, %s, %s, 'Completed')", 
                      (appt_id, data.get('amount'), data.get('payment_method')))
        execute_query("UPDATE available_slots SET Is_booked = 1 WHERE Slot_ID = %s", (slot_id,))
        return jsonify({"status": "success", "message": "Appointment booked and Paid!", "appointment_id": appt_id})
    
    return jsonify({"status": "error", "message": "Failed"}), 500

@booking_bp.route('/my-appointments/<int:client_id>', methods=['GET'])
def my_appointments(client_id):
    query = """
        SELECT a.Appointment_ID, s.Date, s.Start_Time, u.Name as Counselor_Name, p.Amount
        FROM appointments a
        JOIN available_slots s ON a.Slot_ID = s.Slot_ID
        JOIN counselors c ON s.Counselor_ID = c.Counselor_ID
        JOIN users u ON c.User_ID = u.User_ID
        LEFT JOIN payments p ON a.Appointment_ID = p.Appointment_ID
        WHERE a.Client_ID = %s
    """
    results = execute_query(query, (client_id,))
    if results:
        for r in results:
            r['Date'] = str(r['Date'])
            r['Start_Time'] = str(r['Start_Time'])
    return jsonify({"status": "success", "appointments": results or []})