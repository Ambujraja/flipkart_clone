from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'flipkart_secret_key_123'
# Dummy Data: Flipkart jaise products ki list
PRODUCTS = [
    {
        "id": 1,
        "name": "Samsung Galaxy S24 Ultra",
        "price": "₹1,29,999",
        "old_price": "₹1,44,999",
        "discount": "10% off",
        "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=500",
        "description": "12GB RAM, 256GB Storage, AI Camera Features."
    },
    {
        "id": 2,
        "name": "Apple MacBook Air M3",
        "price": "₹1,14,900",
        "old_price": "₹1,24,900",
        "discount": "8% off",
        "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500",
        "description": "8-Core CPU, 10-Core GPU, 8GB Unified Memory."
    },
    {
        "id": 3,
        "name": "Sony WH-1000XM5 Headphones",
        "price": "₹29,990",
        "old_price": "₹34,990",
        "discount": "14% off",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",
        "description": "Best-in-class Noise Cancelling, 30 Hrs Battery Life."
    }
]

# 1. Homepage Route (Saare products dikhane ke liye)
@app.route('/')
def home():
    return render_template('index.html', products=PRODUCTS)

# 2. Product Detail Route (Kisi ek product par click karne par)
@app.route('/product/<int:product_id>')
def product_detail(product_id):
    # Product list me se sahi ID wala product dhoondhein
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product is None:
        abort(404) # Agar ID galat ho to error dikhayein
    return render_template('product.html', product=product)


# 1. Product ko cart mein add karne ka logic
@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = []

    product_to_add = None
    for p in PRODUCTS:
        if p['id'] == product_id:
            product_to_add = p
            break

    if product_to_add:
        session['cart'].append(product_to_add)
        session.modified = True

    return redirect(url_for('view_cart'))


# 2. Cart Page dekhne ka logic
@app.route('/cart')
def view_cart():
    cart_items = session.get('cart', [])
    return render_template('cart.html', cart=cart_items)
if __name__ == '__main__':
    app.run(debug=True)