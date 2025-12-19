# Portfolio Backend

Flask-based backend API for portfolio authentication system.

## Features
- User registration with OTP verification
- Login/Logout
- Password reset with OTP
- Admin panel
- JSON-based storage
- Email notifications via SMTP

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env` file

3. Run the server:
```bash
python app.py
```

## Deployment to Render

1. Push code to GitHub
2. Create new Web Service on Render
3. Connect your repository
4. Add environment variables from `.env`
5. Deploy

## API Endpoints

- POST `/api/register` - Register new user
- POST `/api/verify-otp` - Verify email OTP
- POST `/api/login` - User login
- POST `/api/admin/login` - Admin login
- POST `/api/forgot-password` - Request password reset
- POST `/api/reset-password` - Reset password with OTP
- GET `/api/profile` - Get user profile (requires auth)
- GET `/api/admin/users` - Get all users (admin only)
- DELETE `/api/admin/users/<email>` - Delete user (admin only)
- POST `/api/logout` - Logout
- GET `/api/health` - Health check
