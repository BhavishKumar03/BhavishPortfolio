# Quick Start Guide

Get your portfolio running in 5 minutes!

## Local Development

### 1. Start Backend

Open a terminal and run:

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Backend will start at: `http://localhost:5000`

### 2. Start Frontend

Open another terminal and run:

```bash
cd frontend
python -m http.server 8000
```

Or if you have Node.js:
```bash
cd frontend
npx serve
```

Frontend will start at: `http://localhost:8000`

### 3. Test the Application

1. Open browser: `http://localhost:8000`
2. Click "Sign up" to register
3. Check your email (bhavishkumar1008@gmail.com) for OTP
4. Verify OTP and login
5. Explore your portfolio!

### 4. Test Admin Panel

1. Go to: `http://localhost:8000/admin-login.html`
2. Login with:
   - Email: `bhavishkumar1008@gmail.com`
   - Password: `qwert12345@$`
3. View and manage users

## Next Steps

### Customize Your Portfolio

Edit `frontend/home.html` to add your personal information:
- Name and tagline
- About section
- Skills
- Education
- Experience
- Projects
- Contact details

### Deploy to Production

Follow the detailed guide in `DEPLOYMENT_GUIDE.md`:
1. Deploy backend to Render
2. Update `frontend/config.js` with backend URL
3. Deploy frontend to Vercel

## Troubleshooting

**Backend won't start?**
- Make sure Python 3 is installed
- Check if port 5000 is available
- Verify `.env` file exists in backend folder

**Frontend won't load?**
- Check if port 8000 is available
- Try a different port: `python -m http.server 3000`
- Update the port in your browser URL

**Emails not sending?**
- Verify Gmail credentials in `.env`
- Check internet connection
- Look at backend terminal for error messages

**Can't login?**
- Make sure backend is running
- Check browser console for errors
- Verify you've verified your email with OTP

## File Structure

```
portfolio/
├── backend/          # Python Flask API
├── frontend/         # HTML/CSS/JS files
├── README.md         # Full documentation
├── DEPLOYMENT_GUIDE.md  # Deployment instructions
└── QUICKSTART.md     # This file
```

## Important Files

- `backend/app.py` - Main backend application
- `backend/.env` - Email and admin credentials
- `frontend/config.js` - Backend URL configuration
- `frontend/home.html` - Your portfolio content

## Default Credentials

**Admin Login:**
- Email: bhavishkumar1008@gmail.com
- Password: qwert12345@$

**Email for OTP:**
- All OTPs sent to registered user emails
- Check spam folder if not received

## Support

Check the main `README.md` for detailed documentation and troubleshooting.

---

Happy coding! 🚀
