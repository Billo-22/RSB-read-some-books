from flask import Flask

from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SECRET_KEY']='ee8fe836d35bcf756e2e4319486c3f50609dc906e790a5fb48610b1a338ccee9'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///rsb.db'
db = SQLAlchemy(app)

from rsb import routes