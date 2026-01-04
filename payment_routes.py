from flask import Blueprint, request, jsonify
from db_connect import execute_query
from datetime import datetime

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/process', methods=['POST'])
def process_payment():
    data = request.json
    appointment_id = data.get('appointment_id')
    amount = data.get('amount')
    payment_method = data.get('payment_method')

    if not all([appointment_id, amount, payment_method]):
        return jsonify({"status": "error", "message": "Missing required payment details"}), 400

    # Check if a payment record already exists for this appointment
    existing_payment = execute_query("SELECT Payment_ID, Payment_Status FROM payments WHERE Appointment_ID = %s", (appointment_id,))

    if existing_payment:
        # If payment exists and is not 'Completed', update it
        if existing_payment[0]['Payment_Status'] != 'Completed':
            execute_query(
                "UPDATE payments SET Amount = %s, Payment_Method = %s, Payment_Date = %s, Payment_Status = 'Completed' WHERE Appointment_ID = %s",
                (amount, payment_method, datetime.now(), appointment_id)
            )
            return jsonify({"status": "success", "message": "Existing payment updated to Completed."})
        else:
            return jsonify({"status": "error", "message": "Payment for this appointment is already completed."}), 400
    else:
        # If no payment record, create a new one
        try:
            # First, check if the Appointment_ID is valid and belongs to a client
            appointment_exists = execute_query("SELECT Appointment_ID FROM appointments WHERE Appointment_ID = %s", (appointment_id,))
            if not appointment_exists:
                return jsonify({"status": "error", "message": "Invalid Appointment ID."}), 400

            execute_query(
                "INSERT INTO payments (Appointment_ID, Amount, Payment_Method, Payment_Date, Payment_Status) VALUES (%s, %s, %s, %s, 'Completed')",
                (appointment_id, amount, payment_method, datetime.now())
            )
            return jsonify({"status": "success", "message": "New payment recorded as Completed."})
        except Exception as e:
            print(f"Error creating new payment: {e}")
            return jsonify({"status": "error", "message": "Failed to record new payment."}), 500
