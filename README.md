# 🏥 Healthcare Assistant - Web Application

A comprehensive web-based healthcare application built with Flask that provides symptom checking, medicine search, and personalized health assistance. This platform helps users identify potential health conditions based on symptoms and find relevant medications with detailed information.

## ✨ Features

### 🔍 **Symptom Checker**
- Input multiple symptoms separated by commas
- AI-powered disease prediction based on symptom matching
- Detailed disease information and recommendations
- User-friendly interface with instant results

### 💊 **Medicine Search Engine**
- Search medicines by condition or medicine name
- Comprehensive medicine database with 1000+ entries
- Detailed information including uses, side effects, and reviews
- Visual medicine cards with images and ratings

### 🔐 **User Authentication System**
- Secure registration and login system
- Password hashing with Werkzeug security
- Session management with Flask-Login
- Personalized user dashboard

### 📊 **Dashboard & Analytics**
- Quick access to all features from home dashboard
- Real-time statistics display
- Responsive design for all devices
- Clean and intuitive navigation

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Database**: MySQL with PyMySQL connector
- **Authentication**: Flask-Login
- **Security**: Werkzeug password hashing
- **Icons**: Font Awesome
- **HTTP Client**: Axios

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- MySQL Server
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/healthcare-assistant.git
cd healthcare-assistant
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Database Setup**
```sql
-- Create database
CREATE DATABASE healthcare;

-- Use database
USE healthcare;

-- Create Users table
CREATE TABLE Users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create DiseaseSymptoms table
CREATE TABLE DiseaseSymptoms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    disease VARCHAR(255) NOT NULL,
    symptom VARCHAR(255) NOT NULL,
    INDEX(disease),
    INDEX(symptom)
);

-- Create Medicines table
CREATE TABLE Medicines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    medicine_name VARCHAR(255) NOT NULL,
    uses TEXT,
    side_effects TEXT,
    excellent_review_percent DECIMAL(5,2),
    image_url VARCHAR(500)
);
```

5. **Configure database connection**
Update the database credentials in `app.py`:
```python
def get_db_connection():
    return pymysql.connect(
        host='localhost',
        user='your_username',
        password='your_password',
        db='healthcare',
        cursorclass=pymysql.cursors.DictCursor
    )
```

6. **Run the application**
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
healthcare-assistant/
│
├── app.py                 # Main Flask application
├── conn.py               # Database connection utilities
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
│
├── static/
│   ├── css/
│   │   └── styles.css   # Custom styles
│   ├── js/
│   │   └── main.js      # JavaScript functionality
│   └── images/          # Static images
│
├── templates/
│   ├── base.html        # Base template
│   ├── index.html       # Home dashboard
│   ├── login.html       # Login page
│   ├── register.html    # Registration page
│   ├── symptom_checker.html   # Symptom checker interface
│   ├── symptom_results.html   # Symptom results
│   ├── medicine_search.html   # Medicine search interface
│   ├── medicine_results.html  # Medicine results
│   └── navbar.html      # Navigation component
│
├── DiseaseAndSymptoms.csv    # Disease and symptoms dataset
├── Medicine_Details.csv      # Medicine information dataset
└── .gitignore               # Git ignore file
```

## 🎯 Usage Guide

### For Users
1. **Register** a new account or **Login** with existing credentials
2. **Check Symptoms**: Enter your symptoms to get potential disease matches
3. **Search Medicines**: Find medicines by condition or name
4. **View Results**: Get detailed information about diseases and medications

### For Developers
1. **Extend Features**: Add new health-related modules
2. **Improve AI**: Enhance symptom-disease matching algorithms
3. **Add Data**: Expand medicine and disease databases
4. **Mobile App**: Create mobile-responsive version

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home dashboard |
| GET/POST | `/register` | User registration |
| GET/POST | `/login` | User authentication |
| GET | `/logout` | User logout |
| GET | `/symptom-checker` | Symptom checker page |
| POST | `/check-symptoms` | Process symptom analysis |
| GET | `/medicine-search` | Medicine search page |
| POST | `/search-medicines` | Process medicine search |

## 🧪 Testing

Run the application and test the following:
- User registration and login
- Symptom checking functionality
- Medicine search accuracy
- Responsive design on mobile devices

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Flask community for excellent documentation
- Bootstrap team for responsive framework
- Font Awesome for beautiful icons
- Contributors and testers

## 📞 Support

For support, email support@healthcareassistant.com or join our Slack channel.

---

**Made with ❤️ for better healthcare accessibility**
