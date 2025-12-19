const registerForm = document.getElementById('registerForm');
const otpForm = document.getElementById('otpForm');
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

registerForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const submitBtn = registerForm.querySelector('button[type="submit"]');
    const name = document.getElementById('name').value.trim();
    const email = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirmPassword').value;
    
    if (password !== confirmPassword) {
        showMessage('Passwords do not match', 'error');
        return;
    }
    
    if (password.length < 6) {
        showMessage('Password must be at least 6 characters', 'error');
        return;
    }
    
    setLoading(submitBtn, true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            userEmail = email;
            registerForm.style.display = 'none';
            otpForm.style.display = 'block';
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

otpForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const submitBtn = otpForm.querySelector('button[type="submit"]');
    const otp = document.getElementById('otp').value.trim();
    
    if (otp.length !== 6) {
        showMessage('OTP must be 6 digits', 'error');
        return;
    }
    
    setLoading(submitBtn, true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/verify-otp`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email: userEmail, otp })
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

document.getElementById('resendOtp').addEventListener('click', async (e) => {
    e.preventDefault();
    
    const email = userEmail;
    const password = document.getElementById('password').value;
    const name = document.getElementById('name').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showMessage('OTP resent successfully', 'success');
        } else {
            showMessage(data.message, 'error');
        }
    } catch (error) {
        showMessage('Network error. Please try again.', 'error');
    }
});
