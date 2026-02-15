import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import get_db
from werkzeug.utils import secure_filename
from routes.admin import admin_bp
from routes.customer import customer_bp
from routes.staff import staff_bp


app = Flask(__name__)
app.secret_key = "felisya_secret_key"
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

app.register_blueprint(admin_bp)
app.register_blueprint(customer_bp)


@app.route("/")
def index():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM users WHERE username = %s AND password = %s",
            (username, password),
        )
        user = cursor.fetchone()

        if user:
            session["user_id"] = user["id"]
            session["name"] = user["username"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect(url_for("admin_dashboard"))
            else:
                return redirect(url_for("customer.dashboard"))
        else:
            flash("Username atau Password salah!")
            return redirect(url_for("login"))

    return render_template("login.html")




@app.route("/admin/product/new", methods=["GET", "POST"])
def add_product():
    list_fashion = ["Hoodie", "Kaos", "Blouse"]

    if request.method == "POST":
        # 1. Ambil data dari form
        name = request.form.get("name")
        category_name = request.form.get("category")
        stock = request.form.get("stock")
        price = request.form.get("price")
        tiktok_link = request.form.get("tiktok_link")

        # 2. Proses Upload Gambar
        file = request.files.get("image")
        if file and file.filename != "":
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        else:
            filename = "default.jpg"

        # 3. KONEKSI DAN SIMPAN
        db = get_db()
        cursor = db.cursor(dictionary=True)

        try:
            # A. Cari ID Kategori
            cursor.execute(
                "SELECT id FROM categories WHERE category_name = %s", (category_name,)
            )
            res = cursor.fetchone()

            if res:
                cat_id = res["id"]
            else:
                # Jika kategori tidak ditemukan, kita buatkan otomatis
                cursor.execute(
                    "INSERT INTO categories (category_name) VALUES (%s)",
                    (category_name,),
                )
                db.commit()
                cat_id = cursor.lastrowid

            # B. Simpan Produk (CUKUP SATU KALI SAJA)
            query = """
                INSERT INTO products (product_name, category_id, stock, price, image, tiktok_link) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (name, cat_id, stock, price, filename, tiktok_link))
            db.commit()

            print(f"✅ Produk {name} Berhasil Disimpan!")
            return redirect(url_for("admin_dashboard"))

        except Exception as e:
            db.rollback()
            print(f"❌ Error Simpan Database: {e}")
            return f"Terjadi kesalahan: {e}"

    return render_template("admin_add_product.html", categories=list_fashion)


# 1. FUNGSI TAMBAH KE KERANJANG (Menggunakan Session)



# 2. FUNGSI BELI SEKARANG (Langsung ke halaman Checkout)


@app.route("/admin/dashboard")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect(url_for("login"))
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Query 1: Data Produk (untuk tabel)
    cursor.execute(
        "SELECT p.*, c.category_name FROM products p JOIN categories c ON p.category_id = c.id ORDER BY p.id DESC"
    )
    products = cursor.fetchall()

    # Query 2: Data Grafik Stok
    cursor.execute(
        "SELECT c.category_name, SUM(p.stock) as total_stok FROM categories c LEFT JOIN products p ON c.id = p.category_id GROUP BY c.category_name"
    )
    chart_data = cursor.fetchall()

    # Query 3: TOTAL PENDAPATAN (Ini yang baru ✨)
    cursor.execute("SELECT SUM(total_price) as total_duit FROM orders")
    income_data = cursor.fetchone()
    total_income = income_data["total_duit"] if income_data["total_duit"] else 0

    return render_template(
        "admin_dashboard.html",
        products=products,
        data=chart_data,
        total_income=total_income,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        # Gunakan .get() agar tidak KeyError kalau inputnya kosong
        full_name = request.form.get("name", "")
        u_name = request.form.get("username", "").lower().strip()
        u_pass = request.form.get("password", "")

        db = get_db()
        cursor = db.cursor()

        try:
            # Karena di phpMyAdmin kamu 'name' tidak ada, simpan saja ke 'username'
            # ATAU abaikan saja variabel full_name-nya
            cursor.execute(
                "INSERT INTO users (username, password, role) VALUES (%s, %s, 'customer')",
                (u_name, u_pass),
            )
            db.commit()

            flash("Registrasi Berhasil! Silahkan Login")
            return redirect(url_for("login", registered_user=u_name))

        except Exception as e:
            db.rollback()
            print(f"Error Detail: {e}")
            flash("Username ini sudah ada di database!")
            return redirect(url_for("register"))

    return render_template("register.html")

@staff_bp.route("/staff/dashboard")
def staff_dashboard():
    # Pastikan HANYA staff yang bisa masuk
    if session.get("role") != "staff":
        flash("Akses ditolak! Khusus Staff.")
        return redirect(url_for("login"))



@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)


