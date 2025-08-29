# Vehicle Parking Application 🚗🅿️

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Author:** [Krut369](https://github.com/Krut369)
**Repository:** [https://github.com/Krut369/vehicle\_parking\_app](https://github.com/Krut369/vehicle_parking_app)

A web-based vehicle parking application built using **Flask**, allowing users to register, log in, and manage parking spots, while providing administrators with tools to manage users and parking lots.

---

## 🎥 Demo

Below is a demonstration of the Vehicle Parking Application:

<video src="1.mp4" controls width="600">
   Your browser does not support the video tag.
</video>

---

## 🗂 Project Structure

```
vehicle_parking_app/
├── app.py                   # Main entry point of the application
├── models.py                # Data models for the application
├── routes.py                # Route definitions for the application
├── templates/               # HTML templates for rendering views
│   ├── base.html            # Base template for other templates
│   ├── login.html           # User login page
│   ├── register.html        # User registration page
│   ├── admin_dashboard.html # Admin dashboard
│   ├── user_dashboard.html  # User dashboard
│   ├── manage_lots.html     # Admin interface for managing parking lots
│   ├── view_spots.html      # Page displaying available parking spots
│   └── view_users.html      # Admin page for viewing registered users
├── static/                  # Static files (CSS, JS)
│   ├── css/
│   │   └── style.css        # CSS styles
│   └── js/
│       └── scripts.js       # JavaScript for client-side functionality
├── database.db              # SQLite database
└── README.md                # Project documentation
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Krut369/vehicle_parking_app.git
cd vehicle_parking_app
```

### 2. Install dependencies

It is recommended to use a virtual environment:

```bash
python -m venv venv
source venv/bin/activate        # On Windows: `venv\Scripts\activate`
pip install -r requirements.txt
```

### 3. Run the application

```bash
python app.py
```

### 4. Access the application

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📝 Features

### For Users:

* Register and log in securely
* View and manage your parking spots
* Check availability of parking lots

### For Administrators:

* Access admin dashboard
* Manage users and parking lots
* Monitor parking spot usage

---

## 📫 Contact & Credits

This project is maintained by [Krut369](https://github.com/Krut369).
For questions, feedback, or contributions, feel free to open an issue or submit a pull request on GitHub.

---

## 📜 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

If you want, I can also **add badges for Python version, Flask, and build status** to make it look more professional and GitHub-ready.

Do you want me to do that?
