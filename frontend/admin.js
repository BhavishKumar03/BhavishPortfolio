const token = localStorage.getItem('token');
const user = JSON.parse(localStorage.getItem('user') || '{}');
const messageDiv = document.getElementById('message');

if (!token || !user.is_admin) {
    window.location.href = 'index.html';
}

function showMessage(message, type = 'error') {
    messageDiv.textContent = message;
    messageDiv.className = `message ${type}`;
    setTimeout(() => {
        messageDiv.className = 'message';
    }, 5000);
}

async function loadUsers() {
    const tbody = document.getElementById('usersTableBody');
    tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; padding: 40px; color: var(--text-secondary);">Loading users...</td></tr>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/users`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            if (data.users.length === 0) {
                tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; padding: 40px; color: var(--text-secondary);">No users found</td></tr>';
                return;
            }
            
            tbody.innerHTML = data.users.map(user => `
                <tr>
                    <td>${user.name}</td>
                    <td>${user.email}</td>
                    <td>
                        <span class="badge ${user.verified ? 'badge-success' : 'badge-warning'}">
                            ${user.verified ? 'Verified' : 'Pending'}
                        </span>
                    </td>
                    <td>${new Date(user.created_at).toLocaleDateString()}</td>
                    <td>
                        <button class="btn-delete" onclick="deleteUser('${user.email}')">Delete</button>
                    </td>
                </tr>
            `).join('');
        } else {
            if (response.status === 401 || response.status === 403) {
                localStorage.removeItem('token');
                localStorage.removeItem('user');
                window.location.href = 'index.html';
            } else {
                showMessage(data.message, 'error');
            }
        }
    } catch (error) {
        showMessage('Network error. Please check if backend is running.', 'error');
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; padding: 40px; color: var(--error-color);">Failed to load users</td></tr>';
    }
}

async function deleteUser(email) {
    if (!confirm(`Are you sure you want to delete user: ${email}?`)) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/users/${encodeURIComponent(email)}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            showMessage('User deleted successfully', 'success');
            loadUsers();
        } else {
            showMessage(data.message, 'error');
        }
    } catch (error) {
        showMessage('Network error. Please try again.', 'error');
    }
}

function logout() {
    fetch(`${API_BASE_URL}/logout`, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${token}`
        }
    }).finally(() => {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = 'index.html';
    });
}

loadUsers();
