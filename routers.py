from flask import Flask, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return "Home page"

@app.route('/about')
def about():
    return "About page"

@app.route('/user/<username>')
def show_user(username):
    return 'User {}'.format(username)

@app.route('/post/<int:post_id>')
def show_post(post_id):
    return 'Post {}'.format(post_id)

@app.route('/members')
def show_user_profile():
    first_name = request.args.get('first_name')
    last_name = request.args.get('last_name')
    return "first name: {}<br>last name: {}".format(first_name, last_name)

@app.route('/admin')
def hello_admin():
    return 'Hello Admin'

@app.route('/guest/<guest>')
def hello_guest(guest):
    return "Hello {} as Guest".format(guest)

@app.route('/user/<name>')
def hello_user(name):
    if name == 'admin':
        return redirect(url_for('hello_admin'))
    else:
        return redirect(url_for('hello_guest', guest = name))

if __name__ == "__main__":
    app.run(debug=True)