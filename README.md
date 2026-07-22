# ToDo App (Login Authentication)

A secure Login Authentication System built with **FastAPI**, **MySQL**, **JWT Authentication**, **HTML**, **CSS**, and **JavaScript**. The application provides user registration, login, password hashing, role-based access control, and a modern responsive interface.

---

## Features

- User Registration
- Secure User Login
- JWT Authentication
- Password Hashing using bcrypt
- Role-Based Access Control (Admin/User)
- Protected Routes
- Responsive UI
- FastAPI Backend
- MySQL Database Integration
- Interactive API Documentation (Swagger UI)

---

## Tech Stack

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

## Project Structure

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

## Installation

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

## Run the Application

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

## User Roles

## Normal User

- Register
- Login
- Access protected pages

## Admin

- Login
- Access admin-only features
- Manage users (if implemented)

---

## Authentication

- JWT Token Authentication
- Secure Password Hashing (bcrypt)
- Protected Routes
- Role-Based Authorization

---

## Screenshots

- Registration Page
  <img width="1920" height="877" alt="image" src="https://github.com/user-attachments/assets/fce85043-5480-456b-84df-34659be54793" />
  
- Login Page
  <img width="1917" height="857" alt="image" src="https://github.com/user-attachments/assets/c071d42b-6ca1-4955-a570-3404831793bc" />
  
- Dashboard
  <img width="1869" height="871" alt="image" src="https://github.com/user-attachments/assets/2d1dd7aa-1a3a-4da2-8cd4-3100c08657f4" />
  <img width="1887" height="869" alt="image" src="https://github.com/user-attachments/assets/1f194284-a073-406c-bd3d-fccd6314c112" />
  
- Swagger API Documentation
  <img width="1885" height="817" alt="image" src="https://github.com/user-attachments/assets/14effdf7-a8e0-4cc0-85d1-4d5c62ea3167" />
  <img width="1889" height="727" alt="image" src="https://github.com/user-attachments/assets/0b94ad1f-3e77-4b0d-9546-0cd47872ccc9" />

---

## Author

**Udhayaprabha S**

GitHub:
https://github.com/Udhayaprabhas2904


