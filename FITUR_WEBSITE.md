# Panduan Fitur Website RodaKita Rental

Dokumen ini menjelaskan fitur yang tersedia pada website rental mobil RodaKita,
cara kerja umumnya, dan istilah teknis yang dipakai. Penjelasan ditujukan untuk
pembaca yang baru belajar membuat aplikasi web.

## 1. Gambaran umum

RodaKita adalah website untuk melihat mobil rental dan mengirim permintaan sewa.
Di sisi pengelola tersedia halaman admin untuk mengelola mobil, transaksi, serta
data pendukung.

Versi website yang aktif adalah aplikasi **Python Flask** pada `app.py`. Flask
adalah framework Python untuk menerima permintaan dari browser, menjalankan
logika aplikasi, mengambil atau menyimpan data, lalu mengirim halaman web.
Halaman dibuat dengan template HTML di folder `templates/`, sedangkan tampilan
diatur oleh `assets/style.css`. Data disimpan di MySQL.

File PHP seperti `index.php` dan `booking.php` adalah versi lama/referensi.
Untuk menjalankan versi yang didokumentasikan di sini, proyek menggunakan
`app.py`.

## 2. Jenis pengguna dan akses

### Pengunjung

Pengunjung belum perlu membuat akun untuk:

- Membuka halaman beranda.
- Melihat katalog dan mencari mobil berdasarkan merk atau tipe.
- Membuka halaman detail mobil.

Untuk mengajukan sewa, pengunjung harus masuk atau membuat akun terlebih dahulu.

### Pengguna

Pengguna yang sudah masuk dapat:

- Mengajukan sewa mobil yang tersedia dengan layanan lepas kunci.
- Melihat daftar transaksi yang dibuat menggunakan akunnya.
- Keluar dari akun.

### Admin

Admin memiliki halaman khusus untuk melihat ringkasan operasional, mengelola
mobil, memperbarui status transaksi, dan mengelola beberapa data pendukung.
Halaman masuk admin berada di `/akses-admin`. Tautannya sengaja tidak ditampilkan
pada navigasi publik, tetapi akses halaman admin tetap diperiksa berdasarkan
peran akun. Mengetahui alamat URL saja tidak memberikan hak akses admin.

## 3. Fitur untuk pengunjung dan pengguna

### Beranda

Beranda (`/`) menampilkan pengenalan layanan, ajakan membuka katalog, dan paling
banyak tiga mobil yang berstatus tersedia. Kartu mobil menampilkan merk, tahun,
warna, tipe, kilometer terakhir, dan tarif harian.

Jika belum ada mobil tersedia, halaman menampilkan informasi bahwa mobil belum
tersedia.

### Katalog dan pencarian mobil

Katalog (`/mobil`) menampilkan daftar mobil beserta informasi ringkas dan status
masing-masing. Kolom pencarian menerima kata kunci untuk mencocokkan **merk**
atau **tipe** mobil. Pencarian dilakukan ketika formulir dikirim; kata kunci
disimpan di parameter URL `q`, sehingga hasilnya dapat dimuat ulang atau
dibagikan.

### Detail mobil

Halaman detail (`/mobil/<id>`) memuat foto (jika ada), merk, tipe, tahun, warna,
nomor polisi, asuransi, kilometer terakhir, tarif per hari, dan status mobil.
Tombol sewa hanya muncul jika mobil berstatus tersedia. Jika tidak tersedia,
tombol sewa dinonaktifkan.

### Pendaftaran akun

Halaman daftar (`/daftar`) membuat akun pengguna baru. Nama dan email wajib diisi,
dan kata sandi minimal delapan karakter. Email yang sudah terdaftar ditolak.
Setelah pendaftaran berhasil, pengguna diarahkan untuk masuk.

Kata sandi disimpan sebagai **hash bcrypt**, bukan sebagai teks biasa. Hash adalah
bentuk hasil pengolahan satu arah yang dipakai untuk memeriksa kata sandi tanpa
menyimpan kata sandi aslinya.

### Masuk dan keluar

- Halaman masuk pengguna: `/login`.
- Halaman masuk admin: `/akses-admin`.
- Keluar akun: `/logout`.

Saat masuk, aplikasi memeriksa email, kata sandi, status akun aktif, dan peran
akun. Pengguna biasa yang mencoba masuk melalui halaman admin tidak memperoleh
akses admin. Informasi akun yang sedang masuk disimpan dalam **session**,
yaitu data sesi browser yang memungkinkan aplikasi mengenali pengguna pada
permintaan berikutnya.

### Formulir penyewaan

Formulir booking (`/booking/<id-mobil>`) hanya bisa digunakan oleh pengguna yang
sudah masuk dan hanya untuk mobil yang tersedia. Formulir meminta:

- Tanggal mulai sewa dan tanggal kembali.
- Nomor KTP dan SIM A.
- Nomor telepon dan alamat.

Validasi tanggal memastikan tanggal mulai bukan tanggal yang sudah lewat dan
tanggal kembali harus setelah tanggal mulai. Total biaya dihitung dengan rumus:

> Jumlah hari antara tanggal kembali dan tanggal mulai × tarif harian mobil

Contoh: tanggal mulai 1 Januari dan tanggal kembali 3 Januari menghasilkan
selisih dua hari. Formulir ini menerapkan layanan **lepas kunci**; pengguna tidak
memilih supir.

Saat pesanan disimpan, aplikasi menggunakan transaksi database dan mengunci
baris mobil sementara. Ini membantu mencegah dua orang menyewa mobil yang sama
secara bersamaan. Data penyewa dicari menggunakan nomor KTP; jika belum ada,
data penyewa baru dibuat. Setelah transaksi berhasil dibuat, status transaksi
menjadi `BERJALAN` dan status mobil berubah menjadi `DISEWA`.

### Riwayat pesanan

Halaman `/riwayat` hanya dapat dibuka setelah masuk. Halaman ini menampilkan
transaksi milik akun tersebut saja, termasuk mobil, nomor polisi, tanggal sewa,
tanggal kembali yang direncanakan, total biaya, dan status.

## 4. Fitur admin

Semua halaman admin dilindungi pemeriksaan peran. Pengguna biasa yang mengakses
halaman admin akan ditolak.

### Dashboard (`/admin`)

Dashboard menampilkan:

- Jumlah seluruh mobil.
- Jumlah mobil yang tersedia.
- Jumlah transaksi berstatus berjalan.
- Jumlah penyewa.
- Maksimal delapan transaksi terbaru.
- Tautan menuju pengelolaan mobil, transaksi, dan data master.

Angka ringkasan diambil langsung dari database saat halaman dibuka.

### Pengelolaan mobil (`/admin/mobil`)

Admin dapat melihat daftar mobil, menambah mobil baru, mengubah data mobil, dan
menghapus mobil. Data yang dikelola mencakup plat nomor, merk, asuransi (opsional),
tipe, warna, tahun, tarif harian, kilometer terakhir, status, dan foto.

Status yang tersedia untuk mobil adalah:

- `TERSEDIA`: dapat dipilih untuk booking.
- `DISEWA`: sedang terkait dengan penyewaan.
- `PERAWATAN`: tidak ditandai sebagai tersedia.

Ketentuan tambahan:

- Plat nomor harus unik menurut database.
- Kilometer dapat ditulis seperti `50000` atau `50.000`; nilai tidak valid
  ditolak, bukan diam-diam diubah menjadi nol.
- Warna dibatasi pada `Black Metallic`, `Silver Metallic`, dan `White Solid`.
- Foto menerima format JPG/JPEG, PNG, atau WEBP, maksimal 5 MB.
- Isi file foto diperiksa sebagai gambar, bukan hanya mengandalkan nama ekstensi.
- Nama file unggahan dibuat acak dan disimpan di `assets/uploads/cars/`.
- Saat mengedit mobil, foto lama tetap digunakan jika foto baru tidak dipilih.
- Mobil yang sudah digunakan dalam transaksi tidak dapat dihapus jika hubungan
  database menolaknya.

### Pengelolaan transaksi (`/admin/transaksi`)

Admin dapat melihat transaksi, nama dan telepon penyewa, mobil, tanggal sewa,
total biaya, dan status. Admin dapat mengubah status transaksi antara:

- `BERJALAN`
- `SELESAI`

Ketika status transaksi diubah, status mobil terkait ikut disesuaikan:
transaksi `SELESAI` membuat mobil kembali `TERSEDIA`; transaksi `BERJALAN`
membuat mobil berstatus `DISEWA`.

### Data pendukung (`/admin/master`)

Halaman ini mengelola data referensi yang dipakai pada sistem:

- **Merk mobil:** admin dapat menambah merk dan menghapus merk yang tidak sedang
  digunakan oleh mobil. Merk yang masih dipakai tidak dapat dihapus.
- **Asuransi:** admin dapat menambahkan nama, jenis (All Risk atau TLO), premi
  per hari, dan tanggal berlaku sampai.
- **Supir:** admin dapat menambahkan nama, nomor SIM, telepon, dan tarif harian.
  Daftar supir beserta statusnya juga ditampilkan.

Halaman data master saat ini menyediakan penambahan untuk asuransi dan supir;
formulirnya tidak menyediakan fitur edit atau hapus untuk kedua jenis data itu.
Data supir juga belum menjadi pilihan dalam formulir booking yang tersedia.

## 5. Data yang disimpan

Database utama bernama `db_sewamobil_lepaskunci`. Secara ringkas, tabel-tabel
pentingnya adalah:

| Tabel | Pengertian |
| --- | --- |
| `users` | Akun login, termasuk nama, email, hash kata sandi, peran, dan status aktif. |
| `mobil` | Informasi kendaraan, tarif, status, kilometer, warna, foto, dan hubungan ke merk/asuransi. |
| `merk_mobil` | Daftar nama merk kendaraan. |
| `asuransi_mobil` | Daftar jenis asuransi dan premi per hari. |
| `penyewa` | Data identitas penyewa yang diminta saat booking. |
| `transaksi_sewa` | Mobil, penyewa, tanggal, jenis layanan, total biaya, status, dan akun pembuat transaksi. |
| `supir` | Data supir, tarif, dan status supir. |
| `pengembalian` | Kolom data pengembalian aktual seperti tanggal, kilometer akhir, dan kondisi kendaraan. |
| `denda_telat` | Kolom data keterlambatan dan pembayaran denda. |
| `perawatan_rutin` | Kolom riwayat servis, biaya perawatan, kilometer servis, dan jadwal berikutnya. |

Tabel `pengembalian`, `denda_telat`, dan `perawatan_rutin` tersedia dalam skema
database, tetapi versi halaman Flask saat ini belum menyediakan alur admin untuk
mencatat pengembalian, menghitung/membayar denda, atau mengelola jadwal
perawatan. Keberadaan tabel saja tidak berarti fiturnya sudah tersedia di
website.

## 6. Alur kerja singkat

1. Admin menyiapkan merk dan data mobil melalui halaman admin.
2. Pengunjung melihat mobil di beranda atau katalog, kemudian membuka detail.
3. Pengunjung mendaftar dan masuk sebagai pengguna.
4. Pengguna memilih mobil tersedia, mengisi formulir, lalu mengirim booking.
5. Aplikasi menyimpan penyewa/transaksi dan menandai mobil sedang disewa.
6. Pengguna memeriksa pesanan melalui halaman riwayat.
7. Admin melihat transaksi dan memperbarui statusnya. Saat transaksi ditandai
   selesai, mobil dikembalikan ke status tersedia.

## 7. Istilah dasar untuk developer pemula

- **Route / endpoint:** alamat URL dan fungsi yang menentukan apa yang dilakukan
  aplikasi. Contoh: `/mobil` menampilkan katalog.
- **Template:** berkas HTML dengan bagian dinamis, misalnya daftar mobil dari
  database.
- **Database:** tempat menyimpan data agar tetap ada setelah halaman ditutup atau
  aplikasi dimulai ulang.
- **Tabel:** kumpulan data sejenis di database, seperti daftar mobil.
- **Query:** perintah untuk membaca atau mengubah data database.
- **Validasi:** pemeriksaan masukan sebelum data diproses atau disimpan.
- **Autentikasi:** proses memastikan identitas pengguna, biasanya lewat email
  dan kata sandi.
- **Otorisasi:** pemeriksaan apakah pengguna memiliki izin untuk melakukan aksi,
  misalnya hanya admin yang boleh mengelola mobil.
- **CRUD:** singkatan Create, Read, Update, Delete—menambah, membaca, mengubah,
  dan menghapus data.
- **Foreign key / kunci asing:** hubungan antar tabel, misalnya transaksi
  menunjuk pada mobil dan penyewa.
- **Transaksi database:** sekelompok perubahan yang disimpan bersama-sama atau
  dibatalkan bersama jika terjadi kegagalan.

## 8. Batasan yang perlu diketahui

- Penyewaan dari formulir yang tersedia hanya **lepas kunci**.
- Belum ada pembayaran online atau pencatatan pembayaran pada alur booking.
- Booking langsung disimpan dengan status `BERJALAN`; belum ada status
  `MENUNGGU` atau alur persetujuan terpisah sebelum booking dianggap berjalan.
- Belum ada halaman pengguna untuk membatalkan pesanan atau mengubah tanggal.
- Belum ada alur halaman untuk mencatat pengembalian, denda, dan perawatan,
  meskipun tabel database terkait sudah tersedia.
- Pengelolaan admin untuk data merk, asuransi, dan supir tidak sama: merk dapat
  ditambah/dihapus dengan batasan pemakaian, sementara asuransi dan supir hanya
  dapat ditambahkan dari halaman saat ini.

## 9. Alamat halaman utama

| Halaman | URL |
| --- | --- |
| Beranda | `/` |
| Katalog mobil | `/mobil` |
| Detail mobil | `/mobil/<id-mobil>` |
| Daftar akun | `/daftar` |
| Login pengguna | `/login` |
| Login admin | `/akses-admin` |
| Formulir booking | `/booking/<id-mobil>` |
| Riwayat pesanan | `/riwayat` |
| Dashboard admin | `/admin` |
| Kelola mobil | `/admin/mobil` |
| Kelola transaksi | `/admin/transaksi` |
| Data master | `/admin/master` |
| Keluar | `/logout` |
