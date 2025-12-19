const forgotForm = document.getElementById('forgotForm');
const resetForm = document.getElementById('resetForm');
const messageDiv = document.getElementById('message');
let userEmail = '';

function showMessage(message, type = 'error') {
    messageDiv.textContent = message;
    messageDiv.className = `message ${type}`;
    setTimeout(() => {
        messageDiv.className = 'message';
    }, 5000);
}

function setLoading(button, isLoading) {
    const btnText = button.querySelector('.btn-text');
    const loader = button.querySelector('.loader');
    
    if (isLoading) {
        btnText.style.display = 'none';
        loader.style.display = 'block';
        button.disabled = true;
    } else {
        btnText.style.display = 'inline-block';
        loader.style.display = 'none';
        button.disabled = false;
    }
}

forgotForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const submitBtn = forgotForm.querySelector('button[type="submit"]');
    const email = document.getElementById('email').value.trim();
    
    setLoading(submitBtn, true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/forgot-password`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email })
        });
        
        const data = await response.json();
        
        if (data.success) {
            userEmail = email;
            forgotForm.style.display = 'none';
            resetForm.style.display = 'block';
            showMessage(data.message, 'success');
        } else {
            showMessage(data.message, 'error');
        }
    } catch (error) {
        showMessage('Network error. Please check if backend is running.', 'error');
    } finally {
        setLoading(submitBtn, false);
    }
});

resetForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const submitBtn = resetForm.querySelector('button[type="submit"]');
    const otp = document.getElementById('otp').value.trim();
    const newPassword = document.getElementById('newPassword').value;
    const confirmPassword = document.getElementById('confirmPassword').value;
    
    if (newPassword !== confirmPassword) {
        showMessage('Passwords do not match', 'error');
        return;
    }
    
    if (newPassword.length < 6) {
        showMessage('Password must be at least 6 characters', 'error');
        return;
    }
    
    if (otp.length !== 6) {
        showMessage('OTP must be 6 digits', 'error');
        return;
    }
    
    setLoading(submitBtn, true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/reset-password`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email: userEmail, otp, new_password: newPassword })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showMessage(data.message, 'success');
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 2000);
        } else {
            showMessage(data.message, 'error');
        }
    } catch (error) {
        showMessage('Network error. Please try again.', 'error');
    } finally {
        setLoading(submitBtn, false);
    }
});
