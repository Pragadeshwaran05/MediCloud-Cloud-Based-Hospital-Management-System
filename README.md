# 🏥 MediCloud – Cloud-Based Hospital Management System

MediCloud is a cloud-based hospital management web application built using Django. The system helps manage users, doctors, patients, and appointments through a centralized web platform.

## 🚀 Features

### 👤 User Authentication
- User registration
- Secure login
- Logout functionality
- Password hashing using Django authentication
- Protected pages using login authentication

### 👨‍⚕️ Doctor Management
- View available doctors
- Doctor profiles
- Doctor specialization information
- Admin can manage doctors

### 🧑‍🦽 Patient Management
- Patient profile management
- Patient information linked with authenticated users
- Personal details such as phone number, date of birth, and address

### 📅 Appointment Management
- Book appointments with doctors
- View booked appointments
- Cancel pending appointments
- Prevent booking appointments for past dates
- Appointment history for patients

### 🛠️ Admin Features
- Admin dashboard
- Manage doctors
- Manage users and patient-related data
- Django administration panel

### ☁️ Cloud Database
- PostgreSQL database hosted using Neon
- Cloud-based database connection
- Django migrations applied to the cloud database

---

## 🛠️ Technologies Used

- Python
- Django
- PostgreSQL
- Neon Serverless Postgres
- HTML
- CSS
- Bootstrap 5

---

## 📂 Project Structure

```text
Cloud_Based_Hospital_Management_System/
│
├── accounts/          # Authentication and user management
├── appointments/      # Appointment booking and management
├── config/            # Django project configuration
├── doctors/           # Doctor management
├── patients/          # Patient management
├── static/            # CSS and static files
├── templates/         # HTML templates
├── media/             # Uploaded media files
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md