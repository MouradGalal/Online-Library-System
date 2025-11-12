import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from werkzeug.security import generate_password_hash

from config import Config

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'main.login'
login_manager.login_message_category = 'info'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Flask extensions here
    db.init_app(app)
    login_manager.init_app(app)

    # Register blueprints here
    from app.routes import bp as main_bp
    app.register_blueprint(main_bp)

    from app.models import User, Book

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    with app.app_context():
        # Create database tables if they don't exist
        db.create_all()

        # Create a default admin user and some books if they don't exist
        if not User.query.filter_by(username='admin').first():
            hashed_password = generate_password_hash('password')
            admin_user = User(username='admin', email='admin@example.com', password_hash=hashed_password, is_admin=True)
            db.session.add(admin_user)

        if Book.query.count() == 0:
            books = [
                Book(title='The Great Gatsby', author='F. Scott Fitzgerald', genre='Fiction', quantity=3),
                Book(title='1984', author='George Orwell', genre='Dystopian', quantity=5),
                Book(title='To Kill a Mockingbird', author='Harper Lee', genre='Fiction', quantity=2),
                Book(title='The Catcher in the Rye', author='J.D. Salinger', genre='Fiction', quantity=4),
                Book(title='Pride and Prejudice', author='Jane Austen', genre='Romance', quantity=3)
            ]
            db.session.bulk_save_objects(books)

        db.session.commit()

    return app

