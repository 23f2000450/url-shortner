from flask import Flask, redirect, render_template, url_for
from database import *


app = Flask(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///urls.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/', methods=["GET", "POST"])
def home():
    render_template('page.html')


if __name__ == '__main__':
    create_app().run(debug=True)