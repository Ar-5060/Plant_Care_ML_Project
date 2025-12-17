# app/routes.py

from flask import Blueprint, render_template, request, redirect, url_for, session
from datetime import datetime, date
from .models import get_all_plants, add_plant, create_user, get_user_by_username
from .utils import calculate_next_watering, is_overdue, caesar_cipher

main = Blueprint('main', __name__)


# ------------------------------
# Helper: Require login
# ------------------------------

def require_login():
    if 'username' not in session:
        return False
    return True


# ------------------------------
# Dashboard (show decrypted notes)
# ------------------------------

@main.route('/')
def dashboard():
    if not require_login():
        return redirect(url_for('main.login'))

    plants = get_all_plants()
    enriched_plants = []

    for p in plants:
        last_watered = p['last_watered']
        freq = p['watering_frequency']
        next_water = calculate_next_watering(last_watered, freq)
        overdue = is_overdue(next_water)

        # decrypt plant note if exists
        notes_plain = None
        if p.get('notes'):
            notes_plain = caesar_cipher(p['notes'], shift=3, mode='decrypt')

        enriched_plants.append({
            **p,
            "next_watering": next_water,
            "overdue": overdue,
            "notes_plain": notes_plain
        })

    return render_template(
        'dashboard.html',
        plants=enriched_plants,
        current_date=date.today()
    )


# ------------------------------
# Add Plant (encrypt notes)
# ------------------------------

@main.route('/add', methods=['GET', 'POST'])
def add_plant_view():
    if not require_login():
        return redirect(url_for('main.login'))

    if request.method == 'POST':
        plant_name = request.form.get('plant_name')
        watering_frequency = int(request.form.get('watering_frequency'))
        last_watered_str = request.form.get('last_watered')
        last_watered = datetime.strptime(last_watered_str, "%Y-%m-%d").date()

        # Read notes text
        notes_plain = request.form.get('notes', '').strip()

        # Encrypt notes
        if notes_plain:
            notes_encrypted = caesar_cipher(notes_plain, shift=3, mode='encrypt')
        else:
            notes_encrypted = None

        add_plant(plant_name, watering_frequency, last_watered, notes_encrypted)
        return redirect(url_for('main.dashboard'))

    return render_template('add_plant.html')


# ------------------------------
# Register (Caesar encrypt password)
# ------------------------------

@main.route('/register', methods=['GET', 'POST'])
def register():
    error = None

    if request.method == 'POST':
        username = request.form.get('username').strip()
        password = request.form.get('password')

        if not username or not password:
            error = "Username and password are required."
        else:
            existing = get_user_by_username(username)
            if existing:
                error = "Username already taken."
            else:
                # Encrypt password using Caesar cipher (shift 3)
                password_cipher = caesar_cipher(password, shift=3, mode='encrypt')
                create_user(username, password_cipher)
                session['username'] = username
                return redirect(url_for('main.dashboard'))

    return render_template('register.html', error=error)


# ------------------------------
# Login (encrypt input and compare)
# ------------------------------

@main.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    username_value = ""

    if request.method == 'POST':
        username = request.form.get('username').strip()
        password = request.form.get('password')
        username_value = username

        user = get_user_by_username(username)

        if user:
            # Encrypt entered password
            password_cipher_input = caesar_cipher(password, shift=3, mode='encrypt')

            if password_cipher_input == user['password_cipher']:
                session['username'] = username
                return redirect(url_for('main.dashboard'))

        error = "Invalid username or password."

    return render_template('login.html', error=error, username=username_value)


# ------------------------------
# Logout
# ------------------------------

@main.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.login'))
