# Professional 3-Tier Student Portal Application

A complete web application built with Flask, PostgreSQL, and modern HTML/CSS that provides student registration, authentication, and dashboard functionality.

## Features

- **User Registration**: Students can register with full details
- **Secure Authentication**: Login system with password hashing
- **Protected Dashboard**: Personalized student information display
- **Professional UI**: Modern, responsive design
- **Database Integration**: PostgreSQL with automatic table creation

## Prerequisites

Before running the application, ensure you have:

1. **Python 3.7+** installed
2. **PostgreSQL** installed and running
3. **pip** package manager

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Database

1. **Create PostgreSQL Database**:
   ```sql
   CREATE DATABASE student_portal;
   ```

2. **Update Database Configuration**:
   Edit the `.env` file with your PostgreSQL credentials:
   ```
   DB_HOST=localhost
   DB_NAME=student_portal
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_PORT=5432
   ```

### 3. Run the Application

```bash
python app.py
```

The application will:
- Initialize the database automatically
- Create the `students` table if it doesn't exist
- Start the Flask development server on `http://0.0.0.0:5000`

## Usage

### 1. Access the Application

Open your web browser and navigate to:
- **Local access**: `http://localhost:5000`
- **Network access**: `http://YOUR_IP_ADDRESS:5000`

### 2. Register a New Student

1. Click "Register" on the homepage
2. Fill in all required fields:
   - Full Name
   - Country
   - Roll Number
   - Email
   - Password
3. Click "Register" to create your account

### 3. Login

1. Click "Login" on the homepage
2. Enter your email and password
3. Access your personalized dashboard

### 4. Dashboard

After successful login, view your:
- Personal information
- Contact details
- Account summary

## Application Architecture

### 3-Tier Architecture

1. **Presentation Layer (Frontend)**:
   - HTML templates with Jinja2
   - CSS styling with modern design
   - Responsive layout for all devices

2. **Application Layer (Backend)**:
   - Flask web framework
   - Session management
   - Password hashing and validation
   - Business logic and routing

3. **Data Layer (Database)**:
   - PostgreSQL database
   - psycopg2 driver
   - Automatic table creation
   - Secure data storage

## Project Structure

```
student-portal/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment configuration
├── static/
│   └── style.css         # CSS styling
└── templates/
    ├── base.html         # Base template
    ├── index.html        # Homepage
    ├── register.html     # Registration form
    ├── login.html        # Login form
    └── dashboard.html    # Student dashboard
```

## Security Features

- **Password Hashing**: SHA-256 encryption
- **Session Management**: Secure user sessions
- **Input Validation**: Form validation and sanitization
- **SQL Injection Protection**: Parameterized queries
- **Duplicate Prevention**: Unique email and roll number validation

## Customization

### Database Configuration

Modify the `DB_CONFIG` dictionary in `app.py` or update the `.env` file:

```python
DB_CONFIG = {
    'host': 'your_host',
    'database': 'your_database',
    'user': 'your_username',
    'password': 'your_password',
    'port': 'your_port'
}
```

### Styling

Edit `static/style.css` to customize:
- Colors and themes
- Layout and spacing
- Typography
- Responsive breakpoints

## Production Deployment

For production deployment:

1. **Update Security**:
   - Change the secret key in `app.py`
   - Use environment variables for sensitive data
   - Enable HTTPS

2. **Database**:
   - Use a production PostgreSQL instance
   - Configure connection pooling
   - Set up regular backups

3. **Server Configuration**:
   - Use a WSGI server (e.g., Gunicorn)
   - Configure reverse proxy (e.g., Nginx)
   - Set up monitoring and logging

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Verify PostgreSQL is running
   - Check database credentials in `.env`
   - Ensure database exists

2. **Import Errors**:
   - Install all dependencies: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Port Already in Use**:
   - Change the port in `app.py`: `app.run(port=5001)`
   - Or kill the process using the port

### Support

For issues or questions, please check:
- Database connection settings
- Python dependency installation
- PostgreSQL service status