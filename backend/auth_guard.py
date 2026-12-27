# KrishiConnect AI - API access control
# Every /api route needs a login token, except the ones in PUBLIC_PATHS.
import os
import secrets

from flask import g, jsonify, request
from itsdangerous import BadSignature, URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_db

TOKEN_MAX_AGE = 12 * 60 * 60  # 12 hours
PUBLIC_PATHS = {
    '/api/health',
    '/api/auth/login',
    '/api/auth/register',
    '/api/webhook/twilio',  # called by Twilio, not by our users
}

# Without AUTH_SECRET a random key is used, so logins end when the server restarts
_signer = URLSafeTimedSerializer(os.getenv('AUTH_SECRET') or secrets.token_hex(32), salt='login')


def hash_password(password):
    return generate_password_hash(password)


def verify_password(stored_hash, password):
    return check_password_hash(stored_hash, password)


def create_token(user):
    return _signer.dumps({'id': user['id']})


def _user_from_token():
    header = request.headers.get('Authorization', '')
    token = header[7:] if header.startswith('Bearer ') else ''
    if not token:
        return None
    try:
        user_id = _signer.loads(token, max_age=TOKEN_MAX_AGE)['id']
    except BadSignature:
        return None
    conn = get_db()
    user = conn.execute(
        "SELECT id, name, role FROM users WHERE id = ? AND status = 'approved'", (user_id,)
    ).fetchone()
    conn.close()
    return user


def _check_access():
    if request.method == 'OPTIONS' or not request.path.startswith('/api/'):
        return None
    if request.path in PUBLIC_PATHS:
        return None
    user = _user_from_token()
    if user is None:
        return jsonify({'error': 'Please log in'}), 401
    if request.path.startswith('/api/admin/') and user['role'] != 'admin':
        return jsonify({'error': 'Admin access required'}), 403
    g.user = user
    return None


def seed_admin():
    """Create or update the admin from ADMIN_EMAIL and ADMIN_PASSWORD."""
    email = os.getenv('ADMIN_EMAIL', '').strip().lower()
    password = os.getenv('ADMIN_PASSWORD', '')
    if not email or not password:
        print('[AUTH] ADMIN_EMAIL or ADMIN_PASSWORD not set. No admin was created.')
        return
    if len(password) < 10:
        print('[AUTH] ADMIN_PASSWORD must have at least 10 characters. No admin was created.')
        return
    conn = get_db()
    conn.execute("""
        INSERT INTO users (name, email, password_hash, role, status)
        VALUES ('Admin', ?, ?, 'admin', 'approved')
        ON CONFLICT(email) DO UPDATE SET
            password_hash = excluded.password_hash, role = 'admin', status = 'approved'
    """, (email, hash_password(password)))
    conn.commit()
    conn.close()


def init_auth(app):
    app.before_request(_check_access)
    try:
        seed_admin()
    except Exception as exc:  # tables do not exist until the database is built
        print(f'[AUTH] Admin not created yet: {exc}')
