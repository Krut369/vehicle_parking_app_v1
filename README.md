# ---------------------------------------------
# Project: Vehicle Parking Application
# Author: Krut369 (https://github.com/Krut369)
# Repository: https://github.com/Krut369/vehicle_parking_app
# ---------------------------------------------

# Vehicle Parking Application

## Demo Video

Below is a demonstration of the Vehicle Parking Application:

<video src="1.mp4" controls width="600">
   Your browser does not support the video tag.
</video>

This project is a web-based vehicle parking application built using Flask. It allows users to register, log in, and manage their parking spots, while providing administrators with tools to manage users and parking lots.

## Project Structure

```
vehicle_parking_app/
├── app.py                # Main entry point of the application
├── models.py             # Data models for the application
├── routes.py             # Route definitions for the application
├── templates/            # HTML templates for rendering views
│   ├── base.html         # Base template for other templates
│   ├── login.html        # User login page
│   ├── register.html     # User registration page
│   ├── admin_dashboard.html # Admin dashboard for managing users and lots
│   ├── user_dashboard.html  # User dashboard for viewing spots and account info
│   ├── manage_lots.html  # Admin interface for managing parking lots
│   ├── view_spots.html   # Page displaying available parking spots
│   └── view_users.html   # Admin page for viewing registered users
├── static/               # Static files (CSS, JS)
│   ├── css/
│   │   └── style.css     # CSS styles for the application
│   └── js/
│       └── scripts.js    # JavaScript for client-side functionality
├── database.db           # SQLite database file
└── README.md             # Project documentation
```


## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd vehicle_parking_app
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment. You can create one and install the required packages using:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```
   python app.py
   ```

4. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:5000`.


## Usage

- Watch the demo video above for a quick overview of the application's features and user experience.

- Users can register for an account, log in, and manage their parking spots.
- Administrators can log in to access the admin dashboard, where they can manage users and parking lots.



## Credits & Contact

Project maintained by [Krut369](https://github.com/Krut369).

## License

This project is licensed under the MIT License. See the LICENSE file for more details.
