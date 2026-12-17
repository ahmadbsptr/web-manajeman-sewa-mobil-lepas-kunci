<?php
require_once 'includes/functions.php'; $pageTitle='Katalog Mobil';
$sql="SELECT m.*,mk.nama_merk FROM mobil m JOIN merk_mobil mk ON mk.id_merk=m.id_merk";
$params=[]; $where=[];
if(!empty($_GET['q'])) { $where[]="(m.tipe LIKE ? OR mk.nama_merk LIKE ?)"; $params[]='%'.$_GET['q'].'%'; $params[]='%'.$_GET['q'].'%'; }
if($where) $sql.=' WHERE '.implode(' AND ',$where);
$sql.=' ORDER BY m.status, m.id_mobil DESC';
$stmt=db()->prepare($sql);$stmt->execute($params);$cars=$stmt->fetchAll();
include 'includes/header.php'; ?>
<div class="page-heading"><p class="eyebrow">OUR FLEET</p><h1>Temukan mobilmu.</h1><p class="muted">Pilih kendaraan yang paling cocok untuk perjalananmu.</p></div>
<form class="searchbar" method="get"><input name="q" placeholder="Cari merk atau tipe mobil..." value="<?= e($_GET['q']??'') ?>"><button class="btn btn-dark">Cari</button></form>
<div class="car-grid">
<?php foreach($cars as $car): ?><article class="car-card"><div class="car-image" style="background-image:url('<?= e($car['gambar'] ?: 'assets/car-placeholder.svg') ?>')"><span class="status <?= $car['status']!=='TERSEDIA'?'busy':'' ?>"><?= e($car['status']) ?></span></div><div class="car-info"><p class="eyebrow"><?= e($car['nama_merk']) ?> · <?= e($car['tahun']) ?></p><h3><?= e($car['tipe']) ?></h3><div class="car-bottom"><strong><?= rupiah($car['tarif_harian']) ?><small> / hari</small></strong><a class="btn btn-dark small" href="detail.php?id=<?= (int)$car['id_mobil'] ?>">Lihat</a></div></div></article><?php endforeach; ?>
<?php if(!$cars): ?><p>Mobil tidak ditemukan.</p><?php endif; ?>
</div>
<?php include 'includes/footer.php'; ?>
