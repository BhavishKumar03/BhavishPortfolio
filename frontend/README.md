# Portfolio Frontend

Modern, responsive portfolio website with authentication system.

## Features
- Beautiful gradient UI with dark theme
- User registration with email OTP verification
- Login/Logout functionality
- Password reset with OTP
- Admin panel for user management
- Responsive design for all devices

## Setup

1. Update `config.js` with your backend URL:
```javascript
const API_BASE_URL = 'https://your-backend-url.onrender.com/api';
```

2. For local development:
```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

## Deployment to Vercel

### Method 1: Using Vercel CLI
```bash
npm install -g vercel
cd frontend
vercel
```

### Method 2: Using Vercel Dashboard
1. Go to https://vercel.com
2. Click "New Project"
3. Import your GitHub repository
4. Set root directory to `frontend`
5. Deploy

### After Deployment
1. Deploy your backend to Render first
2. Get the backend URL from Render
3. Update `config.js` with the backend URL:
```javascript
const API_BASE_URL = 'https://your-backend-url.onrender.com/api';
```
4. Redeploy to Vercel

## Pages

- **index.html** - Login page
- **register.html** - Registration with OTP verification
- **forgot-password.html** - Password reset with OTP
- **home.html** - User portfolio home page
- **admin-login.html** - Admin login
- **admin.html** - Admin dashboard for user management

## Customization

You can customize the portfolio content by editing the text in `home.html`:
- Portfolio name and tagline
- About section
- Skills
- Education
- Experience
- Projects
- Contact information

## Browser Support
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
