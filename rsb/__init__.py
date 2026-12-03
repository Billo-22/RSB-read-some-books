from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
app.config['SECRET_KEY']='ee8fe836d35bcf756e2e4319486c3f50609dc906e790a5fb48610b1a338ccee9'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///rsb.db'
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login' #message for pages that requires login
login_manager.login_message_category = 'info'

from rsb import routes