from flask import Flask, render_template, flash, redirect,url_for
from forms import RegistrationForm, LoginForm

app = Flask(__name__)

app.config['SECRET_KEY']='ee8fe836d35bcf756e2e4319486c3f50609dc906e790a5fb48610b1a338ccee9'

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


@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html', books=books, categories=categories)

@app.route('/about')
def about():
    return render_template('about.html', title="About")

@app.route('/register', methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash(f"Account created successfully for {form.username.data}", 'success')
        return redirect(url_for('home'))
    return render_template('register.html', title='Register', form=form)

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()
    return render_template('login.html', title='Login', form=form)



if __name__ == "__main__":
    app.run(debug=True)