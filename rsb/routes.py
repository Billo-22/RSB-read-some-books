import secrets, os
from PIL import Image
from flask import render_template, flash, redirect,url_for, request
from rsb.models import User, Book, Genre, UserBook
from rsb.forms import RegistrationForm, LoginForm, UpdateProfileForm
from rsb import app, db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, current_user, logout_user, login_required

books = [
    {
    'title' : 'C++ Programming Language',
    'type' : 'Education',
    'author' : 'Bjarne Stroustrup',
    'cover' : 'cpp.jpeg'
    },

    {
    'title' : '52',
    'type' : 'Comic',
    'author' : 'Geoff Johns',
    'cover' : '52.webp'
    },

    {
    'title' : 'Chojin X',
    'type' : 'Manga',
    'author' : 'Ishida Sui',
    'cover' : 'choujinx.jpg'
    },
    {
    'title' : 'The Hound of The Baskervilles',
    'type' : 'Novel',
    'author' : 'Arthur Conan',
    'cover' : 'baskervilles.jpeg'
    },
    {
    'title' : 'Long Walk to Freedom',
    'type' : 'Autobiography',
    'author' : 'Nelson Mandela',
    'cover' : 'longWalktoFreedom.jpeg'
    },
    {
    'title' : 'Al-Wabil al-Sayyib',
    'type' : 'Islamic',
    'author' : 'Ibn Al-Qayyim',
    'cover' : 'wabilsayib.jpeg'
    },
]
categories = [
    {
        'name' : 'Education',
        'icon' : 'education.png',
        'description' : 'Expand your knowledge with curated academic resources, textbooks, and practical guides designed to help students and lifelong learners master new skills across various fields of study.'
    },
    {
        'name' : 'Comics',
        'icon' : 'comic.png',
        'description' : 'Dive into vibrant worlds of visual storytelling filled with iconic superheroes, thrilling adventures, and dynamic artwork that bring unforgettable characters and epic battles to life.'
    },
    {
        'name' : 'Manga',
        'icon' : 'manga.png',
        'description' : 'Explore captivating Japanese manga featuring expressive art styles, compelling character arcs, and diverse genres ranging from action-packed shonen to emotional drama.'
    },
    {
        'name' : 'Novels',
        'icon' : 'novel.png',
        'description' : 'Immerse yourself in rich literary fiction, gripping mysteries, and imaginative worlds crafted by talented authors to spark your curiosity and keep you turning every single page.'
    },
    {
        'name' : 'Autobiography',
        'icon' : 'autobiography.png',
        'description' : 'Discover inspiring true stories, personal journeys, and candid reflections written by remarkable figures who overcame challenges and left a lasting impact on the world around them.'
    },
    {
        'name' : 'islamic',
        'icon' : 'islamic.png',
        'description' : 'Deepen your spiritual understanding through classical works, authentic scholarship, and insightful reflections covering faith, history, ethics, and personal growth in daily life.'
    }
]

def saved_pic(form_picture):
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_name = random_hex + f_ext
    picture_path = os.path.join(app.root_path, 'static/user_pics', picture_name)
    output_size = (150,150)
    i = Image.open(form_picture)
    i = Image.thumbnail(output_size)
    i.save(picture_path)
    return picture_name

@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html', books=books, categories=categories)

@app.route('/about')
def about():
    return render_template('about.html', title="About")

@app.route('/register', methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("home"))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = generate_password_hash(form.password.data)
        user = User(
            fname=form.fname.data,
            lname=form.lname.data,
            username=form.username.data,
            email=form.email.data,
            password=hashed_password
        )
        db.session.add(user)
        db.session.commit()
        flash(f"Account created successfully for {form.username.data}", 'success')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next')
            flash("Logged in successfully!", 'success')
            return redirect(next_page) if next_page else redirect(url_for("home"))
        else:
            flash("Failed to login. Please check credentials.", 'danger')
    return render_template('login.html', title='Login', form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("home"))

@app.route("/dashboard", methods=['GET','POST'])
@login_required
def dashboard():
    profile_form = UpdateProfileForm()
    if profile_form.validate_on_submit():
        if profile_form.picture.data:
            picture_file = saved_pic(profile_form.picture.data)
            current_user.image_file = picture_file
        current_user.username = profile_form.username.data
        current_user.email = profile_form.email.data
        db.session.commit()
        flash("Your Profile has been updated", 'success')
        return redirect(url_for('dashboard'))
    elif request.method == "GET":
        profile_form.username.data = current_user.username
        profile_form.email.data = current_user.email
        image_file = url_for('static', filename=f'user_pics/{current_user.image_file}')
    return render_template('dashboard.html', title='Dashboard', profile_form=profile_form, image_file=image_file)