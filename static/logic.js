const API = "http://127.0.0.1:5000";

// --- USER SIMULATION ---
const CURRENT_USER = { 
    user_id: 14,          
    role_specific_id: 1,  
    role: 'Client',
    name: 'Alice'
}; 

document.addEventListener('DOMContentLoaded', () => {
    const path = window.location.pathname;

    // 1. Set Name on Dashboard
    const nameDisplay = document.getElementById('user-name-display');
    if(nameDisplay) nameDisplay.innerText = CURRENT_USER.name.toUpperCase();

    // 2. Load Page Specific Data
    if(path.includes('counselors')) loadCounselors();
    if(path.includes('appointments')) loadAppointments();
    if(path.includes('journal')) setupJournal();
    if(path.includes('notifications')) loadNotifications();
    if(path.includes('mood')) setupMood();
    if(path.includes('profile')) loadProfile(); // <--- NEW
    if(path.includes('login')) setupLogin();
});

// --- PROFILE PAGE ---
async function loadProfile() {
    const inputs = {
        name: document.getElementById('prof-name'),
        email: document.getElementById('prof-email'),
        phone: document.getElementById('prof-phone'),
        role: document.getElementById('prof-role'),
        ins: document.getElementById('prof-ins')
    };

    if(!inputs.name) return; // Not on profile page

    inputs.name.value = "Loading...";

    try {
        const res = await fetch(`${API}/client/profile/${CURRENT_USER.user_id}`);
        const data = await res.json();

        if(data.status === 'success') {
            const p = data.profile;
            inputs.name.value = p.Name;
            inputs.email.value = p.Email;
            inputs.phone.value = p.Phone;
            inputs.role.value = p.Role_type;
            inputs.ins.value = p.Insurance_ID || "N/A";
        }
    } catch(e) {
        inputs.name.value = "Error loading data";
    }
}

// --- LOGIN LOGIC ---
function setupLogin() {
    const loginBtn = document.getElementById('perform-login-btn');
    if (loginBtn) {
        loginBtn.onclick = async () => {
            const email = document.getElementById('login-email').value;
            const password = document.getElementById('login-pass').value;

            if (!email || !password) return alert("Please enter credentials.");

            loginBtn.innerText = "Signing in...";
            try {
                const res = await fetch(`${API}/auth/login`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ email: email, password: password })
                });
                
                const data = await res.json();

                if (data.status === 'success') {
                    alert("Welcome " + data.user.name);
                    window.location.href = "dashboard.html";
                } else {
                    alert("Error: " + data.message);
                    loginBtn.innerText = "Sign In";
                }
            } catch (e) {
                alert("Server Error");
                loginBtn.innerText = "Sign In";
            }
        };
    }
}

// --- COUNSELORS PAGE ---
async function loadCounselors() {
    const container = document.querySelector('.list-grid');
    if(!container) return;
    container.innerHTML = '<p style="color:white; padding:20px;">Loading Counselors...</p>';
    
    try {
        const res = await fetch(`${API}/counselor/list`);
        const data = await res.json();
        
        container.innerHTML = data.counselors.map(c => `
            <div class="list-card">
                <h3>${c.Name}</h3>
                <p><strong>License:</strong> ${c.License_No}</p>
                <p><strong>Specialization:</strong> ${c.specializations.join(', ')}</p>
                <p><strong>Rating:</strong> ⭐ ${c.Avg_Rating}</p>
                <a href="available-slots.html" class="resource-btn" style="margin-top: 1rem;">View Slots</a>
            </div>
        `).join('');
    } catch (e) { container.innerHTML = '<p>Error loading data.</p>'; }
}

// --- APPOINTMENTS PAGE ---
async function loadAppointments() {
    const tbody = document.querySelector('.data-table tbody');
    if(!tbody) return;
    tbody.innerHTML = '<tr><td colspan="5">Loading...</td></tr>';
    
    try {
        const res = await fetch(`${API}/booking/my-appointments/${CURRENT_USER.role_specific_id}`);
        const data = await res.json();
        
        if(data.appointments.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5">No appointments found.</td></tr>';
            return;
        }
        tbody.innerHTML = data.appointments.map(a => `
            <tr>
                <td>${a.Date}</td>
                <td>${a.Counselor_Name}</td>
                <td>${a.Start_Time}</td>
                <td>${a.Status || 'Scheduled'}</td>
                <td><button class="table-btn">Details</button></td>
            </tr>
        `).join('');
    } catch (e) { tbody.innerHTML = '<tr><td colspan="5">Error.</td></tr>'; }
}

// --- JOURNAL PAGE ---
function setupJournal() {
    loadJournalEntries();
    const btn = document.getElementById('save-journal-btn');
    if(btn) {
        btn.onclick = async () => {
            const text = document.getElementById('journal-input').value;
            if(!text) return alert("Write something!");
            await fetch(`${API}/client/journal/add`, {
                method:'POST', headers:{'Content-Type':'application/json'},
                body: JSON.stringify({client_id: CURRENT_USER.role_specific_id, text: text})
            });
            alert("Saved!");
            location.reload();
        };
    }
}

async function loadJournalEntries() {
    const res = await fetch(`${API}/client/journal/list/${CURRENT_USER.role_specific_id}`);
    const data = await res.json();
    const titles = document.querySelectorAll('.content-title');
    let targetTitle = null;
    titles.forEach(t => { if(t.innerText.includes('Journal Entries')) targetTitle = t; });

    if(targetTitle && data.logs) {
        const html = data.logs.map(log => `
            <div class="entry-card" style="border-left: 4px solid #00b894;">
                <div class="entry-header"><span class="entry-date">${log.Log_Timestamp}</span></div>
                <div class="entry-content"><p>${log.Entry_Text}</p></div>
            </div>
        `).join('');
        targetTitle.insertAdjacentHTML('afterend', html);
    }
}

// --- MOOD PAGE ---
function setupMood() {
    loadMoodHistory();
    const btn = document.getElementById('save-mood-btn');
    if(btn) {
        btn.onclick = async () => {
            const score = document.getElementById('mood-score').value;
            const note = document.getElementById('mood-note').value;
            if(!score) return alert("Score required");
            await fetch(`${API}/client/mood/add`, {
                method:'POST', headers:{'Content-Type':'application/json'},
                body: JSON.stringify({client_id: CURRENT_USER.role_specific_id, score: score, note: note})
            });
            alert("Tracked!");
            location.reload();
        }
    }
}

async function loadMoodHistory() {
    const res = await fetch(`${API}/client/mood/list/${CURRENT_USER.role_specific_id}`);
    const data = await res.json();
    const titles = document.querySelectorAll('.content-title');
    let targetTitle = null;
    titles.forEach(t => { if(t.innerText.includes('Mood History')) targetTitle = t; });

    if(targetTitle && data.logs) {
        const html = data.logs.map(log => `
            <div class="entry-card">
                <div class="entry-header"><span class="entry-date">${log.Log_Timestamp}</span></div>
                <div class="entry-content"><p><strong>Score:</strong> ${log.Mood_Score}/10</p><p>${log.Note}</p></div>
            </div>
        `).join('');
        targetTitle.insertAdjacentHTML('afterend', html);
    }
}

// --- NOTIFICATIONS PAGE ---
async function loadNotifications() {
    const list = document.querySelector('.notification-list');
    if(!list) return;
    list.innerHTML = '<li>Loading...</li>';
    const res = await fetch(`${API}/client/notifications/${CURRENT_USER.user_id}`);
    const data = await res.json();
    if(data.notifications.length === 0) { list.innerHTML = '<li>No new notifications.</li>'; return; }
    list.innerHTML = data.notifications.map(n => `
        <li class="notification-item">
            <h4 style="color: #264414;">${n.Type}</h4>
            <p>${n.Content}</p>
            <p style="font-size:0.8rem; opacity:0.7;">${n.Time}</p>
        </li>
    `).join('');
}