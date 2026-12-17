<?php
require_once 'includes/functions.php';
$pageTitle='Sewa Mobil dengan Mudah';
$cars=db()->query("SELECT m.*, mk.nama_merk FROM mobil m JOIN merk_mobil mk ON mk.id_merk=m.id_merk WHERE m.status='TERSEDIA' ORDER BY m.id_mobil DESC LIMIT 3")->fetchAll();
include 'includes/header.php';
?>
<section class="hero">
 <div class="hero-copy"><p class="eyebrow">DRIVE YOUR WAY</p><h1>Perjalanan hebat<br><em>dimulai di sini.</em></h1>
 <p class="hero-text">Temukan mobil yang nyaman, harga transparan, dan proses sewa yang sederhana. Pilih perjalananmu, kami siapkan kendaraannya.</p>
 <a class="btn btn-gold" href="mobil.php">Jelajahi Mobil <span>↗</span></a>
 <div class="hero-note"><span class="dot"></span> Pilihan kendaraan untuk setiap perjalanan</div></div>
 <div class="hero-photo"><div class="photo-caption"><small>RODAKITA COLLECTION</small><strong>Ready for the road.</strong></div></div>
</section>
<section class="section-head"><div><p class="eyebrow">PILIHAN KAMI</p><h2>Mobil pilihan untukmu</h2><p class="muted">Lihat beberapa kendaraan yang siap menemani perjalanan.</p></div><a class="text-link" href="mobil.php">Lihat semua mobil ↗</a></section>
<div class="car-grid">
<?php foreach($cars as $car): ?>
 <article class="car-card"><div class="car-image" style="background-image:url('<?= e($car['gambar'] ?: 'assets/car-placeholder.svg') ?>')"><span class="status">Tersedia</span></div>
 <div class="car-info"><p class="eyebrow"><?= e($car['nama_merk']) ?> · <?= e($car['tahun']) ?></p><h3><?= e($car['tipe']) ?></h3><div class="car-bottom"><strong><?= rupiah($car['tarif_harian']) ?><small> / hari</small></strong><a class="btn btn-dark small" href="detail.php?id=<?= (int)$car['id_mobil'] ?>">Detail</a></div></div></article>
<?php endforeach; ?>
<?php if(!$cars): ?><p>Belum ada mobil tersedia. Silakan cek kembali nanti.</p><?php endif; ?>
</div>
<section class="feature-strip"><div><b>01</b><h3>Pilih kendaraan</h3><p>Sesuaikan mobil dengan kebutuhan perjalananmu.</p></div><div><b>02</b><h3>Ajukan penyewaan</h3><p>Isi tanggal sewa dan data diri dengan mudah.</p></div><div><b>03</b><h3>Siap berangkat</h3><p>Admin akan mengonfirmasi pesananmu.</p></div></section>
<?php include 'includes/footer.php'; ?>
