// Handles registration form
const registerForm = document.getElementById('register-form');
if (registerForm) {
    registerForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = registerForm.querySelector('input[name="username"]').value.trim();
        const password = registerForm.querySelector('input[name="password"]').value;
        const msg = document.getElementById('auth-message');

        try {
            const res = await fetch('/api/register', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password }),
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Registration failed');

            msg.style.color = 'green';
            msg.textContent = 'Account created. Redirecting to login...';
            setTimeout(() => { window.location.href = '/login'; }, 1000);
        } catch (err) {
            msg.style.color = 'red';
            msg.textContent = err.message;
        }
    });
}

// Handles login form
const loginForm = document.getElementById('login-form');
if (loginForm) {
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = loginForm.querySelector('input[name="username"]').value.trim();
        const password = loginForm.querySelector('input[name="password"]').value;
        const msg = document.getElementById('auth-message');

        try {
            const res = await fetch('/api/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password }),
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Login failed');

            localStorage.setItem('access_token', data.access_token);
            if (data.mfa_required) {
                window.location.href = '/mfa';
            } else {
                window.location.href = '/';
            }
        } catch (err) {
            msg.style.color = 'red';
            msg.textContent = err.message;
        }
    });
}