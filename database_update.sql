-- Jalankan setelah mengimpor db_sewamobil_lepaskunci (3).sql
USE db_sewamobil_lepaskunci;

-- Akun login untuk admin dan user.
CREATE TABLE IF NOT EXISTS users (
  id_user INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  nama VARCHAR(100) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  telepon VARCHAR(20) DEFAULT NULL,
  role ENUM('admin','user') NOT NULL DEFAULT 'user',
  aktif TINYINT(1) NOT NULL DEFAULT 1,
  dibuat_pada TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Menghubungkan akun yang login dengan transaksi yang dibuatnya.
ALTER TABLE transaksi_sewa
  ADD COLUMN id_user INT NULL,
  ADD INDEX idx_transaksi_user (id_user);

-- Kolom gambar untuk foto kendaraan. Isi dengan path lokal atau URL gambar.
ALTER TABLE mobil ADD COLUMN gambar VARCHAR(500) DEFAULT NULL;

-- Relasi akun dengan transaksi. ON DELETE SET NULL agar riwayat transaksi tetap tersimpan.
ALTER TABLE transaksi_sewa
  ADD CONSTRAINT fk_transaksi_user FOREIGN KEY (id_user)
  REFERENCES users(id_user) ON DELETE SET NULL;

-- Akun admin dibuat melalui setup_admin.php agar password di-hash secara aman.
