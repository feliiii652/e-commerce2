from flask import Blueprint, render_template, request, redirect, session, url_for, flash
from database import get_db

customer_bp = Blueprint("customer", __name__)


@customer_bp.route("/customer/dashboard")
def dashboard():
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    # 1. Ambil kata kunci dari input 'name="search"' di HTML
    search_query = request.args.get("search", "")

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # 2. Query dasar (Pastikan spasinya bener ya Fel)
    sql = """
        SELECT p.*, c.category_name 
        FROM products p 
        JOIN categories c ON p.category_id = c.id 
        WHERE c.category_name IN ('Hoodie', 'Kaos', 'Blouse')
        AND p.stock > 0
    """

    # 3. Jika user sedang mencari sesuatu
    if search_query:
        sql += " AND LOWER(p.product_name) LIKE LOWER(%s)"
        sql += " ORDER BY p.id DESC"
        cursor.execute(sql, (f"%{search_query}%",))
    else:
        sql += " ORDER BY p.id DESC"
        cursor.execute(sql)

    products = cursor.fetchall()

    # 4. Kirim 'search_query' balik ke HTML supaya tulisan di kotak search gak ilang
    return render_template(
        "customer_dashboard.html", products=products, search_query=search_query
    )


@customer_bp.route("/customer/checkout_instant/<int:product_id>")
def checkout_instant(product_id):
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    qty = request.args.get("qty", 1, type=int)
    voucher_code = request.args.get("voucher", "").upper()  # Ambil voucher dari URL

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
    product = cursor.fetchone()

    # Hitung harga
    subtotal = product["price"] * qty
    discount = 0

    # Cek Voucher FELI2026
    if voucher_code == "FELI2026":
        discount = subtotal * 0.1  # Diskon 10%

    total_akhir = subtotal - discount

    # KIRIM SEMUA VARIABEL KE HTML
    return render_template(
        "customer_checkout.html",
        p=product,
        qty=qty,
        subtotal=subtotal,
        discount=discount,
        total=total_akhir,
        voucher=voucher_code,
    )


@customer_bp.route("/customer/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    qty = request.args.get("qty", 1, type=int)
    if "cart" not in session:
        session["cart"] = {}

    cart = session["cart"]
    pid_str = str(product_id)
    cart[pid_str] = cart.get(pid_str, 0) + qty

    session["cart"] = cart
    session.modified = True

    flash("Produk berhasil ditambahkan ke keranjang!")
    return redirect(url_for("customer.dashboard"))


@customer_bp.route("/customer/process_order", methods=["POST"])
def process_order():
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    try:
        user_id = session["user_id"]
        
        # Ambil data alamat
        jalan = request.form.get("address")
        rt = request.form.get("rt")
        rw = request.form.get("rw")
        desa = request.form.get("desa")
        kec = request.form.get("kecamatan")
        alamat_lengkap = f"{jalan}, RT.{rt}/RW.{rw}, Desa {desa}, Kec. {kec}"

        shipping = request.form.get("shipping")
        payment = request.form.get("payment_method")
        checkout_type = request.form.get("checkout_type")
        shipping_cost = int(request.form.get("shipping_cost", 0))
        voucher_code = request.form.get("voucher_code", "").upper()

        # --- SKENARIO A: BELI DARI KERANJANG (CART) ---
        if checkout_type == "cart":
            cart = session.get("cart", {})
            if not cart:
                return redirect(url_for("customer.dashboard"))

            last_id = 0
            
            for p_id, qty in cart.items():
                cursor.execute("SELECT price, stock FROM products WHERE id = %s", (p_id,))
                p = cursor.fetchone()
                
                if p and p["stock"] >= int(qty):
                    subtotal = p["price"] * int(qty)
                    
                    query = """
                        INSERT INTO orders (user_id, product_id, quantity, total_price, address, status, shipping_service, payment_method) 
                        VALUES (%s, %s, %s, %s, %s, 'Pending', %s, %s)
                    """
                    cursor.execute(query, (user_id, p_id, qty, subtotal, alamat_lengkap, shipping, payment))
                    
                    # --- PERBAIKAN DI SINI ---
                    # Ambil ID TEPAT SETELAH INSERT, SEBELUM UPDATE
                    last_id = cursor.lastrowid 
                    
                    # Baru update stok setelah ID diamankan
                    cursor.execute("UPDATE products SET stock = stock - %s WHERE id = %s", (qty, p_id))

            db.commit()
            session.pop("cart", None)
            # Pastikan arahkan ke payment_page bukan waiting_payment biar konsisten
            return redirect(url_for("customer.payment_page", order_id=last_id))

        # --- SKENARIO B: BELI LANGSUNG (DIRECT) ---
        else:
            p_id = request.form.get("product_id")
            qty = int(request.form.get("qty", 1))

            cursor.execute("SELECT price, stock FROM products WHERE id = %s", (p_id,))
            product = cursor.fetchone()

            if not product or product["stock"] < qty:
                flash("Stok habis atau produk tidak ditemukan!")
                return redirect(url_for("customer.dashboard"))

            subtotal = product["price"] * qty
            discount = 0
            if voucher_code == "FELI2026":
                discount = subtotal * 0.1
            
            total_akhir = (subtotal + shipping_cost) - discount

            query = """
                INSERT INTO orders (user_id, product_id, quantity, total_price, address, status, shipping_service, payment_method) 
                VALUES (%s, %s, %s, %s, %s, 'Pending', %s, %s)
            """
            cursor.execute(query, (user_id, p_id, qty, total_akhir, alamat_lengkap, shipping, payment))
            
            # --- PERBAIKAN VITAL DI SINI ---
            # KITA AMBIL NOMOR ANTRIAN (ID) DULU, BARU UPDATE STOK
            new_order_id = cursor.lastrowid 
            
            cursor.execute("UPDATE products SET stock = stock - %s WHERE id = %s", (qty, p_id))

            db.commit()
            
            # Cek kalau masih 0, berarti database error
            if not new_order_id:
                flash("Gagal membuat pesanan (ID Kosong).", "danger")
                return redirect(url_for("customer.dashboard"))

            return redirect(url_for('customer.payment_page', order_id=new_order_id))

    except Exception as e:
        db.rollback()
        print(f"ERROR: {e}") 
        flash("Terjadi kesalahan sistem.")
        return redirect(url_for("customer.dashboard"))

# Ini fungsi yang menangani URL /customer/payment/9
@customer_bp.route('/payment/<int:order_id>') 
def payment_page(order_id):
    # order_id isinya angka 9
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Ambil detail pesanan nomor 9 buat ditampilin harganya
    cursor.execute("SELECT * FROM orders WHERE id = %s", (order_id,))
    order = cursor.fetchone()

    return render_template('customer_payment.html', order=order)

# Tambahkan juga rute waiting_payment supaya tidak error lagi setelah pesan
@customer_bp.route("/customer/payment/<int:order_id>")
# Pastikan URL ini sesuai: /customer/payment/<int:order_id>
@customer_bp.route("/customer/payment/<int:order_id>")
def waiting_payment(order_id):
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Ambil detail order dan produknya biar user tau bayar buat apa
    query = """
        SELECT o.*, p.product_name, p.image 
        FROM orders o 
        JOIN products p ON o.product_id = p.id 
        WHERE o.id = %s AND o.user_id = %s
    """
    cursor.execute(query, (order_id, session["user_id"]))
    order = cursor.fetchone()

    if not order:
        flash("Pesanan tidak ditemukan!")
        return redirect(url_for("customer.dashboard"))

    # Kirim data order ke HTML
    return render_template("customer_waiting_payment.html", o=order)


@customer_bp.route("/customer/cart")
def view_cart():
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    cart = session.get("cart", {})
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cart_items = []
    total_bayar = 0

    for p_id, qty in cart.items():
        cursor.execute("SELECT * FROM products WHERE id = %s", (p_id,))
        product = cursor.fetchone()
        if product:
            subtotal = product["price"] * qty
            total_bayar += subtotal
            product["qty"] = qty
            product["subtotal"] = subtotal
            cart_items.append(product)

    return render_template("customer_cart.html", items=cart_items, total=total_bayar)


@customer_bp.route("/customer/remove_from_cart/<int:product_id>")
def remove_from_cart(product_id):
    if "cart" in session:
        cart = session["cart"]
        pid_str = str(product_id)
        if pid_str in cart:
            cart.pop(pid_str)  # Menghapus item berdasarkan ID
            session["cart"] = cart
            session.modified = True
            flash("Produk berhasil dihapus dari keranjang!")

    return redirect(url_for("customer.view_cart"))


@customer_bp.route("/customer/checkout_cart")
def checkout_cart():
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    # Ambil kode voucher dari URL (jika ada)
    voucher_code = request.args.get("voucher", "").upper()
    discount = 0

    cart = session.get("cart", {})
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cart_items = []
    subtotal = 0

    for p_id, qty in cart.items():
        cursor.execute("SELECT * FROM products WHERE id = %s", (p_id,))
        product = cursor.fetchone()
        if product:
            item_total = product["price"] * qty
            subtotal += item_total
            product["qty"] = qty
            cart_items.append(product)

    # LOGIKA DISKON: Misal voucher FELI2026 dapet potong 10%
    if voucher_code == "FELI2026":
        discount = subtotal * 0.1

    total_akhir = subtotal - discount

    return render_template(
        "customer_checkout.html",
        items=cart_items,
        subtotal=subtotal,
        discount=discount,
        total=total_akhir,
        voucher=voucher_code,
    )


@customer_bp.route("/customer/orders")
def view_orders():
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor(dictionary=True)
    user_id = session["user_id"]

    # Ambil data pesanan gabung dengan data produk
    query = """
        SELECT o.*, p.product_name, p.image 
        FROM orders o 
        JOIN products p ON o.product_id = p.id 
        WHERE o.user_id = %s 
        ORDER BY o.id DESC
    """
    cursor.execute(query, (user_id,))
    orders = cursor.fetchall()

    return render_template("customer_orders.html", orders=orders)


@customer_bp.route("/logout")
def logout():
    session.clear()  # Menghapus semua data login
    flash("Kamu telah berhasil keluar.")
    return redirect(url_for("login"))


@customer_bp.route("/customer/vouchers")
def view_vouchers():  # <--- Pakai nama ini agar lebih jelas
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    # Sementara kita buat list manual dulu biar ada isinya
    available_vouchers = [
        {
            "code": "FELI2026",
            "desc": "Diskon Khusus Pelajar 10%",
            "min_pembelian": "Rp 0",
        },
        {
            "code": "INFORMATIKA",
            "desc": "Potongan Rp 15.000 (Khusus Kaos)",
            "min_pembelian": "Rp 100.000",
        },
    ]

    return render_template("customer_vouchers.html", vouchers=available_vouchers)


@customer_bp.route("/customer/order/detail/<int:order_id>")
def order_detail(order_id):
    if session.get("role") != "customer":
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Ambil detail pesanan lengkap dengan data produknya
    query = """
        SELECT o.*, p.product_name, p.image, p.price as unit_price 
        FROM orders o 
        JOIN products p ON o.product_id = p.id 
        WHERE o.id = %s AND o.user_id = %s
    """
    cursor.execute(query, (order_id, session["user_id"]))
    order = cursor.fetchone()

    if not order:
        flash("Pesanan tidak ditemukan!")
        return redirect(url_for("customer.view_orders"))

    return render_template("customer_order_detail.html", o=order)

# File: routes/customer.py (Tambahkan di bagian bawah)

@customer_bp.route('/my_orders')
def my_orders():
    # 1. Cek apakah user sudah login
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    
    # 2. Ambil semua pesanan milik user ini
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Join ke tabel produk biar dapet nama & gambar produknya
    query = """
        SELECT o.*, p.product_name, p.image 
        FROM orders o 
        JOIN products p ON o.product_id = p.id 
        WHERE o.user_id = %s 
        ORDER BY o.order_date DESC
    """
    cursor.execute(query, (user_id,))
    my_orders = cursor.fetchall()
    
    return render_template('customer_orders.html', orders=my_orders)