import os
import re
import warnings
from datetime import date
from decimal import Decimal
from functools import wraps
from pathlib import Path
from uuid import uuid4

import bcrypt
import mysql.connector
from dotenv import load_dotenv
from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from PIL import Image, UnidentifiedImageError
from werkzeug.exceptions import RequestEntityTooLarge

load_dotenv()

app = Flask(__name__, static_folder="assets", static_url_path="/assets")
app.secret_key = os.getenv("SECRET_KEY", "local-development-key-change-me")
MAX_CAR_IMAGE_SIZE = 5 * 1024 * 1024
app.config["MAX_CONTENT_LENGTH"] = MAX_CAR_IMAGE_SIZE + 1024 * 1024
CAR_COLORS = ("Black Metallic", "Silver Metallic", "White Solid")


class InvalidCarImage(ValueError):
    pass


def save_car_image(upload):
    upload.stream.seek(0, os.SEEK_END)
    size = upload.stream.tell()
    upload.stream.seek(0)
    if size > MAX_CAR_IMAGE_SIZE:
        raise InvalidCarImage("Ukuran gambar maksimal 5 MB.")

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(upload.stream) as image:
                extension = {
                    "JPEG": ".jpg",
                    "PNG": ".png",
                    "WEBP": ".webp",
                }.get(image.format)
                if not extension:
                    raise InvalidCarImage("Format gambar harus JPG, PNG, atau WEBP.")
                image.verify()
    except InvalidCarImage:
        raise
    except (
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
        OSError,
        UnidentifiedImageError,
    ) as exc:
        raise InvalidCarImage(
            "File tidak valid. Unggah gambar JPG, PNG, atau WEBP."
        ) from exc

    upload_dir = Path(app.static_folder) / "uploads" / "cars"
    upload_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid4().hex}{extension}"
    destination = upload_dir / filename
    upload.stream.seek(0)
    upload.save(destination)
    return destination.relative_to(Path(app.static_folder)).as_posix()


def parse_kilometers(value):
    value = value.strip()
    if re.fullmatch(r"[0-9]+", value):
        return int(value)
    if re.fullmatch(r"[0-9]{1,3}(?:[.,][0-9]{3})+", value):
        return int(value.replace(".", "").replace(",", ""))
    raise ValueError("Masukkan KM sebagai angka bulat, misalnya 50000 atau 50.000.")


def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "db_sewamobil_lepaskunci"),
        charset="utf8mb4",
    )


def fetch_all(sql, params=()):
    conn = get_db()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)
        return cursor.fetchall()
    finally:
        conn.close()


def fetch_one(sql, params=()):
    rows = fetch_all(sql, params)
    return rows[0] if rows else None


def execute(sql, params=()):
    conn = get_db()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


@app.errorhandler(RequestEntityTooLarge)
def request_too_large(_error):
    return "Upload terlalu besar. Batas gambar adalah 5 MB.", 413


def hash_password(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(stored_hash, password):
    if stored_hash.startswith(("$2a$", "$2b$", "$2y$")):
        normalized_hash = "$2b$" + stored_hash[4:] if stored_hash.startswith("$2y$") else stored_hash
        try:
            return bcrypt.checkpw(password.encode("utf-8"), normalized_hash.encode("ascii"))
        except ValueError:
            return False
    return False


def start_user_session(user):
    session.clear()
    session["user"] = {
        "id_user": user["id_user"],
        "nama": user["nama"],
        "email": user["email"],
        "role": user["role"],
    }


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user"):
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if session.get("user", {}).get("role") != "admin":
            abort(403)
        return view(*args, **kwargs)

    return wrapped


@app.context_processor
def template_helpers():
    def rupiah(value):
        amount = Decimal(str(value or 0))
        return "Rp " + f"{amount:,.0f}".replace(",", ".")

    def format_km(value):
        return f"{int(value or 0):,}".replace(",", ".")

    def image_url(path):
        if not path:
            path = "car-placeholder.svg"
        elif path.startswith("assets/"):
            path = path[len("assets/") :]
        if path.startswith(("http://", "https://")):
            return path
        return url_for("static", filename=path)

    return {
        "rupiah": rupiah,
        "format_km": format_km,
        "image_url": image_url,
        "current_year": date.today().year,
        "today": date.today().isoformat(),
    }


@app.get("/")
def home():
    cars = fetch_all(
        """SELECT m.*, mk.nama_merk FROM mobil m
           JOIN merk_mobil mk ON mk.id_merk=m.id_merk
           WHERE m.status='TERSEDIA' ORDER BY m.id_mobil DESC LIMIT 3"""
    )
    return render_template("home.html", page_title="Sewa Mobil dengan Mudah", cars=cars)


@app.get("/mobil")
def catalog():
    search = request.args.get("q", "").strip()
    sql = """SELECT m.*, mk.nama_merk FROM mobil m
             JOIN merk_mobil mk ON mk.id_merk=m.id_merk"""
    params = ()
    if search:
        sql += " WHERE m.tipe LIKE %s OR mk.nama_merk LIKE %s"
        params = (f"%{search}%", f"%{search}%")
    cars = fetch_all(sql + " ORDER BY m.status, m.id_mobil DESC", params)
    return render_template("catalog.html", page_title="Katalog Mobil", cars=cars, search=search)


@app.get("/mobil/<int:car_id>")
def car_detail(car_id):
    car = fetch_one(
        """SELECT m.*, mk.nama_merk, a.nama_asuransi FROM mobil m
           JOIN merk_mobil mk ON mk.id_merk=m.id_merk
           LEFT JOIN asuransi_mobil a ON a.id_asuransi=m.id_asuransi
           WHERE m.id_mobil=%s""",
        (car_id,),
    )
    if not car:
        abort(404)
    return render_template("detail.html", page_title=car["tipe"], car=car)


@app.route("/daftar", methods=["GET", "POST"])
def register():
    if session.get("user"):
        return redirect(url_for("home"))
    error = ""
    if request.method == "POST":
        name = request.form.get("nama", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        phone = request.form.get("telepon", "").strip()
        if not name or not email:
            error = "Nama dan email wajib diisi."
        elif len(password) < 8:
            error = "Password minimal 8 karakter."
        else:
            try:
                execute(
                    """INSERT INTO users(nama,email,password,telepon,role)
                       VALUES(%s,%s,%s,%s,'user')""",
                    (name, email, hash_password(password), phone),
                )
                flash("Pendaftaran berhasil. Silakan login.")
                return redirect(url_for("login"))
            except mysql.connector.IntegrityError:
                error = "Email sudah terdaftar."
    return render_template("register.html", page_title="Daftar", error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user"):
        endpoint = "admin_dashboard" if session["user"]["role"] == "admin" else "home"
        return redirect(url_for(endpoint))
    error = ""
    if request.method == "POST":
        user = fetch_one(
            "SELECT * FROM users WHERE email=%s AND aktif=1 LIMIT 1",
            (request.form.get("email", "").strip(),),
        )
        if user and verify_password(user["password"], request.form.get("password", "")):
            start_user_session(user)
            return redirect(
                url_for("admin_dashboard" if user["role"] == "admin" else "home")
            )
        error = "Email atau password salah, atau akun belum aktif."
    return render_template("login.html", page_title="Login", error=error)


@app.route("/akses-admin", methods=["GET", "POST"])
def admin_login():
    if session.get("user", {}).get("role") == "admin":
        return redirect(url_for("admin_dashboard"))
    error = ""
    if request.method == "POST":
        user = fetch_one(
            "SELECT * FROM users WHERE email=%s AND aktif=1 LIMIT 1",
            (request.form.get("email", "").strip(),),
        )
        if (
            user
            and user["role"] == "admin"
            and verify_password(user["password"], request.form.get("password", ""))
        ):
            start_user_session(user)
            return redirect(url_for("admin_dashboard"))
        error = "Email atau password admin tidak valid."
    return render_template("admin_login.html", page_title="Masuk Admin", error=error)


@app.get("/logout")
def logout():
    session.clear()
    flash("Kamu berhasil keluar.")
    return redirect(url_for("login"))


@app.route("/booking/<int:car_id>", methods=["GET", "POST"])
@login_required
def booking(car_id):
    car = fetch_one(
        "SELECT * FROM mobil WHERE id_mobil=%s AND status='TERSEDIA'", (car_id,)
    )
    if not car:
        abort(404, "Mobil tidak tersedia.")
    error = ""
    if request.method == "POST":
        try:
            start = date.fromisoformat(request.form.get("tgl_sewa", ""))
            end = date.fromisoformat(request.form.get("tgl_kembali", ""))
            if end <= start or start < date.today():
                raise ValueError
        except ValueError:
            error = "Tanggal sewa harus hari ini atau setelahnya, dan tanggal kembali harus setelah tanggal sewa."
            return render_template(
                "booking.html", page_title="Form Penyewaan", car=car, error=error
            )
        conn = get_db()
        try:
            conn.start_transaction()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT status FROM mobil WHERE id_mobil=%s FOR UPDATE", (car_id,)
            )
            locked_car = cursor.fetchone()
            if not locked_car or locked_car["status"] != "TERSEDIA":
                raise ValueError("Mobil baru saja dipesan orang lain.")
            identity = request.form.get("no_ktp", "").strip()
            cursor.execute("SELECT id_penyewa FROM penyewa WHERE no_ktp=%s", (identity,))
            tenant = cursor.fetchone()
            if tenant:
                tenant_id = tenant["id_penyewa"]
            else:
                cursor.execute(
                    """INSERT INTO penyewa(nama_lengkap,no_ktp,no_sim,no_telepon,alamat)
                       VALUES(%s,%s,%s,%s,%s)""",
                    (
                        session["user"]["nama"],
                        identity,
                        request.form.get("no_sim", "").strip(),
                        request.form.get("telepon", "").strip(),
                        request.form.get("alamat", "").strip(),
                    ),
                )
                tenant_id = cursor.lastrowid
            days = (end - start).days
            total = days * Decimal(str(car["tarif_harian"]))
            cursor.execute(
                """INSERT INTO transaksi_sewa
                   (id_penyewa,id_mobil,jenis_layanan,tgl_sewa,tgl_kembali_rencana,
                    total_biaya,status,id_user)
                   VALUES(%s,%s,'LEPAS_KUNCI',%s,%s,%s,'BERJALAN',%s)""",
                (
                    tenant_id,
                    car_id,
                    start,
                    end,
                    total,
                    session["user"]["id_user"],
                ),
            )
            cursor.execute(
                "UPDATE mobil SET status='DISEWA' WHERE id_mobil=%s", (car_id,)
            )
            conn.commit()
        except (ValueError, mysql.connector.Error) as exc:
            conn.rollback()
            error = str(exc) if isinstance(exc, ValueError) else "Gagal menyimpan pesanan. Periksa database."
        finally:
            conn.close()
        if not error:
            flash("Permintaan sewa berhasil dibuat. Silakan tunggu konfirmasi admin.")
            return redirect(url_for("history"))
    return render_template("booking.html", page_title="Form Penyewaan", car=car, error=error)


@app.get("/riwayat")
@login_required
def history():
    rows = fetch_all(
        """SELECT t.*,m.tipe,m.plat_nomor FROM transaksi_sewa t
           JOIN mobil m ON m.id_mobil=t.id_mobil WHERE t.id_user=%s
           ORDER BY t.id_transaksi DESC""",
        (session["user"]["id_user"],),
    )
    return render_template("history.html", page_title="Pesanan Saya", rows=rows)


@app.get("/admin")
@admin_required
def admin_dashboard():
    stats = [
        ("Total Mobil", fetch_one("SELECT COUNT(*) AS n FROM mobil")["n"], "🚘"),
        ("Mobil Tersedia", fetch_one("SELECT COUNT(*) AS n FROM mobil WHERE status='TERSEDIA'")["n"], "✓"),
        ("Transaksi Berjalan", fetch_one("SELECT COUNT(*) AS n FROM transaksi_sewa WHERE status='BERJALAN'")["n"], "↗"),
        ("Total Penyewa", fetch_one("SELECT COUNT(*) AS n FROM penyewa")["n"], "♙"),
    ]
    recent = fetch_all(
        """SELECT t.*,p.nama_lengkap,m.tipe FROM transaksi_sewa t
           JOIN penyewa p ON p.id_penyewa=t.id_penyewa
           JOIN mobil m ON m.id_mobil=t.id_mobil
           ORDER BY t.id_transaksi DESC LIMIT 8"""
    )
    return render_template("admin/dashboard.html", page_title="Dashboard Admin", stats=stats, recent=recent, admin_page=True)


@app.route("/admin/mobil", methods=["GET", "POST"])
@admin_required
def admin_cars():
    error = ""
    if request.args.get("hapus"):
        try:
            execute("DELETE FROM mobil WHERE id_mobil=%s", (request.args["hapus"],))
            flash("Data mobil dihapus.")
        except mysql.connector.Error:
            flash("Mobil tidak dapat dihapus karena sudah digunakan dalam transaksi.", "error")
        return redirect(url_for("admin_cars"))
    edit = fetch_one("SELECT * FROM mobil WHERE id_mobil=%s", (request.args.get("edit", 0),))
    if request.method == "POST":
        new_image = None
        upload = request.files.get("gambar_file")
        try:
            color = request.form.get("warna", "")
            if color not in CAR_COLORS:
                raise ValueError("Pilih warna mobil yang tersedia.")
            kilometers = parse_kilometers(request.form.get("km_terakhir", ""))
            if upload and upload.filename:
                new_image = save_car_image(upload)
            image_path = new_image or (edit.get("gambar") if edit else None)
            values = (
                request.form.get("plat_nomor", "").strip(),
                request.form.get("id_merk", type=int),
                request.form.get("id_asuransi") or None,
                request.form.get("tipe", "").strip(),
                request.form.get("tahun", type=int),
                request.form.get("tarif_harian", type=Decimal),
                kilometers,
                request.form.get("status", "TERSEDIA"),
                color,
                image_path,
            )
            car_id = request.form.get("id_mobil", type=int, default=0)
            if car_id:
                execute(
                    """UPDATE mobil SET plat_nomor=%s,id_merk=%s,id_asuransi=%s,
                       tipe=%s,tahun=%s,tarif_harian=%s,km_terakhir=%s,status=%s,
                       warna=%s,gambar=%s WHERE id_mobil=%s""",
                    values + (car_id,),
                )
            else:
                execute(
                    """INSERT INTO mobil(plat_nomor,id_merk,id_asuransi,tipe,tahun,
                       tarif_harian,km_terakhir,status,warna,gambar)
                       VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                    values,
                )
            flash("Data mobil berhasil disimpan.")
            return redirect(url_for("admin_cars"))
        except (InvalidCarImage, ValueError) as exc:
            error = str(exc)
        except (mysql.connector.Error, TypeError):
            error = "Gagal menyimpan. Pastikan plat nomor unik dan semua data valid."
        if new_image:
            uploaded_file = Path(app.static_folder) / new_image
            try:
                uploaded_file.unlink()
            except FileNotFoundError:
                pass
    brands = fetch_all("SELECT * FROM merk_mobil ORDER BY nama_merk")
    insurance = fetch_all("SELECT * FROM asuransi_mobil")
    cars = fetch_all(
        """SELECT m.*,mk.nama_merk FROM mobil m
           JOIN merk_mobil mk ON mk.id_merk=m.id_merk ORDER BY m.id_mobil DESC"""
    )
    return render_template("admin/cars.html", page_title="Kelola Mobil", admin_page=True, edit=edit, brands=brands, insurance=insurance, cars=cars, error=error, car_colors=CAR_COLORS)


@app.route("/admin/transaksi", methods=["GET", "POST"])
@admin_required
def admin_transactions():
    if request.method == "POST":
        status = request.form.get("status")
        transaction_id = request.form.get("id_transaksi", type=int)
        if status not in {"BERJALAN", "SELESAI"} or not transaction_id:
            abort(400)
        conn = get_db()
        try:
            conn.start_transaction()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE transaksi_sewa SET status=%s WHERE id_transaksi=%s",
                (status, transaction_id),
            )
            if cursor.rowcount:
                cursor.execute(
                    """UPDATE mobil SET status=%s WHERE id_mobil=
                       (SELECT id_mobil FROM transaksi_sewa WHERE id_transaksi=%s)""",
                    ("TERSEDIA" if status == "SELESAI" else "DISEWA", transaction_id),
                )
            conn.commit()
        except mysql.connector.Error:
            conn.rollback()
            raise
        finally:
            conn.close()
        flash("Status transaksi diperbarui.")
        return redirect(url_for("admin_transactions"))
    rows = fetch_all(
        """SELECT t.*,p.nama_lengkap,p.no_telepon,m.tipe,m.plat_nomor
           FROM transaksi_sewa t JOIN penyewa p ON p.id_penyewa=t.id_penyewa
           JOIN mobil m ON m.id_mobil=t.id_mobil ORDER BY t.id_transaksi DESC"""
    )
    return render_template("admin/transactions.html", page_title="Kelola Transaksi", admin_page=True, rows=rows)


@app.route("/admin/master", methods=["GET", "POST"])
@admin_required
def admin_master():
    error = ""
    if request.method == "POST":
        kind = request.form.get("jenis")
        name = request.form.get("nama", "").strip()
        try:
            if kind == "merk":
                execute("INSERT INTO merk_mobil(nama_merk) VALUES(%s)", (name,))
            elif kind == "hapus_merk":
                brand_id = request.form.get("id_merk", type=int)
                if not brand_id:
                    abort(400)
                brand = fetch_one(
                    """SELECT b.id_merk,
                              EXISTS(SELECT 1 FROM mobil m WHERE m.id_merk=b.id_merk)
                                  AS sedang_digunakan
                       FROM merk_mobil b WHERE b.id_merk=%s""",
                    (brand_id,),
                )
                if not brand:
                    flash("Merk mobil tidak ditemukan.", "error")
                    return redirect(url_for("admin_master"))
                if brand["sedang_digunakan"]:
                    flash(
                        "Merk tidak dapat dihapus karena masih digunakan oleh mobil.",
                        "error",
                    )
                    return redirect(url_for("admin_master"))
                execute("DELETE FROM merk_mobil WHERE id_merk=%s", (brand_id,))
                flash("Merk mobil berhasil dihapus.")
                return redirect(url_for("admin_master"))
            elif kind == "asuransi":
                execute(
                    """INSERT INTO asuransi_mobil
                       (nama_asuransi,jenis_asuransi,premi_per_hari,berlaku_sampai)
                       VALUES(%s,%s,%s,%s)""",
                    (
                        name,
                        request.form.get("tipe"),
                        request.form.get("tarif", type=Decimal),
                        request.form.get("tanggal") or None,
                    ),
                )
            elif kind == "supir":
                execute(
                    """INSERT INTO supir(nama,no_sim,no_telepon,tarif_harian)
                       VALUES(%s,%s,%s,%s)""",
                    (
                        name,
                        request.form.get("sim", "").strip(),
                        request.form.get("telepon", "").strip(),
                        request.form.get("tarif", type=Decimal),
                    ),
                )
            else:
                abort(400)
            flash("Data berhasil ditambahkan.")
            return redirect(url_for("admin_master"))
        except mysql.connector.IntegrityError:
            if kind == "hapus_merk":
                error = "Merk tidak dapat dihapus karena masih digunakan oleh mobil."
            else:
                error = "Gagal menambahkan data. Periksa isian atau data duplikat."
        except mysql.connector.Error:
            if kind == "hapus_merk":
                error = "Gagal menghapus merk. Periksa koneksi database."
            else:
                error = "Gagal menambahkan data. Periksa isian atau data duplikat."
    return render_template(
        "admin/master.html",
        page_title="Data Master",
        admin_page=True,
        brands=fetch_all("SELECT * FROM merk_mobil ORDER BY nama_merk"),
        insurance=fetch_all("SELECT * FROM asuransi_mobil"),
        drivers=fetch_all("SELECT * FROM supir"),
        error=error,
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "8080")),
        debug=os.getenv("FLASK_DEBUG", "0") == "1",
    )
