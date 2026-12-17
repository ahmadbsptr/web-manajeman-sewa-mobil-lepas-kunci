<?php
require_once 'includes/functions.php';
$id=(int)($_GET['id']??0);
$stmt=db()->prepare("SELECT m.*,mk.nama_merk,a.nama_asuransi FROM mobil m JOIN merk_mobil mk ON mk.id_merk=m.id_merk LEFT JOIN asuransi_mobil a ON a.id_asuransi=m.id_asuransi WHERE m.id_mobil=?");
$stmt->execute([$id]);$car=$stmt->fetch(); if(!$car){http_response_code(404);exit('Mobil tidak ditemukan');}
$pageTitle=$car['tipe']; include 'includes/header.php';
?>
<div class="detail-layout"><div class="detail-photo" style="background-image:url('<?= e($car['gambar'] ?: 'assets/car-placeholder.svg') ?>')"></div><div class="detail-copy"><p class="eyebrow"><?= e($car['nama_merk']) ?> · <?= e($car['tahun']) ?></p><h1><?= e($car['tipe']) ?></h1><h2 class="price"><?= rupiah($car['tarif_harian']) ?> <small>/ hari</small></h2><p class="muted">Kendaraan dengan nomor polisi <?= e($car['plat_nomor']) ?>. Status saat ini: <b><?= e($car['status']) ?></b>.</p><ul class="spec-list"><li><span>Merk</span><b><?= e($car['nama_merk']) ?></b></li><li><span>Tahun</span><b><?= e($car['tahun']) ?></b></li><li><span>Asuransi</span><b><?= e($car['nama_asuransi']??'Tidak dicantumkan') ?></b></li><li><span>Kilometer terakhir</span><b><?= number_format((int)$car['km_terakhir'],0,',','.') ?> km</b></li></ul>
<?php if($car['status']==='TERSEDIA'): ?><a class="btn btn-gold full" href="booking.php?id=<?= $id ?>">Sewa mobil ini</a><?php else: ?><button class="btn btn-outline full" disabled>Belum tersedia</button><?php endif; ?></div></div>
<?php include 'includes/footer.php'; ?>
