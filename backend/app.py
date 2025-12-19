from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string
from datetime import datetime, timedelta
from functools import wraps
import secrets
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://localhost:8000",  # Local development
            "https://bhavish-portfolio-kbm2.vercel.app/"  # Your Vercel URL
        ]
    }
})

# API configuration
API_PREFIX = '/api'

# File paths
USERS_FILE = 'data/users.json'
OTP_FILE = 'data/otps.json'
SESSIONS_FILE = 'data/sessions.json'

# Email configuration
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
SMTP_USER = os.getenv('SMTP_USER')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD')
SENDER_EMAIL = os.getenv('SENDER_EMAIL')
ADMIN_EMAIL = os.getenv('SMTP_USER')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD')

def init_files():
    os.makedirs('data', exist_ok=True)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'w') as f:
            json.dump([], f)
    if not os.path.exists(OTP_FILE):
        with open(OTP_FILE, 'w') as f:
            json.dump({}, f)
    if not os.path.exists(SESSIONS_FILE):
        with open(SESSIONS_FILE, 'w') as f:
            json.dump({}, f)

def load_json(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except:
        return [] if filename == USERS_FILE else {}

def save_json(filename, data):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def generate_otp():
    return ''.join(random.choices(string.digits, k=6))

def generate_session_token():
    return secrets.token_urlsafe(32)

def send_email(to_email, subject, body):
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False

def verify_session(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'success': False, 'message': 'No token provided'}), 401
        
        token = token.replace('Bearer ', '')
        sessions = load_json(SESSIONS_FILE)
        
        if token not in sessions:
            return jsonify({'success': False, 'message': 'Invalid session'}), 401
        
        session = sessions[token]
        if datetime.fromisoformat(session['expires']) < datetime.now():
            del sessions[token]
            save_json(SESSIONS_FILE, sessions)
            return jsonify({'success': False, 'message': 'Session expired'}), 401
        
        request.user_email = session['email']
        request.is_admin = session.get('is_admin', False)
        return f(*args, **kwargs)
    
    return decorated_function

@app.route(f'{API_PREFIX}/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email', '').lower().strip()
    password = data.get('password', '')
    name = data.get('name', '')
    
    if not email or not password or not name:
        return jsonify({'success': False, 'message': 'All fields are required'})
    
    users = load_json(USERS_FILE)
    
    if any(u['email'] == email for u in users):
        return jsonify({'success': False, 'message': 'Email already registered'})
    
    otp = generate_otp()
    otps = load_json(OTP_FILE)
    otps[email] = {
        'otp': otp,
        'expires': (datetime.now() + timedelta(minutes=10)).isoformat(),
        'user_data': {'email': email, 'password': password, 'name': name, 'verified': False}
    }
    save_json(OTP_FILE, otps)
    
    email_body = f"""
    <html>
        <body style="font-family: Arial, sans-serif; padding: 20px; background-color: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                <h2 style="color: #333; text-align: center;">Welcome to My Portfolio!</h2>
                <p style="color: #666; font-size: 16px;">Hi {name},</p>
                <p style="color: #666; font-size: 16px;">Thank you for registering. Your OTP for email verification is:</p>
                <div style="background-color: #f0f0f0; padding: 20px; text-align: center; border-radius: 5px; margin: 20px 0;">
                    <h1 style="color: #4CAF50; margin: 0; letter-spacing: 5px;">{otp}</h1>
                </div>
                <p style="color: #666; font-size: 14px;">This OTP will expire in 10 minutes.</p>
                <p style="color: #666; font-size: 14px;">If you didn't request this, please ignore this email.</p>
            </div>
        </body>
    </html>
    """
    
    if send_email(email, 'Verify Your Email - Portfolio Registration', email_body):
        return jsonify({'success': True, 'message': 'OTP sent to your email'})
    else:
        return jsonify({'success': False, 'message': 'Failed to send OTP email'})

@app.route(f'{API_PREFIX}/verify-otp', methods=['POST'])
def verify_otp():
    data = request.json
    email = data.get('email', '').lower().strip()
    otp = data.get('otp', '')
    
    otps = load_json(OTP_FILE)
    
    if email not in otps:
        return jsonify({'success': False, 'message': 'No OTP found for this email'})
    
    otp_data = otps[email]
    
    if datetime.fromisoformat(otp_data['expires']) < datetime.now():
        del otps[email]
        save_json(OTP_FILE, otps)
        return jsonify({'success': False, 'message': 'OTP expired'})
    
    if otp_data['otp'] != otp:
        return jsonify({'success': False, 'message': 'Invalid OTP'})
    
    users = load_json(USERS_FILE)
    user_data = otp_data['user_data']
    user_data['verified'] = True
    user_data['created_at'] = datetime.now().isoformat()
    users.append(user_data)
    save_json(USERS_FILE, users)
    
    del otps[email]
    save_json(OTP_FILE, otps)
    
    return jsonify({'success': True, 'message': 'Email verified successfully. You can now login.'})

@app.route(f'{API_PREFIX}/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email', '').lower().strip()
    password = data.get('password', '')
    
    if not email or not password:
        return jsonify({'success': False, 'message': 'Email and password are required'})
    
    users = load_json(USERS_FILE)
    user = next((u for u in users if u['email'] == email), None)
    
    if not user:
        return jsonify({'success': False, 'message': 'Invalid email or password'})
    
    if not user.get('verified', False):
        return jsonify({'success': False, 'message': 'Email not verified'})
    
    if user['password'] != password:
        return jsonify({'success': False, 'message': 'Invalid email or password'})
    
    token = generate_session_token()
    sessions = load_json(SESSIONS_FILE)
    sessions[token] = {
        'email': email,
        'name': user['name'],
        'expires': (datetime.now() + timedelta(days=7)).isoformat(),
        'is_admin': False
    }
    save_json(SESSIONS_FILE, sessions)
    
    return jsonify({
        'success': True,
        'message': 'Login successful',
        'token': token,
        'user': {'email': email, 'name': user['name']}
    })

@app.route(f'{API_PREFIX}/admin/login', methods=['POST'])
def admin_login():
    data = request.json
    email = data.get('email', '').lower().strip()
    password = data.get('password', '')
    
    if email != ADMIN_EMAIL or password != ADMIN_PASSWORD:
        return jsonify({'success': False, 'message': 'Invalid admin credentials'})
    
    token = generate_session_token()
    sessions = load_json(SESSIONS_FILE)
    sessions[token] = {
        'email': email,
        'name': 'Admin',
        'expires': (datetime.now() + timedelta(days=7)).isoformat(),
        'is_admin': True
    }
    save_json(SESSIONS_FILE, sessions)
    
    return jsonify({
        'success': True,
        'message': 'Admin login successful',
        'token': token,
        'user': {'email': email, 'name': 'Admin', 'is_admin': True}
    })

@app.route(f'{API_PREFIX}/forgot-password', methods=['POST'])
def forgot_password():
    data = request.json
    email = data.get('email', '').lower().strip()
    
    users = load_json(USERS_FILE)
    user = next((u for u in users if u['email'] == email), None)
    
    if not user:
        return jsonify({'success': False, 'message': 'Email not found'})
    
    otp = generate_otp()
    otps = load_json(OTP_FILE)
    otps[f"reset_{email}"] = {
        'otp': otp,
        'expires': (datetime.now() + timedelta(minutes=10)).isoformat(),
        'email': email
    }
    save_json(OTP_FILE, otps)
    
    email_body = f"""
    <html>
        <body style="font-family: Arial, sans-serif; padding: 20px; background-color: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                <h2 style="color: #333; text-align: center;">Password Reset Request</h2>
                <p style="color: #666; font-size: 16px;">Hi {user['name']},</p>
                <p style="color: #666; font-size: 16px;">You requested to reset your password. Your OTP is:</p>
                <div style="background-color: #f0f0f0; padding: 20px; text-align: center; border-radius: 5px; margin: 20px 0;">
                    <h1 style="color: #FF5722; margin: 0; letter-spacing: 5px;">{otp}</h1>
                </div>
                <p style="color: #666; font-size: 14px;">This OTP will expire in 10 minutes.</p>
                <p style="color: #666; font-size: 14px;">If you didn't request this, please ignore this email.</p>
            </div>
        </body>
    </html>
    """
    
    if send_email(email, 'Password Reset OTP', email_body):
        return jsonify({'success': True, 'message': 'OTP sent to your email'})
    else:
        return jsonify({'success': False, 'message': 'Failed to send OTP email'})

@app.route(f'{API_PREFIX}/reset-password', methods=['POST'])
def reset_password():
    data = request.json
    email = data.get('email', '').lower().strip()
    otp = data.get('otp', '')
    new_password = data.get('new_password', '')
    
    otps = load_json(OTP_FILE)
    reset_key = f"reset_{email}"
    
    if reset_key not in otps:
        return jsonify({'success': False, 'message': 'No reset request found'})
    
    otp_data = otps[reset_key]
    
    if datetime.fromisoformat(otp_data['expires']) < datetime.now():
        del otps[reset_key]
        save_json(OTP_FILE, otps)
        return jsonify({'success': False, 'message': 'OTP expired'})
    
    if otp_data['otp'] != otp:
        return jsonify({'success': False, 'message': 'Invalid OTP'})
    
    users = load_json(USERS_FILE)
    for user in users:
        if user['email'] == email:
            user['password'] = new_password
            break
    
    save_json(USERS_FILE, users)
    del otps[reset_key]
    save_json(OTP_FILE, otps)
    
    return jsonify({'success': True, 'message': 'Password reset successful'})

@app.route(f'{API_PREFIX}/profile', methods=['GET'])
@verify_session
def get_profile():
    users = load_json(USERS_FILE)
    user = next((u for u in users if u['email'] == request.user_email), None)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'})
    
    return jsonify({
        'success': True,
        'user': {
            'email': user['email'],
            'name': user['name'],
            'created_at': user.get('created_at', '')
        }
    })

@app.route(f'{API_PREFIX}/admin/users', methods=['GET'])
@verify_session
def get_all_users():
    if not request.is_admin:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    users = load_json(USERS_FILE)
    user_list = [{
        'email': u['email'],
        'name': u['name'],
        'verified': u.get('verified', False),
        'created_at': u.get('created_at', '')
    } for u in users]
    
    return jsonify({'success': True, 'users': user_list})

@app.route(f'{API_PREFIX}/admin/users/<email>', methods=['DELETE'])
@verify_session
def delete_user(email):
    if not request.is_admin:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    users = load_json(USERS_FILE)
    users = [u for u in users if u['email'] != email.lower()]
    save_json(USERS_FILE, users)
    
    return jsonify({'success': True, 'message': 'User deleted successfully'})

@app.route(f'{API_PREFIX}/logout', methods=['POST'])
@verify_session
def logout():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    sessions = load_json(SESSIONS_FILE)
    
    if token in sessions:
        del sessions[token]
        save_json(SESSIONS_FILE, sessions)
    
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'message': 'Backend is running'})

# Health check endpoint
@app.route(f'{API_PREFIX}/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Backend is running'})

# Root endpoint
@app.route('/')
def index():
    return jsonify({
        'message': 'Welcome to the Portfolio API',
        'endpoints': [
            f'{API_PREFIX}/register (POST)',
            f'{API_PREFIX}/login (POST)',
            f'{API_PREFIX}/profile (GET)',
            f'{API_PREFIX}/admin/users (GET)',
            f'{API_PREFIX}/health (GET)'
        ]
    })

if __name__ == '__main__':
    init_files()
    app.run(debug=True, host='0.0.0.0', port=5000)
