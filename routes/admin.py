from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db
import os
from werkzeug.utils import secure_filename

admin_bp = Blueprint('admin', __name__)

# =========================================================
# 1. BAGIAN KATEGORI (Solusi Error: admin.category_page)
# =========================================================

@admin_bp.route('/admin/categories')
def category_page():  # <--- HTML minta nama ini
    if session.get('role') != 'admin': return redirect(url_for('login'))
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM categories ORDER BY id DESC")
    categories = cursor.fetchall()
    return render_template('admin_categories.html', categories=categories)

@admin_bp.route("/admin/add_category", methods=["POST"])
def add_category():
    if session.get("role") != "admin": return redirect(url_for("login"))
    name = request.form.get("category_name")
    if name:
        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute("INSERT INTO categories (category_name) VALUES (%s)", (name,))
            db.commit()
            flash("Kategori berhasil ditambahkan!", "success")
        except Exception as e:
            db.rollback()
            flash(f"Gagal: {e}", "danger")
    return redirect(url_for("admin.category_page"))

@admin_bp.route("/admin/update_category", methods=["POST"])
def update_category():
    if session.get("role") != "admin": return redirect(url_for("login"))
    cat_id = request.form.get("category_id")
    new_name = request.form.get("category_name")
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE categories SET category_name = %s WHERE id = %s", (new_name, cat_id))
    db.commit()
    return redirect(url_for("admin.category_page"))

@admin_bp.route("/admin/delete_category/<int:id>")
def delete_category(id):
    if session.get("role") != "admin": return redirect(url_for("login"))
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM categories WHERE id = %s", (id,))
    db.commit()
    return redirect(url_for("admin.category_page"))


# =========================================================
# 2. BAGIAN PRODUK (Solusi Error: manage_products & add_page)
# =========================================================

# --- Solusi Error: admin.manage_products ---
@admin_bp.route("/admin/products")
def manage_products(): # <--- HTML minta nama ini
    if session.get("role") != "admin": return redirect(url_for("login"))
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT p.*, c.category_name FROM products p JOIN categories c ON p.category_id = c.id ORDER BY p.id DESC")
    all_products = cursor.fetchall()
    return render_template("admin_manage_products.html", products=all_products)

# --- Solusi Error: admin.add_page ---
@admin_bp.route("/admin/product/new")
def add_page(): # <--- HTML minta nama ini
    if session.get('role') != 'admin': return redirect(url_for('login'))
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM categories")
    categories = cursor.fetchall()
    return render_template("admin_add_product.html", categories=categories)

# --- Solusi Error: admin.add_product_page ---
# (Kita buatkan alias biar HTML yang manggil nama ini tetap jalan)
@admin_bp.route("/admin/product/new_alternate")
def add_product_page(): # <--- Alias Cadangan
    return add_page()

# --- Proses Simpan ---
@admin_bp.route('/admin/save', methods=['POST'])
def save_product():
    if session.get('role') != 'admin': return redirect(url_for('login'))
    name = request.form['name']
    price = request.form['price']
    stock = request.form['stock']
    cat_id = request.form['category_id']
    file = request.files.get('image')
    
    filename = 'default.jpg'
    if file and file.filename != '':
        filename = secure_filename(file.filename)
        file.save(os.path.join('static/uploads', filename))

    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO products (category_id, product_name, price, stock, image) VALUES (%s, %s, %s, %s, %s)", 
                   (cat_id, name, price, stock, filename))
    db.commit()
    return redirect(url_for('admin.manage_products'))

# --- Edit & Hapus ---
@admin_bp.route('/admin/edit/<int:id>')
def edit_page(id):
    if session.get('role') != 'admin': return redirect(url_for('login'))
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
    product = cursor.fetchone()
    cursor.execute("SELECT * FROM categories")
    categories = cursor.fetchall()
    return render_template('admin_edit_product.html', p=product, categories=categories)

@admin_bp.route('/admin/update/<int:id>', methods=['POST'])
def update_product(id):
    if session.get('role') != 'admin': return redirect(url_for('login'))
    name = request.form['name']
    price = request.form['price']
    stock = request.form['stock']
    db = get_db()
    cursor = db.cursor()
    file = request.files.get('image')
    
    if file and file.filename != '':
        filename = secure_filename(file.filename)
        file.save(os.path.join('static/uploads', filename))
        cursor.execute("UPDATE products SET product_name=%s, price=%s, stock=%s, image=%s WHERE id=%s", (name, price, stock, filename, id))
    else:
        cursor.execute("UPDATE products SET product_name=%s, price=%s, stock=%s WHERE id=%s", (name, price, stock, id))
    db.commit()
    return redirect(url_for('admin.manage_products'))

@admin_bp.route('/admin/delete/<int:id>')
def delete_product(id):
    if session.get('role') != 'admin': return redirect(url_for('login'))
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM products WHERE id = %s", (id,))
    db.commit()
    return redirect(url_for('admin.manage_products'))


# =========================================================
# 3. BAGIAN ORDER
# =========================================================

# =========================================================
# 3. MANAJEMEN PESANAN (LOGIKA E-COMMERCE LENGKAP)
# =========================================================

@admin_bp.route('/admin/orders')
def manage_orders():
    if session.get('role') != 'admin': return redirect(url_for('login'))
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Ambil data order + info user + info produk
    query = """
        SELECT o.*, u.username, p.product_name, p.image, p.price 
        FROM orders o 
        JOIN users u ON o.user_id = u.id 
        JOIN products p ON o.product_id = p.id 
        ORDER BY o.order_date DESC
    """
    cursor.execute(query)
    all_orders = cursor.fetchall()
    
    return render_template('admin_orders.html', orders=all_orders)

# Route untuk update status bertahap


# Route untuk Cetak Invoice / Label Pengiriman
# --- Tambahkan di paling bawah routes/admin.py ---

@admin_bp.route('/admin/order/print/<int:order_id>')
def print_invoice(order_id):
    if session.get('role') != 'admin': return redirect(url_for('login'))
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Ambil data lengkap: Order + User (buat Alamat) + Produk
    query = """
        SELECT o.*, u.username, p.product_name, p.price, p.image 
        FROM orders o 
        JOIN users u ON o.user_id = u.id 
        JOIN products p ON o.product_id = p.id 
        WHERE o.id = %s
    """
    cursor.execute(query, (order_id,))
    order_data = cursor.fetchone()
    
    # Kalau order gak ketemu, balik ke dashboard
    if not order_data:
        return redirect(url_for('admin.manage_orders'))
        
    # Buka halaman kertas resi
    return render_template('admin_invoice.html', data=order_data)

# Route untuk mengubah status pesanan (Admin klik tombol disini)
# --- FILE: routes/admin.py ---

# File: routes/admin.py

@admin_bp.route('/admin/order/status/<int:order_id>/<new_status>')
def update_order_status(order_id, new_status):
    # 1. Cek Login
    if session.get('role') != 'admin': return redirect(url_for('login'))
    
    db = get_db()
    cursor = db.cursor()
    
    # 2. Update Status (Perhatikan ejaannya)
    # Ini perintah intinya: UBAH status JADI 'confirmed' DIMANA id = 5
    cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (new_status, order_id))
    
    # 3. WAJIB ADA INI! (Tombol Save-nya database)
    db.commit() 
    
    # 4. Balik ke halaman list order
    return redirect(url_for('admin.manage_orders'))

# --- Tambahkan di routes/admin.py ---

@admin_bp.route('/admin/order/detail/<int:order_id>')
def order_detail(order_id):
    if session.get('role') != 'admin': return redirect(url_for('login'))
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Ambil data super lengkap (Order + User + Produk)
    query = """
        SELECT o.*, u.username, p.product_name, p.image, p.price 
        FROM orders o 
        JOIN users u ON o.user_id = u.id 
        JOIN products p ON o.product_id = p.id 
        WHERE o.id = %s
    """
    cursor.execute(query, (order_id,))
    order = cursor.fetchone()
    
    if not order:
        return redirect(url_for('admin.manage_orders'))
        
    return render_template('admin_order_detail.html', o=order)