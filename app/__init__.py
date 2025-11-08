from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()  #create database object globally
 
def create_app():  
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # initialize SQLAlchemy with app in factory pattern
    db.init_app(app)

    with app.app_context():
        # Import models to ensure they're known to Flask-SQLAlchemy
        from app.models import Task
        # Create all database tables
        db.create_all()

    from app.routes.auth import auth_bp  #This line imports a Blueprint object called auth_bp from your app/routes/auth.py file.
    from app.routes.tasks import tasks_bp
    app.register_blueprint(auth_bp)  #"Hey, add all the routes defined in this auth_bp blueprint into my main app."
    app.register_blueprint(tasks_bp)

    return app