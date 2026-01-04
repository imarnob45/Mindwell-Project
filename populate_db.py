import random
from datetime import date, timedelta, datetime
from werkzeug.security import generate_password_hash
from db_connect import execute_query

# --- CONFIGURATION ---
DEFAULT_PASS = "password123"
HASHED_PASS = generate_password_hash(DEFAULT_PASS)

# --- DATASETS ---
SPECIALIZATIONS = [
    "Anxiety", "Depression", "Family Therapy", "Trauma/PTSD", 
    "Addiction", "Child Therapy", "Career Counseling", "Cognitive Behavioral Therapy"
]

REVIEWS_TEXT = [
    "Changed my life. Highly recommended.", "Very understanding and patient.", 
    "A bit late, but great session.", "Helped me realize my triggers.", 
    "Professional and kind.", "I feel much better after talking to them.",
    "Great advice on coping mechanisms.", "Strict but effective."
]

MOOD_NOTES = [
    "Feeling overwhelmed.", "Great day at work!", "Had a panic attack earlier.", 
    "Sleeping better.", "Anxious about the meeting.", "Feeling calm.", 
    "Low energy today.", "Optimistic about the future."
]

TRIGGERS = [
    "Crowded places", "Loud noises", "Work deadline", "Family argument", 
    "Public speaking", "Financial stress", "Health scare"
]

RESOURCES = [
    "Deep Breathing Guide.pdf", "CBT Worksheet", "Sleep Hygiene Checklist", 
    "Meditation Audio Link", "Anxiety Workbook", "Journaling Prompts"
]

TEST_TYPES = ["Anxiety Scale (GAD-7)", "Depression Scale (PHQ-9)", "Stress Test"]

# --- HELPER FUNCTIONS ---
def clear_db():
    print("--- 1. Wiping Old Data ---")
    # Order matters to prevent Foreign Key errors
    tables = [
        "forum_replies", "forum_posts", "ai_chat_logs", "payments", "appointment_resources", "appointments", 
        "available_slots", "reviews", "mood_logs", "panic_logs", 
        "journals", "notifications", "therapy_plans", "test_results",
        "counselor_specializations", "counselors", "clients", "users"
    ]
    for t in tables:
        execute_query(f"DELETE FROM {t}")

def create_user(name, email, role, gender):
    phone = f"017{random.randint(10000000, 99999999)}"
    sql = "INSERT INTO users (Name, Email, Password, Role_type, Phone, Gender) VALUES (%s, %s, %s, %s, %s, %s)"
    return execute_query(sql, (name, email, HASHED_PASS, role, phone, gender))

# --- MAIN POPULATION LOGIC ---
def populate():
    clear_db()
    
    print("--- 2. Creating 8 Counselors ---")
    counselor_ids = []
    
    doctors = [
        ("Dr. Sarah Smith", "Female", ["Anxiety", "Depression"], 4.9),
        ("Dr. James Wilson", "Male", ["Family Therapy", "Relationships"], 4.7),
        ("Dr. Emily Chen", "Female", ["Trauma/PTSD", "Stress"], 4.8),
        ("Dr. Robert Lang", "Male", ["Addiction", "Habit Control"], 4.6),
        ("Dr. Lisa Cuddy", "Female", ["Child Therapy", "Family Therapy"], 4.9),
        ("Dr. Michael Ross", "Male", ["Cognitive Behavioral Therapy"], 4.5),
        ("Dr. Linda Freeman", "Female", ["Grief", "Depression"], 4.8),
        ("Dr. David Hale", "Male", ["Career Counseling", "Anxiety"], 4.7)
    ]

    for name, gender, specs, rating in doctors:
        email = f"{name.split(' ')[1].lower()}@mindwell.com"
        uid = create_user(name, email, "Counselor", gender)
        
        # Create Counselor Profile
        execute_query("INSERT INTO counselors (User_ID, License_No, Avg_Rating) VALUES (%s, %s, %s)", 
                           (uid, f"LIC-{random.randint(1000,9999)}", rating))
        # Get DB ID
        res = execute_query("SELECT Counselor_ID FROM counselors WHERE User_ID = %s", (uid,))
        cid = res[0]['Counselor_ID']
        counselor_ids.append(cid)
        
        # Add Specs
        for s in specs:
            execute_query("INSERT INTO counselor_specializations (Counselor_ID, Specialization) VALUES (%s, %s)", (cid, s))

    print("--- 3. Creating 15 Clients ---")
    client_ids = []
    client_names = [
        ("Alice Wonderland", "Female"), ("Bob Builder", "Male"), ("Charlie Puth", "Male"),
        ("Diana Prince", "Female"), ("Evan Peters", "Male"), ("Fiona Shrek", "Female"),
        ("George Martin", "Male"), ("Hannah Baker", "Female"), ("Ian Somerhalder", "Male"),
        ("Julia Roberts", "Female"), ("Kevin Hart", "Male"), ("Luna Lovegood", "Female"),
        ("Mike Ross", "Male"), ("Nora Allen", "Female"), ("Oliver Twist", "Male")
    ]

    for name, gender in client_names:
        email = f"{name.split(' ')[0].lower()}@test.com"
        uid = create_user(name, email, "Client", gender)
        
        execute_query("INSERT INTO clients (User_ID, Insurance_ID) VALUES (%s, %s)", (uid, f"INS-{random.randint(10000,99999)}"))
        res = execute_query("SELECT Client_ID FROM clients WHERE User_ID = %s", (uid,))
        clid = res[0]['Client_ID']
        client_ids.append((clid, uid)) # Store tuple (Client_ID, User_ID)

    print("--- 4. Generating Schedules (Past & Future) ---")
    today = date.today()
    
    # Generate Slots for -30 days to +14 days
    for day_offset in range(-30, 15):
        current_day = today + timedelta(days=day_offset)
        
        # Each doctor has random slots
        for cid in counselor_ids:
            # 50% chance a doctor works this day
            if random.random() > 0.5:
                # Add 2-4 slots per working day
                for _ in range(random.randint(2, 4)):
                    hour = random.randint(9, 17)
                    start = f"{hour}:00:00"
                    end = f"{hour+1}:00:00"
                    
                    execute_query("INSERT INTO available_slots (Counselor_ID, Date, Start_Time, End_Time, Is_booked) VALUES (%s, %s, %s, %s, 0)",
                                 (cid, current_day, start, end))

    print("--- 5. Simulating Appointments & History ---")
    all_slots = execute_query("SELECT Slot_ID, Date, Counselor_ID FROM available_slots")
    
    if all_slots:
        for slot in all_slots:
            slot_date = datetime.strptime(str(slot['Date']), '%Y-%m-%d').date()
            is_past = slot_date < today
            
            if is_past and random.random() > 0.3: # 70% chance past slot was booked
                client = random.choice(client_ids)
                clid, uid = client
                
                # Update Slot
                execute_query("UPDATE available_slots SET Is_booked = 1 WHERE Slot_ID = %s", (slot['Slot_ID'],))
                
                # Create Appointment
                appt_id = execute_query("INSERT INTO appointments (Client_ID, Slot_ID, Status) VALUES (%s, %s, 'Completed')", 
                                       (clid, slot['Slot_ID']))
                
                # Payment
                execute_query("INSERT INTO payments (Appointment_ID, Amount, Payment_Method, Payment_Status) VALUES (%s, 50.00, 'Credit Card', 'Completed')", (appt_id,))
                
                # Review (50% chance)
                if random.random() > 0.5:
                    rating = random.randint(3, 5)
                    comment = random.choice(REVIEWS_TEXT)
                    execute_query("INSERT INTO reviews (Counselor_ID, Client_ID, Rating, Comment) VALUES (%s, %s, %s, %s)", 
                                 (slot['Counselor_ID'], clid, rating, comment))
                
                # Assigned Resource (30% chance)
                if random.random() > 0.7:
                    res_name = random.choice(RESOURCES)
                    execute_query("INSERT INTO appointment_resources (Appointment_ID, Resource_Name) VALUES (%s, %s)", (appt_id, res_name))

    print("--- 6. Filling Client Logs (Moods, Panic, Tests) ---")
    for clid, uid in client_ids:
        # Mood Logs (5-10 per client)
        for _ in range(random.randint(5, 10)):
            # FIX: Added Random Time to prevent "Duplicate Entry" errors
            log_time = datetime.now() - timedelta(days=random.randint(1, 30), hours=random.randint(0,23), minutes=random.randint(0,59))
            score = random.randint(2, 9)
            note = random.choice(MOOD_NOTES)
            execute_query("INSERT INTO mood_logs (Client_ID, Log_Timestamp, Mood_Score, Note) VALUES (%s, %s, %s, %s)", 
                         (clid, log_time, score, note))
            
        # Panic Logs (0-3 per client)
        if random.random() > 0.7:
            for _ in range(random.randint(1, 3)):
                # FIX: Added Random Time here too
                log_time = datetime.now() - timedelta(days=random.randint(1, 60), hours=random.randint(0,23), minutes=random.randint(0,59))
                trigger = random.choice(TRIGGERS)
                execute_query("INSERT INTO panic_logs (Client_ID, Log_Timestamp, Trigger_Cause) VALUES (%s, %s, %s)", 
                             (clid, log_time, trigger))
        
        # Test Results (1-2 per client)
        execute_query("INSERT INTO test_results (Client_ID, Test_Type, Result_Date, Score_Data) VALUES (%s, %s, %s, '{}')",
                     (clid, random.choice(TEST_TYPES), today - timedelta(days=random.randint(1, 20))))

        # Notifications (FIX: Using parameters %s to handle apostrophes safely)
        execute_query("INSERT INTO notifications (User_ID, Content, Type) VALUES (%s, %s, %s)", 
                     (uid, "Don't forget your appointment next week.", 'Reminder'))
        execute_query("INSERT INTO notifications (User_ID, Content, Type) VALUES (%s, %s, %s)", 
                     (uid, "New article: Coping with Stress.", 'System'))

    print("--- 7. Populating Forum ---")
    # Get some user IDs to create posts
    user_ids = [c[1] for c in client_ids[:5]] # First 5 clients

    # Post 1
    post1_id = execute_query("INSERT INTO forum_posts (User_ID, Title, Content) VALUES (%s, %s, %s)",
                  (user_ids[0], "How do you deal with social anxiety?", "I find it really hard to be in crowded places. My heart starts racing and I just want to leave. What are some strategies that have worked for you?"))
    
    # Replies for Post 1
    execute_query("INSERT INTO forum_replies (Post_ID, User_ID, Content) VALUES (%s, %s, %s)",
                  (post1_id, user_ids[1], "I totally get that. Deep breathing exercises have really helped me. I use the 4-7-8 method."))
    execute_query("INSERT INTO forum_replies (Post_ID, User_ID, Content) VALUES (%s, %s, %s)",
                  (post1_id, user_ids[2], "For me, it's about setting small, achievable goals. Like, I'll just try to stay for 10 minutes, and if I can do that, it's a win."))

    # Post 2
    post2_id = execute_query("INSERT INTO forum_posts (User_ID, Title, Content) VALUES (%s, %s, %s)",
                  (user_ids[3], "Finding Motivation for daily tasks", "Lately, I've been struggling to find the motivation to do even simple things like laundry or cooking. It feels overwhelming. Any advice?"))
    
    # Replies for Post 2
    execute_query("INSERT INTO forum_replies (Post_ID, User_ID, Content) VALUES (%s, %s, %s)",
                  (post2_id, user_ids[4], "The '2-minute rule' has been a game-changer. If a task takes less than two minutes, just do it immediately. It builds momentum."))
    execute_query("INSERT INTO forum_replies (Post_ID, User_ID, Content) VALUES (%s, %s, %s)",
                  (post2_id, user_ids[0], "I make a to-do list and get a little dopamine hit from checking things off. Even small stuff like 'make the bed' goes on the list."))


    print("\n===========================================")
    print(" MEGA POPULATION COMPLETE ")
    print("===========================================")
    print(f"Total Counselors: {len(counselor_ids)}")
    print(f"Total Clients: {len(client_ids)}")
    print("All Passwords: password123")
    print("Example Logins:")
    print(" - Counselor: sarah@mindwell.com")
    print(" - Client:    alice@test.com")
    print(" - Client:    bob@test.com")
    print("===========================================")

if __name__ == "__main__":
    populate()