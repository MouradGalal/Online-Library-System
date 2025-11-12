from flask import render_template, flash, redirect, url_for, request, Blueprint
from flask_login import login_user, logout_user, current_user, login_required
from app import db
from app.models import User, Book, Borrowing
from app.forms import LoginForm, RegistrationForm, AddBookForm
from urllib.parse import urlsplit

bp = Blueprint('main', __name__)

@bp.route('/')
@bp.route('/index')
def index():
    query = request.args.get('q')
    if query:
        # A simple search across title and author
        search_term = f"%{query}%"
        books = Book.query.filter(Book.title.like(search_term) | Book.author.like(search_term)).all()
    else:
        books = Book.query.all()
    return render_template('index.html', title='Home', books=books)

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password', 'danger')
            return redirect(url_for('main.login'))
        login_user(user, remember=form.remember_me.data)
        next_page = request.args.get('next')
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('main.index')
        flash(f'Welcome back, {user.username}!', 'success')
        return redirect(next_page)
    return render_template('login.html', title='Sign In', form=form)

@bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!', 'success')
        return redirect(url_for('main.login'))
    return render_template('register.html', title='Register', form=form)

@bp.route('/dashboard')
@login_required
def dashboard():
    borrowed_records = current_user.borrowed_books.all()
    return render_template('dashboard.html', title='My Dashboard', records=borrowed_records)

@bp.route('/borrow/<int:book_id>', methods=['POST'])
@login_required
def borrow_book(book_id):
    book = Book.query.get_or_404(book_id)
    if book.quantity > 0:
        # Check if user has already borrowed this book
        if Borrowing.query.filter_by(user_id=current_user.id, book_id=book.id).first():
            flash('You have already borrowed this book.', 'warning')
        else:
            book.quantity -= 1
            borrowing = Borrowing(user_id=current_user.id, book_id=book.id)
            db.session.add(borrowing)
            db.session.commit()
            flash(f'You have successfully borrowed "{book.title}".', 'success')
    else:
        flash('Sorry, this book is currently out of stock.', 'danger')
    return redirect(url_for('main.index'))

@bp.route('/return/<int:borrowing_id>', methods=['POST'])
@login_required
def return_book(borrowing_id):
    borrowing = Borrowing.query.get_or_404(borrowing_id)
    if borrowing.user_id != current_user.id:
        flash('This is not your book to return.', 'danger')
        return redirect(url_for('main.dashboard'))
    
    book = Book.query.get(borrowing.book_id)
    book.quantity += 1
    db.session.delete(borrowing)
    db.session.commit()
    flash(f'You have successfully returned "{book.title}".', 'success')
    return redirect(url_for('main.dashboard'))

@bp.route('/add_book', methods=['GET', 'POST'])
@login_required
def add_book():
    if not current_user.is_admin:
        flash('You do not have permission to access this page.', 'danger')
        return redirect(url_for('main.index'))
    
    form = AddBookForm()
    if form.validate_on_submit():
        new_book = Book(
            title=form.title.data,
            author=form.author.data,
            genre=form.genre.data,
            quantity=form.quantity.data
        )
        db.session.add(new_book)
        db.session.commit()
        flash(f'Book "{new_book.title}" has been added successfully!', 'success')
        return redirect(url_for('main.index'))
    return render_template('add_book.html', title='Add New Book', form=form)
