# Deployment Guide

Step-by-step guide to deploy your portfolio website.

## Prerequisites

1. GitHub account
2. Render account (free tier available)
3. Vercel account (free tier available)
4. Gmail account with App Password

## Step 1: Prepare Your Code

1. Initialize Git repository (if not already done):
```bash
cd d:\Projects\portfolio
git init
git add .
git commit -m "Initial commit: Portfolio with authentication"
```

2. Create a new repository on GitHub

3. Push your code:
```bash
git remote add origin https://github.com/yourusername/portfolio.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy Backend to Render

### 2.1 Create Web Service

1. Go to https://dashboard.render.com/
2. Click "New +" button → Select "Web Service"
3. Click "Connect GitHub" and authorize Render
4. Select your portfolio repository
5. Click "Connect"

### 2.2 Configure Service

Fill in the following details:

- **Name**: `portfolio-backend` (or any name you prefer)
- **Region**: Choose closest to your location
- **Branch**: `main`
- **Root Directory**: `backend`
- **Runtime**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app`
- **Instance Type**: `Free`

### 2.3 Add Environment Variables

Click "Advanced" → "Add Environment Variable" and add these:

| Key | Value |
|-----|-------|
| SMTP_SERVER | smtp.gmail.com |
| SMTP_PORT | 587 |
| SMTP_USER | bhavishkumar1008@gmail.com |
| SMTP_PASSWORD | kclckbtcqwcbdqww |
| SENDER_EMAIL | bhavishkumar1008@gmail.com |
| ADMIN_PASSWORD | qwert12345@$ |

### 2.4 Deploy

1. Click "Create Web Service"
2. Wait for deployment (5-10 minutes)
3. Once deployed, copy your backend URL
   - It will look like: `https://portfolio-backend-xxxx.onrender.com`

### 2.5 Test Backend

Visit: `https://your-backend-url.onrender.com/api/health`

You should see:
```json
{
  "status": "healthy",
  "message": "Backend is running"
}
```

## Step 3: Update Frontend Configuration

1. Open `frontend/config.js`

2. Replace the API_BASE_URL with your Render backend URL:
```javascript
const API_BASE_URL = 'https://portfolio-backend-xxxx.onrender.com/api';
```

3. Save the file

4. Commit and push changes:
```bash
git add frontend/config.js
git commit -m "Update backend URL for production"
git push
```

## Step 4: Deploy Frontend to Vercel

### 4.1 Using Vercel Dashboard (Recommended)

1. Go to https://vercel.com/dashboard
2. Click "Add New..." → "Project"
3. Click "Import Git Repository"
4. Select your portfolio repository
5. Click "Import"

### 4.2 Configure Project

- **Project Name**: `portfolio` (or any name)
- **Framework Preset**: `Other`
- **Root Directory**: Click "Edit" → Select `frontend`
- **Build Command**: Leave empty
- **Output Directory**: Leave empty
- **Install Command**: Leave empty

### 4.3 Deploy

1. Click "Deploy"
2. Wait for deployment (2-3 minutes)
3. Once deployed, you'll get a URL like: `https://portfolio-xxxx.vercel.app`

### 4.4 Using Vercel CLI (Alternative)

```bash
# Install Vercel CLI
npm install -g vercel

# Navigate to frontend
cd frontend

# Deploy
vercel

# Follow the prompts:
# - Set up and deploy? Yes
# - Which scope? Your account
# - Link to existing project? No
# - Project name? portfolio
# - Directory? ./
# - Override settings? No

# For production deployment
vercel --prod
```

## Step 5: Test Your Deployment

### Test User Flow

1. Visit your Vercel URL
2. Click "Sign up" → Register with your email
3. Check your email for OTP
4. Verify OTP
5. Login with credentials
6. You should see the portfolio home page

### Test Admin Flow

1. Go to `/admin-login.html`
2. Login with:
   - Email: bhavishkumar1008@gmail.com
   - Password: qwert12345@$
3. You should see the admin dashboard with user list

### Test Password Reset

1. Go to login page
2. Click "Forgot password?"
3. Enter your email
4. Check email for OTP
5. Reset password

## Step 6: Custom Domain (Optional)

### For Vercel (Frontend)

1. Go to Vercel Dashboard → Your Project
2. Click "Settings" → "Domains"
3. Add your custom domain
4. Follow DNS configuration instructions

### For Render (Backend)

1. Go to Render Dashboard → Your Service
2. Click "Settings" → "Custom Domain"
3. Add your custom domain
4. Update DNS records as instructed

## Troubleshooting

### Backend Issues

**Issue**: Emails not sending
- **Solution**: Verify Gmail App Password is correct
- Check 2FA is enabled on Gmail account
- Generate new App Password if needed

**Issue**: Backend not starting
- **Solution**: Check Render logs
- Verify all environment variables are set
- Ensure `requirements.txt` is in backend folder

### Frontend Issues

**Issue**: Can't connect to backend
- **Solution**: Check `config.js` has correct backend URL
- Ensure backend is deployed and running
- Check browser console for CORS errors

**Issue**: 404 errors on page refresh
- **Solution**: Vercel should handle this automatically
- If not, check `vercel.json` is present

### Email Issues

**Issue**: OTP emails going to spam
- **Solution**: This is normal for new domains
- Ask users to check spam folder
- Mark as "Not Spam" to train Gmail

**Issue**: Gmail blocking login
- **Solution**: Use App Password, not regular password
- Enable "Less secure app access" (not recommended)
- Use App Password (recommended)

## Monitoring

### Render

- View logs: Dashboard → Your Service → Logs
- Check metrics: Dashboard → Your Service → Metrics
- Set up alerts: Dashboard → Your Service → Settings → Alerts

### Vercel

- View analytics: Dashboard → Your Project → Analytics
- Check deployments: Dashboard → Your Project → Deployments
- View logs: Click on any deployment → View Function Logs

## Updating Your Site

### Update Backend

```bash
# Make changes to backend code
git add backend/
git commit -m "Update backend"
git push
```

Render will automatically redeploy.

### Update Frontend

```bash
# Make changes to frontend code
git add frontend/
git commit -m "Update frontend"
git push
```

Vercel will automatically redeploy.

## Cost Estimate

- **Render Free Tier**: 750 hours/month (enough for one service)
- **Vercel Free Tier**: Unlimited for personal projects
- **Total Cost**: $0/month for free tiers

### Render Free Tier Limitations

- Service spins down after 15 minutes of inactivity
- First request after spin-down takes 30-60 seconds
- 750 hours/month limit

### Upgrade Options

If you need better performance:
- **Render Starter**: $7/month (always on, no spin-down)
- **Vercel Pro**: $20/month (better analytics, more bandwidth)

## Security Notes

1. **Never commit `.env` files** to Git (already in `.gitignore`)
2. **Use environment variables** for all secrets
3. **Rotate passwords** regularly
4. **Monitor access logs** for suspicious activity
5. **Keep dependencies updated**

## Support

If you encounter issues:
1. Check Render logs for backend errors
2. Check browser console for frontend errors
3. Verify all environment variables are set correctly
4. Test backend health endpoint
5. Check CORS configuration

---

**Congratulations!** Your portfolio is now live! 🎉

- Frontend: https://your-project.vercel.app
- Backend: https://your-backend.onrender.com
- Admin Panel: https://your-project.vercel.app/admin-login.html
