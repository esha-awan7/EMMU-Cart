from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_file
import sqlite3
import hashlib
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'emmu_secret_key_2025'

# ============================================================
# DATABASE SETUP
# ============================================================
def safe_json_list(value):
    """Safely parse a features JSON string. Returns [] if empty, missing, or invalid."""
    if not value:
        return []
    try:
        result = json.loads(value)
        return result if isinstance(result, list) else []
    except (json.JSONDecodeError, TypeError):
        return []

def badge_class(badge_text):
    """Map a badge's display text to its CSS class."""
    if not badge_text:
        return ''
    mapping = {'new': 'new', 'popular': 'popular', 'sale': 'sale', 'luxury': 'luxury'}
    return mapping.get(badge_text.lower(), '')

app.jinja_env.globals['badge_class'] = badge_class

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'database.db')
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute('PRAGMA journal_mode=WAL')
    conn.execute('PRAGMA busy_timeout=5000')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price_usd REAL,
            price_pkr INTEGER,
            category TEXT,
            image TEXT,
            stock INTEGER DEFAULT 100
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            total_usd REAL,
            total_pkr INTEGER,
            status TEXT DEFAULT 'pending',
            name TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            city TEXT,
            payment_method TEXT DEFAULT 'cod',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_name TEXT,
            price_usd REAL,
            quantity INTEGER,
            FOREIGN KEY (order_id) REFERENCES orders(id)
        );

        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            product_name TEXT,
            price_usd REAL,
            quantity INTEGER DEFAULT 1,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            product_name TEXT,
            rating INTEGER,
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            price_usd REAL,
            price_pkr INTEGER,
            duration TEXT,
            image TEXT
        );
                       
        CREATE TABLE IF NOT EXISTS enrollments (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           name TEXT NOT NULL,
           email TEXT NOT NULL,
           phone TEXT NOT NULL,
           course TEXT NOT NULL,
           payment_method TEXT,
           created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS spins (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           user_id INTEGER,
           prize_label TEXT,
           prize_type TEXT,
           prize_value TEXT,
           prize_code TEXT,
           created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
           FOREIGN KEY (user_id) REFERENCES users(id)
        );
    ''')
    conn.commit()

    # Migrations — add columns to existing tables if they don't exist yet
    for col_sql in [
        "ALTER TABLE reviews ADD COLUMN title TEXT",
        "ALTER TABLE reviews ADD COLUMN approved INTEGER DEFAULT 0",
        "ALTER TABLE reviews ADD COLUMN customer_name TEXT",
        "ALTER TABLE products ADD COLUMN is_featured INTEGER DEFAULT 0",
        "ALTER TABLE products ADD COLUMN rating TEXT DEFAULT '★★★★★'",
        "ALTER TABLE products ADD COLUMN reviews_count INTEGER DEFAULT 0",
        "ALTER TABLE products ADD COLUMN old_price INTEGER",
        "ALTER TABLE products ADD COLUMN features TEXT",
        "ALTER TABLE products ADD COLUMN tag TEXT",
        "ALTER TABLE products ADD COLUMN badge TEXT",
        "ALTER TABLE products ADD COLUMN detail TEXT",
        "ALTER TABLE products ADD COLUMN attrs TEXT",
        "ALTER TABLE products ADD COLUMN tagline TEXT",
        "ALTER TABLE products ADD COLUMN brand TEXT",
        "ALTER TABLE products ADD COLUMN is_hero INTEGER DEFAULT 0"
    ]:
        try:
            conn.execute(col_sql)
            conn.commit()
        except sqlite3.OperationalError:
            pass  # column already exists

    conn.close()

# ============================================================
# ADMIN AUTH
# ============================================================
ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'emmu2026')

def admin_required(view_func):
    from functools import wraps
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not session.get('is_admin'):
            return redirect(url_for('admin_login'))
        return view_func(*args, **kwargs)
    return wrapper

# ============================================================
# ROUTES — MAIN PAGES
# ============================================================
@app.route('/')
def home():
    conn = get_db()
    hero_row = conn.execute('SELECT * FROM products WHERE is_hero=1 LIMIT 1').fetchone()
    if not hero_row:
        hero_row = conn.execute('SELECT * FROM products WHERE is_featured=1 LIMIT 1').fetchone()
    featured_rows = conn.execute('SELECT * FROM products WHERE is_featured=1 LIMIT 8').fetchall()
    conn.close()

    hero = None
    if hero_row:
        hero = {
            'name': hero_row['name'],
            'img': hero_row['image'],
            'usd': hero_row['price_usd'],
            'pkr': hero_row['price_pkr']
        }

    featured = [{
        'name': r['name'],
        'img': r['image'],
        'category': r['category'],
        'usd': r['price_usd'],
        'pkr': r['price_pkr'],
        'badge': r['badge'] or 'Featured',
        'rating': r['rating'] or '★★★★★',
        'reviews_count': r['reviews_count'] or 0
    } for r in featured_rows]

    return render_template('home.html', hero=hero, featured=featured)

@app.route('/products')
def all_products():
    return render_template('all_products.html')

@app.route('/electronics')
def electronics():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
                         ('Smart Home', 'Audio', 'Gadget', 'Gaming', 'Wearable', 'Electronics',
                          'Camera', 'Computer', 'Tablet', 'Smartphone', 'Laptop')).fetchall()
    conn.close()
    products_list = [{
        'id': r['id'],
        'name': r['name'],
        'cat': r['category'],
        'img': r['image'],
        'price': r['price_pkr'],
        'usd': r['price_usd'],
        'oldPrice': r['old_price'],
        'rating': r['rating'] or '★★★★★',
        'reviews': r['reviews_count'] or 0,
        'badge': 'Featured' if r['is_featured'] else '',
        'desc': r['description'] or '',
        'features': safe_json_list(r['features'])
    } for r in rows]
    return render_template('electronics.html', products_json=json.dumps(products_list))

@app.route('/clothes')
def clothes():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?, ?, ?)',
                         ('Clothing', 'Western', 'Bridal', 'Kids', 'Men')).fetchall()
    conn.close()
    products_list = [{
        'name': r['name'],
        'category': r['category'],
        'price': r['price_pkr'],
        'badge': 'FEATURED' if r['is_featured'] else '',
        'img': r['image']
    } for r in rows]
    return render_template('clothes.html', products_json=json.dumps(products_list))

@app.route('/bags')
def bags():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?)',
                         ('Handbags', 'Luxury', 'Tote')).fetchall()
    conn.close()
    products_list = [{
        'name': r['name'],
        'desc': r['description'],
        'usd': r['price_usd'],
        'pkr': r['price_pkr'],
        'category': r['category'],
        'tag': r['tag'],
        'img': r['image'],
        'badge': r['badge'] or ''
    } for r in rows]
    return render_template('bags.html', products=products_list)

@app.route('/jewellery')
def jewellery():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?, ?, ?)',
                         ('necklace', 'ring', 'earring', 'bracelet', 'set')).fetchall()
    conn.close()
    products_list = [{
        'id': r['id'],
        'img': r['image'],
        'cat': r['category'],
        'badge': r['badge'] or '',
        'name': r['name'],
        'tag': r['tag'],
        'desc': r['description'],
        'detail': r['detail'],
        'attrs': safe_json_list(r['attrs']),
        'price': r['price_usd']
    } for r in rows]
    return render_template('jewellery.html', products_json=json.dumps(products_list))

@app.route('/footwear')
def footwear():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?)',
                         ('Men Shoes', 'Women Shoes', 'Children Shoes')).fetchall()
    conn.close()
    products_list = [{
        'name': r['name'],
        'desc': r['description'],
        'usd': r['price_usd'],
        'pkr': r['price_pkr'],
        'category': r['category'],
        'tag': r['tag'],
        'img': r['image'],
        'badge': r['badge'] or ''
    } for r in rows]
    return render_template('footwear.html', products=products_list)

@app.route('/beauty')
def beauty():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?)',
                         ('Skincare', 'Makeup', 'Body Care')).fetchall()
    conn.close()
    products_list = [{
        'img': r['image'],
        'badge': r['category'],
        'brand': r['brand'],
        'name': r['name'],
        'desc': r['description'],
        'usd': r['price_usd'],
        'pkr': '{:,}'.format(r['price_pkr'])
    } for r in rows]
    return render_template('beauty.html', products=products_list)

@app.route('/home-living')
def home_living():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products WHERE category IN (?, ?, ?, ?, ?, ?, ?)',
                         ('Kitchen', 'Dining', 'Bedroom', 'Bath', 'Living Room', 'Organization', 'Storage')).fetchall()
    conn.close()
    products_list = [{
        'id': r['id'],
        'name': r['name'],
        'category': r['category'],
        'tagline': r['tagline'],
        'img': r['image'],
        'badge': r['badge'] or '',
        'usd': r['price_usd'],
        'pkr': '{:,}'.format(r['price_pkr']),
        'desc': r['description'],
        'features': safe_json_list(r['features'])
    } for r in rows]
    return render_template('home_living.html', products_json=json.dumps(products_list))

@app.route('/courses')
def courses():
    conn = get_db()
    rows = conn.execute('SELECT * FROM courses ORDER BY id').fetchall()
    conn.close()
    return render_template('courses.html', courses=[dict(r) for r in rows])

@app.route('/courses/details/<int:course_id>')
def details(course_id):
    conn = get_db()
    course = conn.execute('SELECT * FROM courses WHERE id = ?', (course_id,)).fetchone()
    conn.close()
    if not course:
        return redirect(url_for('courses'))
    return render_template('details.html', course=dict(course))

@app.route('/enroll', methods=['GET', 'POST'])
def enroll():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        course = request.form.get('course')
        payment = request.form.get('pay')
        
        conn = get_db()
        conn.execute('''
            INSERT INTO enrollments 
            (name, email, phone, course, payment_method)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, email, phone, course, payment))
        conn.commit()
        conn.close()
        
        return redirect(url_for('confirmation'))
    
    return render_template('enroll.html')

@app.route('/confirmation')
def confirmation():
    return render_template('confirmation.html')

@app.route('/freelancing')
def freelancing():
    return render_template('freelancing.html')

@app.route('/spin-win')
def spin_win():
    return render_template('spin_win.html')

@app.route('/try-on')
def try_on():
    return render_template('try_on.html')

@app.route('/eco')
def eco():
    return render_template('eco.html')

@app.route('/reviews')
def reviews():
    conn = get_db()
    rows = conn.execute(
        'SELECT * FROM reviews WHERE approved = 1 ORDER BY created_at DESC'
    ).fetchall()
    purchased_products = []
    if session.get('user_id'):
        purchased_products = [r['product_name'] for r in conn.execute('''
            SELECT DISTINCT oi.product_name
            FROM order_items oi
            JOIN orders o ON oi.order_id = o.id
            WHERE o.user_id = ?
            ORDER BY oi.product_name
        ''', (session['user_id'],)).fetchall()]
    conn.close()
    reviews_list = [dict(r) for r in rows]
    return render_template('reviews.html', reviews_json=json.dumps(reviews_list),
                            reviews_count=len(reviews_list),
                            purchased_products=purchased_products)

@app.route('/reviews/submit', methods=['POST'])
def submit_review():
    if not session.get('user_id'):
        return jsonify({'error': 'Please log in to write a review.'}), 401

    data = request.get_json(silent=True) or {}
    product_name = data.get('product', '').strip()
    title = data.get('title', '').strip()
    comment = data.get('comment', '').strip()
    rating = int(data.get('rating', 0) or 0)
    customer_name = session.get('user_name', 'Anonymous')

    if not product_name or not comment or rating < 1 or rating > 5:
        return jsonify({'error': 'Please fill all fields and select a rating.'}), 400

    conn = get_db()
    conn.execute('''
        INSERT INTO reviews (user_id, product_name, rating, comment, title, approved, customer_name)
        VALUES (?, ?, ?, ?, ?, 0, ?)
    ''', (session['user_id'], product_name, rating, comment, title, customer_name))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/spin/record', methods=['POST'])
def record_spin():
    # Silent no-op if not logged in — spin still works client-side either way,
    # this is only for admin visibility/tracking, not for enforcing limits.
    if not session.get('user_id'):
        return jsonify({'recorded': False}), 200

    data = request.get_json(silent=True) or {}
    conn = get_db()
    conn.execute('''
        INSERT INTO spins (user_id, prize_label, prize_type, prize_value, prize_code)
        VALUES (?, ?, ?, ?, ?)
    ''', (session['user_id'], data.get('label', ''), data.get('type', ''),
          str(data.get('value', '')), data.get('code', '')))
    conn.commit()
    conn.close()
    return jsonify({'recorded': True})

# ============================================================
# ROUTES — AUTH
# ============================================================
@app.route('/login', methods=['GET', 'POST'])
def login():
    next_page = request.args.get('next') or request.form.get('next')

    if request.method == 'POST':
        email = request.form.get('username')  # login uses username field
        password = request.form.get('password')
        hashed = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db()
        user = conn.execute(
            'SELECT * FROM users WHERE email = ? AND password = ?',
            (email, hashed)
        ).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            flash('Welcome back, ' + user['name'] + '!', 'success')
            return redirect(next_page or url_for('home'))
        else:
            flash('Invalid email or password!', 'error')
            return render_template('login.html', next=next_page)
    
    return render_template('login.html', next=next_page)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm = request.form.get('confirm_password')
        
        if password != confirm:
            flash('Passwords do not match!', 'error')
            return render_template('signup.html')
        
        hashed = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            conn = get_db()
            conn.execute(
                'INSERT INTO users (name, email, password) VALUES (?, ?, ?)',
                (name, email, hashed)
            )
            conn.commit()
            conn.close()
            flash('Account created! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Email already registered!', 'error')
            return render_template('signup.html')
    
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    error = None
    if request.method == 'POST':
        u = request.form.get('username', '')
        p = request.form.get('password', '')
        if u == ADMIN_USERNAME and p == ADMIN_PASSWORD:
            session['is_admin'] = True
            return redirect(url_for('admin_panel'))
        error = 'Invalid credentials. Try again.'
    return render_template('admin_login.html', error=error)

@app.route('/admin/logout')
def admin_logout():
    session.pop('is_admin', None)
    return redirect(url_for('admin_login'))

@app.route('/admin/download-database')
@admin_required
def admin_download_database():
    return send_file(DB_PATH, as_attachment=True, download_name='database.db')

@app.route('/admin')
@app.route('/admin-panel')
@admin_required
def admin_panel():
    return render_template('admin_panel.html')

# ---- Admin API: Orders ----
STATUS_LABELS = ['placed', 'confirmed', 'packed', 'shipped', 'delivered']

@app.route('/admin/api/orders')
@admin_required
def admin_api_orders():
    conn = get_db()
    rows = conn.execute('SELECT * FROM orders ORDER BY created_at DESC').fetchall()
    result = []
    for o in rows:
        items = conn.execute('SELECT * FROM order_items WHERE order_id = ?', (o['id'],)).fetchall()
        result.append({
            'id': o['id'],
            'orderId': 'EMMU-' + str(o['id']).zfill(8),
            'customer': o['name'],
            'email': o['email'],
            'phone': o['phone'],
            'date': (o['created_at'] or '')[:10],
            'total_pkr': o['total_pkr'] or 0,
            'city': o['city'],
            'address': o['address'],
            'status': o['status'] or 'placed',
            'items': [{'name': it['product_name'], 'qty': it['quantity'], 'price_usd': it['price_usd']} for it in items]
        })
    conn.close()
    return jsonify(result)

@app.route('/admin/api/orders/<int:order_id>/status', methods=['POST'])
@admin_required
def admin_update_order_status(order_id):
    data = request.get_json(silent=True) or {}
    new_status = data.get('status')
    if new_status not in STATUS_LABELS:
        return jsonify({'error': 'Invalid status'}), 400
    conn = get_db()
    conn.execute('UPDATE orders SET status = ? WHERE id = ?', (new_status, order_id))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/admin/api/orders/<int:order_id>/delete', methods=['POST'])
@admin_required
def admin_delete_order(order_id):
    conn = get_db()
    conn.execute('DELETE FROM order_items WHERE order_id = ?', (order_id,))
    conn.execute('DELETE FROM orders WHERE id = ?', (order_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

# ---- Admin API: Products ----
@app.route('/admin/api/products')
@admin_required
def admin_api_products():
    conn = get_db()
    rows = conn.execute('SELECT * FROM products ORDER BY id DESC').fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/admin/api/products/add', methods=['POST'])
@admin_required
def admin_add_product():
    data = request.get_json(silent=True) or {}
    conn = get_db()
    if data.get('is_hero'):
        conn.execute('UPDATE products SET is_hero=0')
    conn.execute('''
        INSERT INTO products (name, description, price_usd, price_pkr, category, image, stock, is_featured, is_hero)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (data.get('name'), data.get('description'), float(data.get('price_usd', 0) or 0),
          int(data.get('price_pkr', 0) or 0), data.get('category'), data.get('image'),
          int(data.get('stock', 100) or 100), 1 if data.get('is_featured') else 0,
          1 if data.get('is_hero') else 0))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/admin/api/products/<int:product_id>/edit', methods=['POST'])
@admin_required
def admin_edit_product(product_id):
    data = request.get_json(silent=True) or {}
    conn = get_db()
    conn.execute('''
        UPDATE products SET name=?, description=?, price_usd=?, price_pkr=?, category=?, image=?, stock=?
        WHERE id=?
    ''', (data.get('name'), data.get('description'), float(data.get('price_usd', 0) or 0),
          int(data.get('price_pkr', 0) or 0), data.get('category'), data.get('image'),
          int(data.get('stock', 100) or 100), product_id))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/admin/api/products/<int:product_id>/delete', methods=['POST'])
@admin_required
def admin_delete_product(product_id):
    conn = get_db()
    conn.execute('DELETE FROM products WHERE id = ?', (product_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

# ---- Admin API: Reviews ----
@app.route('/admin/api/reviews')
@admin_required
def admin_api_reviews():
    conn = get_db()
    rows = conn.execute('SELECT * FROM reviews ORDER BY created_at DESC').fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

# ---- Admin API: Spins ----
@app.route('/admin/api/spins')
@admin_required
def admin_api_spins():
    conn = get_db()
    rows = conn.execute('''
        SELECT spins.*, users.name AS user_name, users.email AS user_email
        FROM spins
        LEFT JOIN users ON spins.user_id = users.id
        ORDER BY spins.created_at DESC
    ''').fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

# ---- Admin API: Courses ----
@app.route('/admin/api/courses')
@admin_required
def admin_api_courses():
    conn = get_db()
    rows = conn.execute('SELECT * FROM courses ORDER BY id').fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/admin/api/courses/add', methods=['POST'])
@admin_required
def admin_add_course():
    data = request.get_json(silent=True) or {}
    conn = get_db()
    conn.execute('''
        INSERT INTO courses (title, description, price_usd, price_pkr, duration, image)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data.get('title'), data.get('description'),
          float(data.get('price_usd', 0) or 0), int(data.get('price_pkr', 0) or 0),
          data.get('duration'), data.get('image')))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/admin/api/courses/<int:course_id>/delete', methods=['POST'])
@admin_required
def admin_delete_course(course_id):
    conn = get_db()
    conn.execute('DELETE FROM courses WHERE id = ?', (course_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/admin/api/reviews/<int:review_id>/approve', methods=['POST'])
@admin_required
def admin_approve_review(review_id):
    conn = get_db()
    conn.execute('UPDATE reviews SET approved = 1 WHERE id = ?', (review_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/admin/api/reviews/<int:review_id>/delete', methods=['POST'])
@admin_required
def admin_delete_review(review_id):
    conn = get_db()
    conn.execute('DELETE FROM reviews WHERE id = ?', (review_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})


# ============================================================
# ROUTES — CHECKOUT & ORDERS
# ============================================================
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if not session.get('user_id'):
        return redirect(url_for('login', next=url_for('checkout')))

    if request.method == 'POST':
        data = request.get_json(silent=True)
        if not data:
            return jsonify({'error': 'Invalid request'}), 400

        name = (data.get('firstName', '') + ' ' + data.get('lastName', '')).strip()
        email = data.get('email')
        phone = data.get('phone')
        address = data.get('address')
        city = data.get('city')
        items = data.get('items', [])
        total_pkr = int(data.get('total_pkr', 0) or 0)
        total_usd = round(total_pkr / 278, 2)

        if not items:
            return jsonify({'error': 'Cart is empty'}), 400

        user_id = session.get('user_id')

        conn = get_db()
        cur = conn.execute('''
            INSERT INTO orders (user_id, name, email, phone, address, city, total_usd, total_pkr, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, name, email, phone, address, city, total_usd, total_pkr, 'placed'))
        order_id = cur.lastrowid

        for item in items:
            conn.execute('''
                INSERT INTO order_items (order_id, product_name, price_usd, quantity)
                VALUES (?, ?, ?, ?)
            ''', (order_id, item.get('name', 'Item'), float(item.get('price_usd', 0) or 0), int(item.get('qty', 1) or 1)))

        conn.commit()
        conn.close()

        return jsonify({'success': True, 'order_id': order_id})

    return render_template('checkout.html')

# ============================================================
# ROUTES — ORDER TRACKING (real orders, logged-in user only)
# ============================================================
def status_to_step(status_text):
    """Maps the real DB status (set by admin) to the 0-4 step index shown on the tracker."""
    try:
        return STATUS_LABELS.index((status_text or 'placed').lower())
    except ValueError:
        return 0

@app.route('/order-tracking')
def order_tracking():
    if not session.get('user_id'):
        return redirect(url_for('login', next=url_for('order_tracking')))

    conn = get_db()
    rows = conn.execute(
        'SELECT * FROM orders WHERE user_id = ? ORDER BY created_at DESC',
        (session['user_id'],)
    ).fetchall()

    orders = []
    for o in rows:
        items = conn.execute(
            'SELECT * FROM order_items WHERE order_id = ?', (o['id'],)
        ).fetchall()
        item_names = [it['product_name'] for it in items]
        if len(item_names) == 0:
            display_name = 'Order'
        elif len(item_names) == 1:
            display_name = item_names[0]
        else:
            display_name = item_names[0] + f' + {len(item_names)-1} more'

        orders.append({
            'id': o['id'],
            'name': display_name,
            'orderId': 'EMMU-' + str(o['id']).zfill(8),
            'price': o['total_pkr'] or 0,
            'addr': (o['address'] or '') + (', ' + o['city'] if o['city'] else ''),
            'status': status_to_step(o['status']),
            'date': (o['created_at'] or '')[:10]
        })
    conn.close()

    return render_template('order_tracking.html', orders_json=json.dumps(orders))

# ============================================================
# RUN
# ============================================================
if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
