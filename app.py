from flask import Flask, render_template, request, redirect, url_for, session, flash
import psycopg2
from psycopg2.extras import RealDictCursor
import hashlib
import os
from datetime import timedelta
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.permanent_session_lifetime = timedelta(hours=2)  # Session expires after 2 hours

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'database': 'postgres',
    'user': 'postgres',
    'password': 'admin',
    'port': '5432'
}


def get_db_connection():
    """Get database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Database connection error: {e}")
        return None


def init_db():
    """Initialize database and create tables if they don't exist"""
    conn = get_db_connection()
    if conn is None:
        return False

    try:
        cur = conn.cursor()

        # Create students table if it doesn't exist
        create_table_query = """
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            country VARCHAR(100) NOT NULL,
            roll_no VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """

        cur.execute(create_table_query)
        conn.commit()
        cur.close()
        conn.close()
        return True
    except psycopg2.Error as e:
        print(f"Database initialization error: {e}")
        return False


def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password, password_hash):
    """Verify password against hash"""
    return hash_password(password) == password_hash


@app.route('/')
def index():
    """Homepage route"""
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration route"""
    if request.method == 'POST':
        # Get form data
        full_name = request.form.get('full_name', '').strip()
        country = request.form.get('country', '').strip()
        roll_no = request.form.get('roll_no', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        # Validate input
        if not all([full_name, country, roll_no, email, password]):
            flash('All fields are required!', 'error')
            return render_template('register.html')

        # Check if email or roll number already exists
        conn = get_db_connection()
        if conn is None:
            flash('Database connection error!', 'error')
            return render_template('register.html')

        try:
            cur = conn.cursor()
            cur.execute("SELECT id FROM students WHERE email = %s OR roll_no = %s",
                        (email, roll_no))
            existing_user = cur.fetchone()

            if existing_user:
                flash('Email or Roll Number already exists!', 'error')
                cur.close()
                conn.close()
                return render_template('register.html')

            # Hash password and insert user
            password_hash = hash_password(password)
            insert_query = """
            INSERT INTO students (full_name, country, roll_no, email, password_hash)
            VALUES (%s, %s, %s, %s, %s)
            """

            cur.execute(insert_query, (full_name, country, roll_no, email, password_hash))
            conn.commit()
            cur.close()
            conn.close()

            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))

        except psycopg2.Error as e:
            flash('Registration failed! Please try again.', 'error')
            print(f"Registration error: {e}")
            return render_template('register.html')

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login route"""
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Email and password are required!', 'error')
            return render_template('login.html')

        # Verify credentials
        conn = get_db_connection()
        if conn is None:
            flash('Database connection error!', 'error')
            return render_template('login.html')

        try:
            cur = conn.cursor(cursor_factory=RealDictCursor)
            cur.execute("SELECT * FROM students WHERE email = %s", (email,))
            user = cur.fetchone()
            cur.close()
            conn.close()

            if user and verify_password(password, user['password_hash']):
                # Store user info in session
                session.permanent = True  # Make session permanent (respects lifetime)
                session['user_id'] = user['id']
                session['user_name'] = user['full_name']
                session['user_email'] = user['email']
                session['user_country'] = user['country']
                session['user_roll_no'] = user['roll_no']

                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid email or password!', 'error')
                return render_template('login.html')

        except psycopg2.Error as e:
            flash('Login failed! Please try again.', 'error')
            print(f"Login error: {e}")
            return render_template('login.html')

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    """Dashboard route - requires login"""
    if 'user_id' not in session:
        flash('Please login to access dashboard!', 'error')
        return redirect(url_for('login'))

    return render_template('dashboard.html',
                           user_name=session['user_name'],
                           user_email=session['user_email'],
                           user_country=session['user_country'],
                           user_roll_no=session['user_roll_no'])


@app.route('/logout')
def logout():
    """Logout route"""
    session.clear()
    flash('You have been logged out successfully!', 'success')
    return redirect(url_for('index'))


if __name__ == '__main__':
    # Initialize database
    if init_db():
        print("Database initialized successfully!")
    else:
        print("Database initialization failed!")

    # Run the application
    app.run(host='0.0.0git add README.md.0', port=5000, debug=True)