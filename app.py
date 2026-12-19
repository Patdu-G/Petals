import os
import json
from datetime import date
from flask import Flask, render_template, session, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_
from werkzeug.security import generate_password_hash, check_password_hash
import catalog

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_this_later'

# --- DATABASE CONFIGURATION ---
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'petals.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- 1. FILE HELPERS (Users & Stocks) ---
USER_FILE = 'users.json'
STOCK_FILE = 'stocks.json'

def load_users():
    if not os.path.exists(USER_FILE): return []
    with open(USER_FILE, 'r') as f:
        try: return json.load(f)
        except json.JSONDecodeError: return []

def save_users(users):
    with open(USER_FILE, 'w') as f: json.dump(users, f, indent=4)

# NEW: Stock Management Helpers
def load_stocks():
    if not os.path.exists(STOCK_FILE): return {}
    with open(STOCK_FILE, 'r') as f:
        try: return json.load(f)
        except json.JSONDecodeError: return {}

def save_stocks(stocks):
    with open(STOCK_FILE, 'w') as f: json.dump(stocks, f, indent=4)


# Image paths in the database are stored as "static/x.png", "/static/x.png" or "x.png".
# This turns any of them into a working URL: "/static/x.png"
def asset(path):
    path = (path or '').lstrip('/')
    if not path.startswith('static/'):
        path = 'static/' + path
    return '/' + path

app.jinja_env.filters['asset'] = asset


# --- 2. PRODUCT DATABASE MODEL ---
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    brand = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False) 
    image = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=True)
    
    # Gallery
    thumb_1 = db.Column(db.String(100), default="/static/bal-pic.webp")
    thumb_2 = db.Column(db.String(100), default="/static/bal-pic.webp")
    thumb_3 = db.Column(db.String(100), default="/static/bal-pic.webp")

    # Notes
    top_note_1 = db.Column(db.String(100), default="Top Note")
    top_img_1 = db.Column(db.String(100), default="/static/default_note.jpg")
    top_note_2 = db.Column(db.String(100), default="Top Note")
    top_img_2 = db.Column(db.String(100), default="/static/default_note.jpg")
    top_note_3 = db.Column(db.String(100), default="Top Note")
    top_img_3 = db.Column(db.String(100), default="/static/default_note.jpg")

    mid_note_1 = db.Column(db.String(100), default="Mid Note")
    mid_img_1 = db.Column(db.String(100), default="/static/default_note.jpg")
    mid_note_2 = db.Column(db.String(100), default="Mid Note")
    mid_img_2 = db.Column(db.String(100), default="/static/default_note.jpg")

    base_note_1 = db.Column(db.String(100), default="Base Note")
    base_img_1 = db.Column(db.String(100), default="/static/default_note.jpg")
    base_note_2 = db.Column(db.String(100), default="Base Note")
    base_img_2 = db.Column(db.String(100), default="/static/default_note.jpg")


# --- 3. LOGIN & REGISTER ROUTES ---

@app.route('/')
def index():
    # No check. Always go to login.
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET': return render_template('login.html')
    username = request.form.get('username')
    password = request.form.get('password')
    
    users = load_users()
    user_found = None
    for user in users:
        if user['username'] == username:
            user_found = user
            break
            
    if user_found and check_password_hash(user_found['password'], password):
        session['user_name'] = username
        return redirect(url_for('home'))
    else:
        return render_template('login.html', error='Wrong username or password.', username=username), 401

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET': return render_template('register.html')
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')
    confirm_pw = request.form.get('confirm_password')
    
    def fail(message):
        return render_template('register.html', error=message, username=username, email=email), 400

    if not username or not email or not password:
        return fail('Please fill in every field.')
    if len(password) < 6:
        return fail('Password must be at least 6 characters.')
    if password != confirm_pw:
        return fail("Passwords don't match.")

    users = load_users()
    for user in users:
        if user['username'] == username: return fail('That username is already taken.')
        if user.get('email') == email: return fail('That email is already registered.')

    hashed_password = generate_password_hash(password)
    users.append({"username": username, "email": email, "password": hashed_password})
    save_users(users)
    
    session['user_name'] = username
    return redirect(url_for('home'))

@app.route('/logout')
def logout():
    session.pop('user_name', None)
    return redirect(url_for('login'))


# --- 4. MAIN SHOP ROUTES ---

@app.route('/website.html')
def home():
    if 'user_name' not in session: return redirect(url_for('login'))
    return render_template('website.html', username=session['user_name'])

@app.route('/explore.html')
def explore(): return render_template('explore.html')
@app.route("/men's.html")
def mens(): return render_template("men's.html")
@app.route('/fresh.html')
def fresh(): return render_template('fresh.html')
@app.route('/winter.html')
def winter(): return render_template('winter.html')


# --- 5. CART & CHECKOUT ROUTES ---

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    data = request.get_json(silent=True) or {}

    # --- Validate input ---
    try:
        product_id = int(data.get('id'))
        qty = int(data.get('qty', 1))
    except (TypeError, ValueError):
        return jsonify({'success': False, 'message': 'Invalid product or quantity.'}), 400
    size = str(data.get('size', '100'))
    if qty < 1:
        return jsonify({'success': False, 'message': 'Quantity must be at least 1.'}), 400
    if size not in catalog.SIZE_MULTIPLIER:
        return jsonify({'success': False, 'message': 'Invalid size.'}), 400

    product = db.session.get(Product, product_id)
    if product is None:
        return jsonify({'success': False, 'message': 'Product not found.'}), 404

    # --- Stock check (counts what is already in the cart) ---
    cart = session.get('cart', [])
    already_in_cart = sum(item['qty'] for item in cart if item['id'] == product_id)
    available_stock = load_stocks().get(str(product_id), 0)
    if already_in_cart + qty > available_stock:
        left = max(available_stock - already_in_cart, 0)
        return jsonify({'success': False, 'message': f'Only {left} left in stock.'})

    # --- Price is decided here, never by the browser ---
    unit_price = round(product.price * catalog.SIZE_MULTIPLIER[size])

    for item in cart:
        if item['id'] == product_id and item['size'] == size:
            item['qty'] += qty
            break
    else:
        cart.append({
            'id': product_id,
            'name': product.name,
            'price': unit_price,
            'size': size,
            'qty': qty,
            'image': asset(product.image),
        })

    session['cart'] = cart
    session.modified = True
    return jsonify({'success': True, 'cart_count': sum(item['qty'] for item in cart)})


@app.route('/cart')
def view_cart():
    cart = session.get('cart', [])
    total_price = 0
    for item in cart: total_price += (item['price'] * item['qty'])
    return render_template('cart.html', cart_items=cart, total=total_price)

@app.route('/cart/remove/<int:index>', methods=['POST'])
def remove_from_cart(index):
    cart = session.get('cart', [])
    if 0 <= index < len(cart):
        cart.pop(index)
        session['cart'] = cart
        session.modified = True
    return redirect(url_for('view_cart'))

@app.route('/checkout')
def checkout():
    cart = session.get('cart', [])
    if not cart:
        return redirect(url_for('view_cart'))
    total_price = 0
    for item in cart: total_price += (item['price'] * item['qty'])
    return render_template('checkout.html', cart_items=cart, total=total_price)


# --- 6. ORDER SYSTEM (UPDATES STOCK) ---

@app.route('/place_order', methods=['POST'])
def place_order():
    # 1. Get Cart
    cart = session.get('cart', [])
    if not cart: return "Error: Cart is empty"
    
    # 2. Check Stocks One More Time (Safety Check)
    stocks = load_stocks()
    
    # Loop 1: Just CHECK if everything is okay
    for item in cart:
        pid = str(item['id'])
        qty_needed = item['qty']
        if stocks.get(pid, 0) < qty_needed:
            return f"Error: Item '{item['name']}' is out of stock! Please go back to cart."

    # Loop 2: DEDUCT the stock
    for item in cart:
        pid = str(item['id'])
        stocks[pid] -= item['qty']
    
    # Save the updated numbers to file
    save_stocks(stocks)

    # 3. Process the Order (Your original logic)
    name = request.form.get('name')
    phone = request.form.get('phone')
    city = request.form.get('city')
    zip_code = request.form.get('zip')
    address_line = request.form.get('address')
    full_address = f"{address_line}, {city} {zip_code}"
    payment = request.form.get('payment_method')
    
    total = 0
    items_list = []
    for item in cart:
        total += (item['price'] * item['qty'])
        items_list.append({
            "product": item['name'],
            "size": item['size'],
            "qty": item['qty']
        })
    
    order_file = 'order.json'
    if os.path.exists(order_file):
        with open(order_file, 'r') as f:
            try: orders_data = json.load(f)
            except json.JSONDecodeError: orders_data = [] 
    else:
        orders_data = []

    new_order_id = 1001 + len(orders_data)
    new_order = {
        "order_id": new_order_id,
        "customer": {"name": name, "phone": phone, "address": full_address},
        "items": items_list,
        "total_price": total,
        "payment_method": payment,
        "status": "Pending",
        "date": date.today().isoformat()
    }
    
    orders_data.append(new_order)
    with open(order_file, 'w') as f: json.dump(orders_data, f, indent=4)
    
    session.pop('cart', None)
    
    return render_template('order_success.html', order=new_order)

@app.route('/orders')
def view_orders():
    order_file = 'order.json'
    if os.path.exists(order_file):
        with open(order_file, 'r') as f: orders = json.load(f)
    else: orders = []
    return jsonify(orders)


# --- 7. DYNAMIC PRODUCT ROUTES ---

def render_product(product):
    details = catalog.BY_NAME.get(product.name, {})
    stock = load_stocks().get(str(product.id), 0)
    return render_template('product_details.html', product=product, details=details,
                           stock=stock, sizes=catalog.SIZE_MULTIPLIER)

@app.route('/product/<int:id>')
def product_detail(id):
    return render_product(Product.query.get_or_404(id))

# /<slug>-info.html  ->  product page from the catalog, an old static template, or "coming soon"
@app.route('/<slug>-info.html')
def info_page(slug):
    if slug in catalog.PRODUCTS:
        product = Product.query.filter_by(name=catalog.PRODUCTS[slug]['name']).first()
        if product:
            return render_product(product)
    template = f'{slug}-info.html'
    if os.path.exists(os.path.join(basedir, 'templates', template)):
        return render_template(template)
    return render_template('coming_soon.html', slug=slug), 404

@app.route('/search')
def search():
    query = request.args.get('q')
    if query:
        results = Product.query.filter(
            or_(
                Product.name.ilike(f'%{query}%'),
                Product.brand.ilike(f'%{query}%'),
                Product.description.ilike(f'%{query}%'),
                Product.top_note_1.ilike(f'%{query}%'),
                Product.mid_note_1.ilike(f'%{query}%'),
                Product.base_note_1.ilike(f'%{query}%')
            )
        ).all()
    else: results = []
    return render_template('explore.html', products=results, search_term=query)


# --- 8. SETUP ---
def create_initial_data():
    if not os.path.exists('petals.db'):
        with app.app_context():
            db.create_all()
            
            # 1. Bal D'Afrique
            p1 = Product(
                name="Bal D'Afrique",
                brand="Byredo",
                price=1445,
                image="static/bal-pic.webp",
                category="Niche",
               description="""<b> Bal d'Afrique</b> is more than just a fragrance—it’s a love letter to multicultural
      celebration, inspired by Ben Gorham’s travels and memories of time spent with his father in Africa. His
      experiences shaped a deep connection to the continent’s landscapes and diverse traditions.<br>
      <br>The fragrance opens with vibrant citrus and African florals, evoking the energy of bustling markets. At its
      heart, an earthy bouquet of Violet and Cyclamen reflects the untamed beauty of Africa’s wild spaces. A warm base
      of Woods and Tonka Beans lingers, intertwining the lively spirit of his travels with an enduring sense of depth,
      inviting connection to Africa and beyond.""", 
      
                thumb_1="static/bal-pic4.png", thumb_2="static/bal-pic2.jpg", thumb_3="static/bal-pic3.webp",
                top_note_1="African Marigold", top_img_1="/static/marigold.jpg",
                top_note_2="Bergamot", top_img_2="/static/bergamot.avif",
                top_note_3="Agathosma", top_img_3="/static/agathosma.jpg",
                mid_note_1="Violet", mid_img_1="/static/violet-pic.jpg",
                mid_note_2="Cyclamen", mid_img_2="/static/cyclamen-pic.jpg",
                base_note_1="Vetiver", base_img_1="/static/vetiver-pic.jpg",
                base_note_2="Cedar", base_img_2="/static/cedarwood-pic.jpg"
            )

            # 2. Babycat
            p2 = Product(
                name="Babycat",
                brand="Yves Saint Laurent",
                price=1445,
                image="/static/baby-pic3.png",
                category="Designer",
                description="Iconic leopard print, warm spices and vanilla.",
                thumb_1="/static/baby-pic3.png", thumb_2="/static/baby-pic3.png", thumb_3="/static/baby-pic3.png",
                top_note_1="Black & Pink Pepper", top_img_1="/static/bp pepper.jpg",
                top_note_2="Black Pepper", top_img_2="/static/pepper.avif",
                top_note_3="Elemi", top_img_3="/static/elemi.webp",
                mid_note_1="Olibanum", mid_img_1="/static/olibanum.webp",
                mid_note_2="Saffron", mid_img_2="/static/saffron.webp",
                base_note_1="Bourbon Vanilla", base_img_1="/static/bvanilla.jpg",
                base_note_2="Suede", base_img_2="/static/suede.jpg"
            )

            db.session.add(p1)
            db.session.add(p2)
            db.session.commit()
            print("Database created for Products only!")

DEFAULT_STOCK = 10   # stock given to products that don't have an entry in stocks.json yet

def ensure_catalog():
    """Add any product from catalog.py that is missing from the database."""
    with app.app_context():
        db.create_all()
        stocks = load_stocks()
        changed = False
        for details in catalog.PRODUCTS.values():
            product = Product.query.filter_by(name=details['name']).first()
            if product is None:
                product = Product(name=details['name'], brand=details['brand'], price=details['price'],
                                  image='/static/' + details['image'], category=details['category'],
                                  description=details.get('description', ''))
                db.session.add(product)
                db.session.commit()
                print(f"Added to database: {product.name}")
            if str(product.id) not in stocks:
                stocks[str(product.id)] = DEFAULT_STOCK
                changed = True
        if changed:
            save_stocks(stocks)

if __name__ == '__main__':
    create_initial_data()
    ensure_catalog()
    app.run(debug=True, host='0.0.0.0', port=5000)