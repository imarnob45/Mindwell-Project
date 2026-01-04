from flask import Flask, render_template
from flask_cors import CORS
from auth import auth_bp
from counselor_routes import counselor_bp
from booking_routes import booking_bp
from gemini_routes import gemini_bp
from client_routes import client_bp
from forum_routes import forum_bp
from panic_routes import panic_bp
from payment_routes import payment_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(counselor_bp, url_prefix='/counselor')
app.register_blueprint(booking_bp, url_prefix='/booking')
app.register_blueprint(gemini_bp, url_prefix='/ai')
app.register_blueprint(client_bp, url_prefix='/client')
app.register_blueprint(forum_bp, url_prefix='/forum')
app.register_blueprint(panic_bp, url_prefix='/panic')
app.register_blueprint(payment_bp, url_prefix='/payment')

# --- PAGE ROUTES ---
@app.route('/')
def home(): return render_template('dashboard.html')


@app.route('/dashboard.html')
def dashboard(): return render_template('dashboard.html')

@app.route('/counselors.html')
def counselors(): return render_template('counselors.html')

@app.route('/appointments.html')
def appointments(): return render_template('appointments.html')

@app.route('/available-slots.html')
def slots(): return render_template('available-slots.html')

@app.route('/journal.html')
def journal(): return render_template('journal.html')

@app.route('/mood-logs.html')
def mood(): return render_template('mood-logs.html')

@app.route('/notifications.html')
def notifications(): return render_template('notifications.html')

@app.route('/ai-chat.html')
def chat_page(): return render_template('ai-chat.html')

@app.route('/login.html')
def login_page(): return render_template('login.html')

@app.route('/faq')
def faq(): return render_template('faq.html')

@app.route('/testimonials')
def testimonials(): return render_template('testimonials.html')

@app.route('/forum')
def forum(): return render_template('forum.html')

@app.route('/forum/post/<int:post_id>')
def forum_post(post_id): return render_template('post.html')

@app.route('/panic')
def panic_room(): return render_template('panic.html')

@app.route('/resources')
def resources(): return render_template('resources.html')

@app.route('/payment_history')
def payment_history(): return render_template('payment_history.html')

@app.route('/make_payment')
def make_payment(): return render_template('make_payment.html')

@app.route('/test_results')
def test_results(): return render_template('test_results.html')

# --- CHANGED: Points to real profile page now ---
@app.route('/profile.html')
def profile(): return render_template('profile.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)