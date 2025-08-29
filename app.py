from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from models import db, init_db
from routes import init_routes

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-a3f4b1c9e0e44c4eaa789ad2ed5a1f6f-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    from models import User
    return User.query.get(int(user_id))

# Initialize routes
init_routes(app)

if __name__ == '__main__':
    with app.app_context():
        init_db()  # Create tables and seed admin
    app.run(debug=True)