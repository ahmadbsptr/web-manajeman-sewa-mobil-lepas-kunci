-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Dec 05, 2026 at 09:06 AM
-- Server version: 8.4.3
-- PHP Version: 8.3.33

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_sewamobil_lepaskunci`
--

-- --------------------------------------------------------

--
-- Table structure for table `asuransi_mobil`
--

CREATE TABLE `asuransi_mobil` (
  `id_asuransi` int NOT NULL,
  `nama_asuransi` varchar(100) NOT NULL,
  `jenis_asuransi` varchar(30) NOT NULL DEFAULT 'All Risk',
  `premi_per_hari` decimal(12,2) NOT NULL DEFAULT '0.00',
  `berlaku_sampai` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `asuransi_mobil`
--

INSERT INTO `asuransi_mobil` (`id_asuransi`, `nama_asuransi`, `jenis_asuransi`, `premi_per_hari`, `berlaku_sampai`) VALUES
(1, 'Asuransi Sejahtera', 'All Risk', 50000.00, '2027-06-30'),
(2, 'Asuransi Nusantara', 'TLO', 25000.00, '2027-03-31');

-- --------------------------------------------------------

--
-- Table structure for table `denda_telat`
--

CREATE TABLE `denda_telat` (
  `id_denda` int NOT NULL,
  `id_pengembalian` int NOT NULL,
  `hari_telat` int NOT NULL,
  `tarif_denda` decimal(12,2) NOT NULL,
  `total_denda` decimal(14,2) NOT NULL,
  `status_bayar` enum('BELUM','LUNAS') NOT NULL DEFAULT 'BELUM'
) ;

--
-- Dumping data for table `denda_telat`
--

INSERT INTO `denda_telat` (`id_denda`, `id_pengembalian`, `hari_telat`, `tarif_denda`, `total_denda`, `status_bayar`) VALUES
(1, 2, 2, 900000.00, 1800000.00, 'BELUM');

-- --------------------------------------------------------

--
-- Table structure for table `merk_mobil`
--

CREATE TABLE `merk_mobil` (
  `id_merk` int NOT NULL,
  `nama_merk` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `merk_mobil`
--

INSERT INTO `merk_mobil` (`id_merk`, `nama_merk`) VALUES
(3, 'Daihatsu'),
(2, 'Honda'),
(4, 'Suzuki'),
(1, 'Toyota');

-- --------------------------------------------------------

--
-- Table structure for table `mobil`
--

CREATE TABLE `mobil` (
  `id_mobil` int NOT NULL,
  `plat_nomor` varchar(15) NOT NULL,
  `id_merk` int NOT NULL,
  `id_asuransi` int DEFAULT NULL,
  `tipe` varchar(50) DEFAULT NULL,
  `tahun` year DEFAULT NULL,
  `tarif_harian` decimal(12,2) NOT NULL,
  `km_terakhir` int NOT NULL DEFAULT '0',
  `status` enum('TERSEDIA','DISEWA','PERAWATAN') NOT NULL DEFAULT 'TERSEDIA'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `mobil`
--

INSERT INTO `mobil` (`id_mobil`, `plat_nomor`, `id_merk`, `id_asuransi`, `tipe`, `tahun`, `tarif_harian`, `km_terakhir`, `status`) VALUES
(1, 'B 1234 ABC', 1, 2, 'Avanza (MPV)', '2022', 350000.00, 25400, 'TERSEDIA'),
(2, 'B 5678 DEF', 1, 1, 'Innova (MPV)', '2023', 600000.00, 18200, 'TERSEDIA'),
(3, 'D 9012 GHI', 2, 2, 'Brio (Hatchback)', '2022', 250000.00, 31050, 'DISEWA'),
(4, 'F 3456 JKL', 3, 2, 'Xenia (MPV)', '2021', 320000.00, 42800, 'TERSEDIA');

-- --------------------------------------------------------

--
-- Table structure for table `pengembalian`
--

CREATE TABLE `pengembalian` (
  `id_pengembalian` int NOT NULL,
  `id_transaksi` int NOT NULL,
  `tgl_kembali_aktual` date NOT NULL,
  `kilometer_akhir` int DEFAULT NULL,
  `kondisi` varchar(100) DEFAULT 'Baik'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `pengembalian`
--

INSERT INTO `pengembalian` (`id_pengembalian`, `id_transaksi`, `tgl_kembali_aktual`, `kilometer_akhir`, `kondisi`) VALUES
(1, 1, '2026-11-04', 25400, 'Baik'),
(2, 2, '2026-11-09', 18200, 'Baik, ada goresan kecil di bumper');

-- --------------------------------------------------------

--
-- Table structure for table `penyewa`
--

CREATE TABLE `penyewa` (
  `id_penyewa` int NOT NULL,
  `nama_lengkap` varchar(100) NOT NULL,
  `no_ktp` varchar(20) NOT NULL,
  `no_sim` varchar(20) DEFAULT NULL,
  `no_telepon` varchar(20) DEFAULT NULL,
  `alamat` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `penyewa`
--

INSERT INTO `penyewa` (`id_penyewa`, `nama_lengkap`, `no_ktp`, `no_sim`, `no_telepon`, `alamat`) VALUES
(1, 'Galang Ramadhan', '3201010101900001', 'SIM-A-0001', '081234567890', 'Jl. Merdeka No. 10, Surakarta'),
(2, 'Cantika Aurel', '3201010202920002', 'SIM-A-0002', '081298765432', 'Jl. Colombo No. 25, Yogyakarta'),
(3, 'Muhammad Gibran', '3201010303950003', 'SIM-A-0003', '085611223344', 'Jl. Sudirman No. 5, Surabaya');

-- --------------------------------------------------------

--
-- Table structure for table `perawatan_rutin`
--

CREATE TABLE `perawatan_rutin` (
  `id_perawatan` int NOT NULL,
  `id_mobil` int NOT NULL,
  `tgl_perawatan` date NOT NULL,
  `jenis_perawatan` varchar(100) NOT NULL,
  `biaya_perawatan` decimal(12,2) NOT NULL DEFAULT '0.00',
  `km_saat_servis` int DEFAULT NULL,
  `jadwal_berikutnya` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `perawatan_rutin`
--

INSERT INTO `perawatan_rutin` (`id_perawatan`, `id_mobil`, `tgl_perawatan`, `jenis_perawatan`, `biaya_perawatan`, `km_saat_servis`, `jadwal_berikutnya`) VALUES
(1, 1, '2026-10-20', 'Ganti oli & filter', 450000.00, 25000, '2027-01-20'),
(2, 2, '2026-10-25', 'Servis berkala 20.000 km', 1200000.00, 18000, '2027-02-25'),
(3, 4, '2026-09-15', 'Ganti kampas rem', 600000.00, 42000, '2026-12-15');

-- --------------------------------------------------------

--
-- Table structure for table `supir`
--

CREATE TABLE `supir` (
  `id_supir` int NOT NULL,
  `nama` varchar(100) NOT NULL,
  `no_sim` varchar(20) NOT NULL,
  `no_telepon` varchar(20) DEFAULT NULL,
  `tarif_harian` decimal(12,2) NOT NULL DEFAULT '0.00',
  `status` enum('TERSEDIA','BERTUGAS') NOT NULL DEFAULT 'TERSEDIA'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `supir`
--

INSERT INTO `supir` (`id_supir`, `nama`, `no_sim`, `no_telepon`, `tarif_harian`, `status`) VALUES
(1, 'Hendra Prasetyo', 'SIM-B-1001', '081300001111', 200000.00, 'TERSEDIA'),
(2, 'Maulana Saputra', 'SIM-B-1002', '081300002222', 200000.00, 'TERSEDIA');

-- --------------------------------------------------------

--
-- Table structure for table `transaksi_sewa`
--

CREATE TABLE `transaksi_sewa` (
  `id_transaksi` int NOT NULL,
  `id_penyewa` int NOT NULL,
  `id_mobil` int NOT NULL,
  `id_supir` int DEFAULT NULL,
  `jenis_layanan` enum('LEPAS_KUNCI','DENGAN_SUPIR') NOT NULL,
  `tgl_sewa` date NOT NULL,
  `tgl_kembali_rencana` date NOT NULL,
  `total_biaya` decimal(14,2) NOT NULL,
  `status` enum('BERJALAN','SELESAI') NOT NULL DEFAULT 'BERJALAN'
) ;

--
-- Dumping data for table `transaksi_sewa`
--

INSERT INTO `transaksi_sewa` (`id_transaksi`, `id_penyewa`, `id_mobil`, `id_supir`, `jenis_layanan`, `tgl_sewa`, `tgl_kembali_rencana`, `total_biaya`, `status`) VALUES
(1, 1, 1, NULL, 'LEPAS_KUNCI', '2026-11-01', '2026-11-04', 1125000.00, 'SELESAI'),
(2, 2, 2, 1, 'DENGAN_SUPIR', '2026-11-05', '2026-11-07', 1700000.00, 'SELESAI'),
(3, 3, 3, NULL, 'LEPAS_KUNCI', '2026-11-12', '2026-11-15', 825000.00, 'BERJALAN');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `asuransi_mobil`
--
ALTER TABLE `asuransi_mobil`
  ADD PRIMARY KEY (`id_asuransi`);

--
-- Indexes for table `denda_telat`
--
ALTER TABLE `denda_telat`
  ADD PRIMARY KEY (`id_denda`),
  ADD UNIQUE KEY `id_pengembalian` (`id_pengembalian`);

--
-- Indexes for table `merk_mobil`
--
ALTER TABLE `merk_mobil`
  ADD PRIMARY KEY (`id_merk`),
  ADD UNIQUE KEY `nama_merk` (`nama_merk`);

--
-- Indexes for table `mobil`
--
ALTER TABLE `mobil`
  ADD PRIMARY KEY (`id_mobil`),
  ADD UNIQUE KEY `plat_nomor` (`plat_nomor`),
  ADD KEY `id_merk` (`id_merk`),
  ADD KEY `id_asuransi` (`id_asuransi`);

--
-- Indexes for table `pengembalian`
--
ALTER TABLE `pengembalian`
  ADD PRIMARY KEY (`id_pengembalian`),
  ADD UNIQUE KEY `id_transaksi` (`id_transaksi`);

--
-- Indexes for table `penyewa`
--
ALTER TABLE `penyewa`
  ADD PRIMARY KEY (`id_penyewa`),
  ADD UNIQUE KEY `no_ktp` (`no_ktp`);

--
-- Indexes for table `perawatan_rutin`
--
ALTER TABLE `perawatan_rutin`
  ADD PRIMARY KEY (`id_perawatan`),
  ADD KEY `id_mobil` (`id_mobil`);

--
-- Indexes for table `supir`
--
ALTER TABLE `supir`
  ADD PRIMARY KEY (`id_supir`);

--
-- Indexes for table `transaksi_sewa`
--
ALTER TABLE `transaksi_sewa`
  ADD PRIMARY KEY (`id_transaksi`),
  ADD KEY `id_penyewa` (`id_penyewa`),
  ADD KEY `id_mobil` (`id_mobil`),
  ADD KEY `id_supir` (`id_supir`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `asuransi_mobil`
--
ALTER TABLE `asuransi_mobil`
  MODIFY `id_asuransi` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `denda_telat`
--
ALTER TABLE `denda_telat`
  MODIFY `id_denda` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `merk_mobil`
--
ALTER TABLE `merk_mobil`
  MODIFY `id_merk` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `mobil`
--
ALTER TABLE `mobil`
  MODIFY `id_mobil` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `pengembalian`
--
ALTER TABLE `pengembalian`
  MODIFY `id_pengembalian` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `penyewa`
--
ALTER TABLE `penyewa`
  MODIFY `id_penyewa` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `perawatan_rutin`
--
ALTER TABLE `perawatan_rutin`
  MODIFY `id_perawatan` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `supir`
--
ALTER TABLE `supir`
  MODIFY `id_supir` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `transaksi_sewa`
--
ALTER TABLE `transaksi_sewa`
  MODIFY `id_transaksi` int NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `denda_telat`
--
ALTER TABLE `denda_telat`
  ADD CONSTRAINT `denda_telat_ibfk_1` FOREIGN KEY (`id_pengembalian`) REFERENCES `pengembalian` (`id_pengembalian`);

--
-- Constraints for table `mobil`
--
ALTER TABLE `mobil`
  ADD CONSTRAINT `mobil_ibfk_1` FOREIGN KEY (`id_merk`) REFERENCES `merk_mobil` (`id_merk`),
  ADD CONSTRAINT `mobil_ibfk_2` FOREIGN KEY (`id_asuransi`) REFERENCES `asuransi_mobil` (`id_asuransi`) ON DELETE SET NULL;

--
-- Constraints for table `pengembalian`
--
ALTER TABLE `pengembalian`
  ADD CONSTRAINT `pengembalian_ibfk_1` FOREIGN KEY (`id_transaksi`) REFERENCES `transaksi_sewa` (`id_transaksi`);

--
-- Constraints for table `perawatan_rutin`
--
ALTER TABLE `perawatan_rutin`
  ADD CONSTRAINT `perawatan_rutin_ibfk_1` FOREIGN KEY (`id_mobil`) REFERENCES `mobil` (`id_mobil`);

--
-- Constraints for table `transaksi_sewa`
--
ALTER TABLE `transaksi_sewa`
  ADD CONSTRAINT `transaksi_sewa_ibfk_1` FOREIGN KEY (`id_penyewa`) REFERENCES `penyewa` (`id_penyewa`),
  ADD CONSTRAINT `transaksi_sewa_ibfk_2` FOREIGN KEY (`id_mobil`) REFERENCES `mobil` (`id_mobil`),
  ADD CONSTRAINT `transaksi_sewa_ibfk_3` FOREIGN KEY (`id_supir`) REFERENCES `supir` (`id_supir`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
