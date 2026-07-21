# ToDo App (Login Authentication)

A secure Login Authentication System built with **FastAPI**, **MySQL**, **JWT Authentication**, **HTML**, **CSS**, and **JavaScript**. The application provides user registration, login, password hashing, role-based access control, and a modern responsive interface.

---

## 🚀 Features

- 👤 User Registration
- 🔑 Secure User Login
- 🔒 JWT Authentication
- 🔐 Password Hashing using bcrypt
- 🛡️ Role-Based Access Control (Admin/User)
- 📋 Protected Routes
- 🎨 Responsive UI
- ⚡ FastAPI Backend
- 🗄️ MySQL Database Integration
- 📖 Interactive API Documentation (Swagger UI)

---

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- MySQL
- JWT (JSON Web Tokens)
- Passlib (bcrypt)

### Frontend
- HTML5
- CSS3
- JavaScript
- Font Awesome

---

## 📂 Project Structure

```
Login_Authentication/
│── routes/
│── static/
│   ├── css/
│   ├── js/
│── templates/
│── auth.py
│── database.py
│── dependencies.py
│── models.py
│── schema.py
│── main.py
│── requirements.txt
│── .env
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Udhayaprabhas2904/Login_Authentication.git
```

### Navigate to Project

```bash
cd Login_Authentication
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc Documentation

```
http://127.0.0.1:8000/redoc
```

---

## 👥 User Roles

### Normal User

- Register
- Login
- Access protected pages

### Admin

- Login
- Access admin-only features
- Manage users (if implemented)

---

## 🔐 Authentication

- JWT Token Authentication
- Secure Password Hashing (bcrypt)
- Protected Routes
- Role-Based Authorization

---

## 📸 Screenshots

Add screenshots of:

- Login Page
- Registration Page
- Dashboard
- Swagger API Documentation

---

## 📌 Future Enhancements

- Forgot Password
- Email Verification
- Password Reset
- User Profile
- Dark Mode
- OAuth Login (Google/GitHub)

---

## 👨‍💻 Author

**Udhayaprabha S**

GitHub:
https://github.com/Udhayaprabhas2904

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub!
