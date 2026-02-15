from flask import Blueprint, render_template, session, redirect, url_for, flash
from database import get_db # Sesuaikan dengan cara kamu import DB

staff_bp = Blueprint('staff', __name__)

@staff_bp.route("/staff/dashboard")
def staff_dashboard():
    # PROTEKSI: Cek apakah yang login beneran Staff
    if session.get("role") != "staff":
        flash("Akses ditolak! Halaman ini khusus untuk Staff Operasional.")
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # 1. Ambil Pesanan yang Statusnya 'Pending' (Perlu dikirim)
    query_orders = """
        SELECT o.*, u.name as customer_name, p.name as product_name, p.image 
        FROM orders o 
        JOIN users u ON o.user_id = u.id 
        JOIN products p ON o.product_id = p.id
        WHERE o.status = 'Pending'
        ORDER BY o.id DESC
    """
    cursor.execute(query_orders)
    pending_orders = cursor.fetchall()

    # 2. Hitung jumlah paket yang siap kirim untuk kartu statistik
    total_pending = len(pending_orders)

    # 3. Ambil data produk yang stoknya menipis (Alert untuk Staff)
    cursor.execute("SELECT name, stock FROM products WHERE stock < 5")
    low_stock_items = cursor.fetchall()
    total_low_stock = len(low_stock_items)

    return render_template("staff_dashboard.html", 
                           orders=pending_orders, 
                           total_pending=total_pending,
                           total_low_stock=total_low_stock)