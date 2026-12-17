-- Jalankan satu kali setelah database_update.sql untuk menambahkan pilihan warna mobil.
ALTER TABLE mobil
  ADD COLUMN warna ENUM('Black Metallic','Silver Metallic','White Solid')
  NULL DEFAULT NULL AFTER tipe;
