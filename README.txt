RODAKITA RENTAL - FLASK + MYSQL
================================

Projek web rental ini sudah memiliki versi Python/Flask dan menggunakan database
MySQL yang sama. Tabel yang diperlukan adalah users dan kolom gambar pada mobil,
serta kolom id_user pada transaksi_sewa.

MENJALANKAN DI WINDOWS
1. Pastikan MySQL aktif dan database db_sewamobil_lepaskunci tersedia.
2. Buka PowerShell pada folder rental-mobil-web.
3. Buat virtual environment dan pasang dependensi:
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
4. Salin .env.example menjadi .env, lalu sesuaikan DB_HOST, DB_PORT, DB_NAME,
   DB_USER, DB_PASSWORD, serta ganti SECRET_KEY dengan nilai acak yang panjang.
   Pengaturan awal cocok untuk MySQL lokal dengan user root tanpa password.
5. Jalankan aplikasi:
   python app.py
6. Buka http://127.0.0.1:8080
7. Login admin melalui http://127.0.0.1:8080/akses-admin. Tautan admin tidak
   ditampilkan di navigasi website; akses tetap dilindungi role administrator.

PERSIAPAN DATABASE BARU
- Buat database MySQL bernama db_sewamobil_lepaskunci.
- Import database_asli.sql ke database tersebut.
- Jalankan database_update.sql satu kali untuk menambahkan tabel/kolom login.
- Jalankan database_color_update.sql satu kali untuk menambahkan kolom warna mobil.
- Jangan mengimpor ulang file SQL pada database yang sudah berisi data.

AKUN ADMIN
Jalankan python setup_admin.py setelah konfigurasi database. Akun awal:
Email: admin@rodakita.local
Password: Admin12345
Untuk mengganti kredensial admin baru, atur ADMIN_EMAIL dan ADMIN_PASSWORD
sebagai environment variable sebelum menjalankan setup_admin.py.

FITUR
- Login dan pendaftaran akun.
- Katalog, detail mobil, booking lepas kunci, dan riwayat pesanan.
- Dashboard admin, CRUD mobil, pengelolaan transaksi, dan data master.
- Foto mobil dapat diunggah dari form admin (JPG, PNG, WEBP; maksimal 5 MB).
- Warna mobil dapat dipilih dari Black Metallic, Silver Metallic, atau White Solid.
- Koneksi database memakai mysql-connector-python; kredensial dibaca dari .env.

File PHP lama tetap disimpan sebagai referensi. Jalankan app.py untuk menggunakan
versi Python, bukan server PHP.
