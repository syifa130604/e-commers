from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime, timedelta

app = Flask(__name__)

# DATA PRODUK (Lengkap dengan Rating & Ulasan)
products = [
    {"id": 0, "nama": "Kaos Sasuke", "harga": 50000, "stok": 9, "gambar": "kaos.jpg", "rating": 5, "ulasan": "Bahannya adem dan sablonnya rapi!"},
    {"id": 1, "nama": "Hoodie", "harga": 120000, "stok": 4, "gambar": "hoodie.jpg", "rating": 4, "ulasan": "Nyaman dipake, pengiriman cepat."},
    {"id": 2, "nama": "Jaket", "harga": 150000, "stok": 3, "gambar": "jaket.jpg", "rating": 5, "ulasan": "Keren banget, pas di badan."},
    {"id": 3, "nama": "Celana Jeans", "harga": 130000, "stok": 6, "gambar": "celana.jpg", "rating": 4, "ulasan": "Bahan tebal dan stretch."},
    {"id": 4, "nama": "Dress Aesthetic", "harga": 170000, "stok": 4, "gambar": "dress.jpg", "rating": 5, "ulasan": "Cantik sekali warnanya!"}
]

orders = []
returns = []

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/buy/<int:id>', methods=['GET', 'POST'])
def buy(id):
    product = next((p for p in products if p['id'] == id), None)
    ongkir = 15000 
    
    if request.method == 'POST':
        tgl_tiba = (datetime.now() + timedelta(days=3)).strftime('%d %B %Y')
        if product['stok'] > 0:
            product['stok'] -= 1
            orders.append({
                'produk': product['nama'],
                'nama': request.form['nama'],
                'alamat': request.form['alamat'],
                'kurir': request.form['kurir'],
                'metode': request.form['metode'],
                'total': product['harga'] + ongkir,
                'tgl_tiba': tgl_tiba,
                'status': 'Diproses'
            })
        return redirect(url_for('orders_page'))
    return render_template('buy.html', product=product, ongkir=ongkir)

@app.route('/orders')
def orders_page():
    return render_template('orders.html', orders=orders)

@app.route('/return', methods=['GET', 'POST'])
def return_page():
    if request.method == 'POST':
        returns.append({
            'nama': request.form['nama'], 
            'produk': request.form['produk'], 
            'alasan': request.form['alasan']
        })
    return render_template('return.html', returns=returns)

if __name__ == '__main__':
    app.run(debug=True)