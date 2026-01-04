from flask import Blueprint, request, jsonify
from google import genai
from config import GEMINI_API_KEY
from db_connect import execute_query
import json

gemini_bp = Blueprint('gemini', __name__)

# 1. Configure Client
client = genai.Client(api_key=GEMINI_API_KEY)

# 2. Model Selection
# Since it is working now, we keep it simple.
# It tries the fast one, falls back to the smart one.
FALLBACK_MODELS = [
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-2.5-pro"
]

# --- CONTEXT HELPERS ---
def get_user_data(user_id):
    user = execute_query("SELECT Name, Role_type FROM users WHERE User_ID = %s", (user_id,))
    if not user: return "Unknown User"
    
    role = user[0]['Role_type']
    context = f"User: {user[0]['Name']} ({role})\n"
    
    if role == 'Client':
        cid_res = execute_query("SELECT Client_ID FROM clients WHERE User_ID = %s", (user_id,))
        if cid_res:
            cid = cid_res[0]['Client_ID']
            appts = execute_query("""
                SELECT s.Date, s.Start_Time, u.Name as Doctor 
                FROM appointments a JOIN available_slots s ON a.Slot_ID = s.Slot_ID 
                JOIN counselors c ON s.Counselor_ID = c.Counselor_ID JOIN users u ON c.User_ID = u.User_ID 
                WHERE a.Client_ID = %s AND a.Status = 'Scheduled'""", (cid,))
            context += f"Appointments: {str(appts)}\n"
            notifs = execute_query("SELECT Content FROM notifications WHERE User_ID = %s AND Is_Read=0", (user_id,))
            context += f"Notifications: {str(notifs)}\n"
    return context

def get_slots():
    slots = execute_query("""
        SELECT s.Slot_ID, s.Date, s.Start_Time, u.Name as Doctor 
        FROM available_slots s JOIN counselors c ON s.Counselor_ID = c.Counselor_ID 
        JOIN users u ON c.User_ID = u.User_ID 
        WHERE s.Is_booked = 0 AND s.Date >= CURDATE() LIMIT 5
    """)
    if slots:
        for s in slots: s['Date'] = str(s['Date']); s['Start_Time'] = str(s['Start_Time'])
    return str(slots)

# --- CHAT ROUTE ---
@gemini_bp.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_id = data.get('user_id')
    msg = data.get('message')

    # Build Prompt
    prompt = f"""
    You are Mindwell AI.
    CONTEXT: {get_user_data(user_id)}
    SLOTS: {get_slots()}
    INSTRUCTIONS:
    - If user wants to book, reply ONLY JSON: {{"action": "book", "slot_id": 123}}
    - If user panics, reply ONLY JSON: {{"action": "panic"}}
    - Otherwise, answer normally.
    User: {msg}
    """

    response_text = None
    
    # Try models in order
    for model_name in FALLBACK_MODELS:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )
            response_text = response.text.strip()
            break # Success!
        except Exception:
            continue # Try next model

    if not response_text:
        return jsonify({"status": "error", "message": "Server is busy. Please wait 1 minute."})

    # Action Handling
    if '{"action":' in response_text:
        try:
            json_str = response_text[response_text.find('{'):response_text.rfind('}')+1]
            cmd = json.loads(json_str)
            
            if cmd['action'] == 'book':
                cid_res = execute_query("SELECT Client_ID FROM clients WHERE User_ID = %s", (user_id,))
                if cid_res:
                    res = execute_query("INSERT INTO appointments (Client_ID, Slot_ID) VALUES (%s, %s)", (cid_res[0]['Client_ID'], cmd['slot_id']))
                    if res:
                        execute_query("UPDATE available_slots SET Is_booked = 1 WHERE Slot_ID = %s", (cmd['slot_id'],))
                        response_text = f"Success! I have booked slot {cmd['slot_id']} for you."
                    else:
                        response_text = "Booking failed. Slot might be taken."
            elif cmd['action'] == 'panic':
                cid_res = execute_query("SELECT Client_ID FROM clients WHERE User_ID = %s", (user_id,))
                if cid_res:
                    execute_query("INSERT INTO panic_logs (Client_ID, Log_Timestamp, Trigger_Cause) VALUES (%s, NOW(), 'AI Chat')", (cid_res[0]['Client_ID'],))
                    response_text = "Panic incident logged. Please stay calm."
        except Exception as e:
            response_text = "I tried to help, but there was a database error."

    return jsonify({"status": "success", "reply": response_text})