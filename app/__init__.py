from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy() #help us interact with psql using sqlalchemy orm
migrate = Migrate() #help us manage database structure changes, such as adding or removing columns.

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config) #it loads settings from config.py

    db.init_app(app)  

    from app.models import Task
         
    migrate.init_app(app, db)

    return app

