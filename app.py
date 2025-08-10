from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import pymysql
from datetime import datetime

app = Flask(__name__)
app.secret_key = '142005'

# Database connection
def get_db_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='suraj@123',
        db='healthcare',
        cursorclass=pymysql.cursors.DictCursor,
        ssl={'ssl': {}}  # Add SSL configuration if required by your MySQL server
    )

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, username, email FROM Users WHERE id = %s", (user_id,))
            user = cursor.fetchone()
    if user:
        return User(user['id'], user['username'], user['email'])
    return None

# Routes
@app.route('/')
@login_required
def index():
    return render_template('index.html', username=current_user.username)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id FROM Users WHERE email = %s", (email,))
                if cursor.fetchone():
                    flash('Email already registered. Please log in.')
                    return redirect(url_for('register'))
                
                hashed_password = generate_password_hash(password)
                cursor.execute(
                    "INSERT INTO Users (username, email, password_hash, created_at) VALUES (%s, %s, %s, %s)",
                    (username, email, hashed_password, datetime.now())
                )
                connection.commit()
                flash('Registration successful! Please log in.')
                return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM Users WHERE email = %s", (email,))
                user = cursor.fetchone()
                
                if user and check_password_hash(user['password_hash'], password):
                    user_obj = User(user['id'], user['username'], user['email'])
                    login_user(user_obj)
                    flash("Login successful")
                    return redirect(url_for('index'))
                else:
                    flash('Invalid email or password')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.')
    return redirect(url_for('login'))

@app.route('/symptom-checker')
@login_required
def symptom_checker_page():
    return render_template('symptom_checker.html')

@app.route('/check-symptoms', methods=['POST'])
@login_required
def symptom_checker():
    symptoms = request.form['symptoms']
    symptom_list = [symptom.strip() for symptom in symptoms.split(',')]
    
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            query = "SELECT DISTINCT disease FROM DiseaseSymptoms WHERE " + \
                    " OR ".join(["symptom LIKE %s" for _ in symptom_list])
            cursor.execute(query, ['%' + symptom + '%' for symptom in symptom_list])
            diseases = cursor.fetchall()
        return render_template('symptom_results.html', diseases=diseases)

@app.route('/medicine-search')
@login_required
def medicine_search_page():
    return render_template('medicine_search.html')

@app.route('/search-medicines', methods=['POST'])
@login_required
def search_medicines():
    condition = request.form['condition']
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT medicine_name, uses, side_effects, excellent_review_percent, image_url
                FROM Medicines 
                WHERE uses LIKE %s OR medicine_name LIKE %s
                ORDER BY excellent_review_percent DESC
            """, (f'%{condition}%', f'%{condition}%'))
            medicines = cursor.fetchall()
        return render_template('medicine_results.html', medicines=medicines)

if __name__ == '__main__':
    app.run(debug=True)