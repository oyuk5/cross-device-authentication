// Registration: 3-step flow (account → QR → verify)
let registrationUserId = null;

const step1Container = document.getElementById('step1-account');
if (step1Container) {
    const step1Button = step1Container.querySelector('button');
    step1Button.addEventListener('click', async () => {
        const username = step1Container.querySelector('input[name="username"]').value.trim();
        const password = step1Container.querySelector('input[name="password"]').value;
        const msg = document.getElementById('auth-message');

        try {
            const res = await fetch('/api/register', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password }),
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Registration failed');

            registrationUserId = data.user_id;
            document.getElementById('qr-image').src = data.qr_data_url;
            step1Container.style.display = 'none';
            document.getElementById('step2-qr').style.display = '';
            msg.textContent = '';
        } catch (err) {
            msg.style.color = 'red';
            msg.textContent = err.message;
        }
    });
}

const step2Container = document.getElementById('step2-qr');
if (step2Container) {
    const step2Button = step2Container.querySelector('button');
    step2Button.addEventListener('click', () => {
        step2Container.style.display = 'none';
        document.getElementById('step3-verify').style.display = '';
    });
}

const step3Container = document.getElementById('step3-verify');
if (step3Container) {
    const step3Button = step3Container.querySelector('button');
    step3Button.addEventListener('click', async () => {
        const code = document.getElementById('mfa-code').value;
        const msg = document.getElementById('auth-message');

        try {
            const res = await fetch('/api/mfa/verify-setup', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ user_id: registrationUserId, code }),
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Verification failed');

            msg.style.color = 'green';
            msg.textContent = 'MFA enrolled. Redirecting to login...';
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

// MFA verification during login
const mfaLoginForm = document.getElementById('mfa-login-form');
if (mfaLoginForm) {
    mfaLoginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const code = document.getElementById('mfa-login-code').value;
        const msg = document.getElementById('mfa-message');
        const token = localStorage.getItem('access_token');

        if (!token) {
            msg.style.color = 'red';
            msg.textContent = 'No active session. Please log in first.';
            return;
        }

        try {
            const res = await fetch('/api/mfa/verify-login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`,
                },
                body: JSON.stringify({ code }),
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Verification failed');

            window.location.href = '/';
        } catch (err) {
            msg.style.color = 'red';
            msg.textContent = err.message;
        }
    });
}