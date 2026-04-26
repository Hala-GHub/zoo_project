# 🐾 Zoo Animal Management System

A full-featured Django web application designed to manage zoo animal records through a structured and scalable interface. This project demonstrates backend development using Django, including authentication, class-based views, data modeling, and dynamic content rendering.

---

## 💼 Project Purpose

This project was developed as part of a professional portfolio to showcase practical experience in building full-stack web applications using Django. It highlights skills in backend architecture, database design, authentication systems, and clean code organization.

---

## ✨ Core Features

### 🔐 Authentication System

* User registration (Sign Up)
* Secure login and logout functionality
* Dynamic navigation based on authentication status

### 🐘 Animal Management (CRUD)

* Create, update, and delete animal records
* View detailed animal profiles
* Confirmation workflow for deletion

### 📋 Data Visualization

* Paginated list of animals
* Dashboard displaying statistics
* Clean UI using template inheritance

### 🔍 Search Functionality

* Filter animals dynamically
* Display results in real-time

### 📅 Date-Based Archives

* Archive by year, month, week, and day
* “Added Today” feature
* Date-based detail views

### 📂 Bulk Data Import

* CSV file import into database
* Custom Django management command
* Generated dataset (100+ animals)

---

## 🧠 Technologies & Concepts

* **Backend:** Django 6
* **Language:** Python 3
* **Database:** SQLite3
* **Architecture:** MVT (Model–View–Template)
* **Views:** Class-Based Views (CBVs)
* **Authentication:** Django built-in auth system
* **Forms:** Django Forms & ModelForms
* **Data Handling:** CSV processing

---

## 📁 Project Structure

```
zoo_project/
├── manage.py
├── animals/
├── zoo_site/
├── ScreenShots/
├── animals_data.csv
├── animals.csv
├── generate_animals_csv.py
├── db.sqlite3
├── README.md
└── venv/
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/zoo_project.git
cd zoo_project
```

---

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install dependencies

```
pip install django
```

---

### 4. Apply migrations

```
python manage.py migrate
```

---

### 5. Run server

```
python manage.py runserver
```

---

## 📊 Load Sample Data

### Generate CSV file

```
python generate_animals_csv.py
```

### Load data into database

```
python manage.py load_animals animals_data.csv
```

---

## 🔐 Authentication Routes

| Feature | URL                 |
| ------- | ------------------- |
| Login   | `/accounts/login/`  |
| Sign Up | `/accounts/signup/` |
| Logout  | `/accounts/logout/` |

---

## 🌐 Main Routes

| Page        | URL                 |
| ----------- | ------------------- |
| Home        | `/`                 |
| All Animals | `/animals/`         |
| Add Animal  | `/animals/add/`     |
| Search      | `/animals/search/`  |
| Archive     | `/animals/archive/` |

---

## 🖼️ Application Preview

### 🏠 Home Dashboard

![Home Dashboard](ScreenShots/Home.png)

### 📋 All Animals List

![All Animals](ScreenShots/All_Animals.png)

### ➕ Add Animal Form

![Add Animal](ScreenShots/Add_Animal.png)

### 🔍 Search Functionality

![Search Animals](ScreenShots/Search_Animal.png)

### 🔐 Login Page

![Login](ScreenShots/Login.png)

### 📝 Sign Up Page

![Sign Up](ScreenShots/Sign_up.png)

### 📅 Archive View (Browse by Month)

![Archive](ScreenShots/Browse_Month.png)

---

## 🎯 Key Learning Outcomes

* Developed a complete Django application using Class-Based Views
* Implemented authentication (login, signup, logout)
* Designed relational database models and handled migrations
* Built reusable templates using inheritance
* Created custom management commands for CSV data import
* Structured a scalable and maintainable web application

---

## 👩‍💻 Author

**Hala Korayem**

---

## 📜 License

This project is for educational and portfolio purposes.
