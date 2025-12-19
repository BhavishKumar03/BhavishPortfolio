# Portfolio Website with Authentication

A modern, full-stack portfolio website with complete authentication system including OTP verification via email.

## 🌟 Features

### User Features
- **User Registration** - New users can register with email verification via OTP
- **Email OTP Verification** - 6-digit OTP sent to user's email for verification
- **User Login** - Secure login system with session management
- **Password Reset** - Forgot password functionality with OTP verification
- **Portfolio Home** - Personalized portfolio page after login
- **Responsive Design** - Beautiful UI that works on all devices

### Admin Features
- **Admin Login** - Separate admin authentication
- **User Management** - View all registered users
- **User Deletion** - Remove users from the system
- **User Status** - See verification status of all users

### Technical Features
- **JSON Storage** - All data stored in JSON files
- **Email Notifications** - Beautiful HTML emails for OTP delivery
- **Session Management** - Secure token-based authentication
- **CORS Enabled** - Frontend and backend can run separately
- **Separate Deployment** - Backend on Render, Frontend on Vercel

## 📁 Project Structure

```
portfolio/
├── backend/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   ├── render.yaml         # Render deployment config
│   ├── .env               # Environment variables
│   ├── data/              # JSON storage (auto-created)
│   │   ├── users.json
│   │   ├── otps.json
│   │   └── sessions.json
│   └── README.md
│
├── frontend/
│   ├── index.html         # Login page
│   ├── register.html      # Registration page
│   ├── forgot-password.html
│   ├── admin-login.html
│   ├── admin.html         # Admin dashboard
│   ├── home.html          # Portfolio home
│   ├── styles.css         # All styles
│   ├── config.js          # API configuration
│   ├── auth.js            # Login logic
│   ├── register.js        # Registration logic
│   ├── forgot-password.js
│   ├── admin-auth.js
│   ├── admin.js           # Admin panel logic
│   ├── home.js            # Home page logic
│   ├── vercel.json        # Vercel deployment config
│   └── README.md
│
└── .env                   # Root environment variables
```

## 🚀 Quick Start

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure `.env` file (already created with your details):
```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=bhavishkumar1008@gmail.com
SMTP_PASSWORD=kclckbtcqwcbdqww
SENDER_EMAIL=bhavishkumar1008@gmail.com
ADMIN_PASSWORD=qwert12345@$
```

4. Run the backend:
```bash
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Open `index.html` in a browser or use a local server:
```bash
# Using Python
python -m http.server 8000

# Using Node.js
npx serve
```

3. Access at `http://localhost:8000`

## 📦 Deployment

### Deploy Backend to Render

1. Push your code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com/)
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name**: portfolio-backend
   - **Root Directory**: backend
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
6. Add Environment Variables:
   - SMTP_SERVER
   - SMTP_PORT
   - SMTP_USER
   - SMTP_PASSWORD
   - SENDER_EMAIL
   - ADMIN_PASSWORD
7. Click "Create Web Service"
8. Copy the deployed URL (e.g., `https://portfolio-backend-xxxx.onrender.com`)

### Deploy Frontend to Vercel

1. Update `frontend/config.js` with your Render backend URL:
```javascript
const API_BASE_URL = 'https://your-backend-url.onrender.com/api';
```

2. Push changes to GitHub

3. Go to [Vercel Dashboard](https://vercel.com/dashboard)

4. Click "New Project"

5. Import your GitHub repository

6. Configure:
   - **Root Directory**: frontend
   - **Framework Preset**: Other

7. Click "Deploy"

8. Your frontend will be live at `https://your-project.vercel.app`

## 🔐 Admin Access

- **Email**: bhavishkumar1008@gmail.com (from .env)
- **Password**: qwert12345@$ (from .env)
- **Login URL**: `/admin-login.html`

## 📧 Email Configuration

The system uses Gmail SMTP for sending OTP emails. Make sure:
1. You're using an App Password (not your regular Gmail password)
2. 2-Factor Authentication is enabled on your Gmail account
3. App Password is generated from Google Account settings

## 🎨 Customization

### Update Portfolio Content

Edit `frontend/home.html` to customize:
- Your name and tagline
- About section
- Skills
- Education
- Experience
- Projects
- Contact information

### Change Theme Colors

Edit `frontend/styles.css` CSS variables:
```css
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --admin-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    /* ... other colors */
}
```

## 🔧 API Endpoints

### Public Endpoints
- `POST /api/register` - Register new user
- `POST /api/verify-otp` - Verify email OTP
- `POST /api/login` - User login
- `POST /api/forgot-password` - Request password reset
- `POST /api/reset-password` - Reset password with OTP
- `GET /api/health` - Health check

### Protected Endpoints (Require Authentication)
- `GET /api/profile` - Get user profile
- `POST /api/logout` - Logout user

### Admin Endpoints (Require Admin Authentication)
- `POST /api/admin/login` - Admin login
- `GET /api/admin/users` - Get all users
- `DELETE /api/admin/users/<email>` - Delete user

## 🛠️ Tech Stack

### Backend
- Python 3.x
- Flask (Web framework)
- Flask-CORS (Cross-origin support)
- Python-dotenv (Environment variables)
- Gunicorn (Production server)
- JSON (Data storage)

### Frontend
- HTML5
- CSS3 (Modern gradients, animations)
- Vanilla JavaScript (No frameworks)
- Responsive Design

## 📝 Notes

- OTP expires in 10 minutes
- Session tokens expire in 7 days
- Passwords must be at least 6 characters
- All emails are sent with beautiful HTML templates
- JSON files are created automatically on first run

## 🐛 Troubleshooting

### Backend not sending emails
- Check SMTP credentials in `.env`
- Ensure Gmail App Password is correct
- Verify 2FA is enabled on Gmail

### Frontend can't connect to backend
- Check `config.js` has correct backend URL
- Ensure backend is running
- Check CORS is enabled in backend

### Admin login not working
- Verify email matches SMTP_USER in `.env`
- Verify password matches ADMIN_PASSWORD in `.env`

## 📄 License

This project is open source and available for personal use.

## 👤 Author

Bhavish Kumar
- Email: bhavishkumar1008@gmail.com

---

**Note**: After deploying the backend to Render, remember to update the `API_BASE_URL` in `frontend/config.js` with your actual backend URL before deploying to Vercel.
