const API_URL = "http://127.0.0.1:5000";
let currentUser = JSON.parse(localStorage.getItem('user')); // Check if logged in

// --- ON LOAD ---
document.addEventListener('DOMContentLoaded', () => {
    updateNav();
    if (document.getElementById('counselorList')) loadCounselors();
    if (document.getElementById('moodChart')) loadClientDashboard();
});

// --- NAVIGATION ---
function updateNav() {
    const btn = document.getElementById('loginBtn');
    if (currentUser) {
        btn.textContent = "Logout";
        btn.href = "#";
        btn.onclick = logout;
    }
}

function checkAuth() {
    if (currentUser) {
        if (currentUser.role === 'Client') window.location.href = '/dashboard/client';
        else window.location.href = '/dashboard/counselor';
    } else {
        window.location.href = '/login-page';
    }
}

// --- LOGIN ---
async function performLogin() {
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    const res = await fetch(`${API_URL}/auth/login`, {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ email, password })
    });
    const data = await res.json();
    
    if (data.status === 'success') {
        localStorage.setItem('user', JSON.stringify(data.user));
        window.location.href = '/'; // Go Home
    } else {
        document.getElementById('loginMsg').textContent = data.message;
    }
}

function logout() {
    localStorage.removeItem('user');
    window.location.href = '/';
}

// --- HOMEPAGE DATA ---
async function loadCounselors() {
    const res = await fetch(`${API_URL}/counselor/list`);
    const data = await res.json();
    const container = document.getElementById('counselorList');
    container.innerHTML = "";
    
    data.counselors.forEach(c => {
        const html = `
            <div class="card">
                <h3>${c.Name}</h3>
                <p>${c.specializations.join(', ')}</p>
                <div class="rating">⭐ ${c.Avg_Rating}</div>
            </div>
        `;
        container.innerHTML += html;
    });
}

// --- CHATBOT ---
function toggleChat() {
    const box = document.getElementById('chatBox');
    box.style.display = box.style.display === 'flex' ? 'none' : 'flex';
}

async function sendChat() {
    if (!currentUser) { alert("Please Login to Chat"); return; }
    
    const input = document.getElementById('aiInput');
    const body = document.getElementById('chatBody');
    const msg = input.value;
    if (!msg) return;

    body.innerHTML += `<div class="msg user">${msg}</div>`;
    input.value = "";
    body.scrollTop = body.scrollHeight;

    // Call Backend
    const res = await fetch(`${API_URL}/ai/chat`, {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ user_id: currentUser.user_id, message: msg })
    });
    const data = await res.json();
    
    if (data.status === 'success') {
        body.innerHTML += `<div class="msg ai">${data.reply}</div>`;
    } else {
        body.innerHTML += `<div class="msg ai" style="color:red">${data.message}</div>`;
    }
    body.scrollTop = body.scrollHeight;
}

async function triggerPanic() {
    if (!currentUser) { alert("Please login for help."); return; }
    await fetch(`${API_URL}/ai/chat`, {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ user_id: currentUser.user_id, message: "PANIC" })
    });
    alert("Panic Signal Sent! A counselor has been notified.");
    toggleChat();
}

// --- DASHBOARD CHARTS ---
async function loadClientDashboard() {
    if (!currentUser) return;
    document.getElementById('userName').innerText = currentUser.name;

    // Fetch Appointments
    const resAppt = await fetch(`${API_URL}/booking/my-appointments/${currentUser.role_specific_id}`);
    const dataAppt = await resAppt.json();
    document.getElementById('apptCount').innerText = dataAppt.appointments.length;
    
    const apptHtml = dataAppt.appointments.map(a => `<div class="stat-box"><b>${a.Date}</b> at ${a.Start_Time} with ${a.Counselor_Name}</div>`).join('');
    document.getElementById('apptList').innerHTML = apptHtml || "No appointments.";

    // Render Chart (Mock Data for Demo - In real app, fetch from /mood-logs)
    const ctx = document.getElementById('moodChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            datasets: [{
                label: 'Mood Score',
                data: [3, 5, 4, 7, 8, 6, 7], // Example data
                borderColor: '#6c5ce7',
                tension: 0.3
            }]
        }
    });
}