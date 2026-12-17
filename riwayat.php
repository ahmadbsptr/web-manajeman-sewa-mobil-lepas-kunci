<?php
require_once 'includes/functions.php';require_login();
$s=db()->prepare("SELECT t.*,m.tipe,m.plat_nomor FROM transaksi_sewa t JOIN mobil m ON m.id_mobil=t.id_mobil WHERE t.id_user=? ORDER BY t.id_transaksi DESC");$s->execute([current_user_id()]);$rows=$s->fetchAll();
$pageTitle='Pesanan Saya';include 'includes/header.php'; ?>
<div class="page-heading"><p class="eyebrow">YOUR BOOKINGS</p><h1>Pesanan saya</h1><p class="muted">Daftar transaksi penyewaan yang dibuat melalui akun ini.</p></div>
<div class="panel table-wrap"><table><thead><tr><th>Mobil</th><th>Tanggal sewa</th><th>Kembali</th><th>Total</th><th>Status</th></tr></thead><tbody><?php foreach($rows as $r): ?><tr><td><?= e($r['tipe']) ?><small class="table-sub"><?= e($r['plat_nomor']) ?></small></td><td><?= e($r['tgl_sewa']) ?></td><td><?= e($r['tgl_kembali_rencana']) ?></td><td><?= rupiah($r['total_biaya']) ?></td><td><span class="pill"><?= e($r['status']) ?></span></td></tr><?php endforeach; ?><?php if(!$rows): ?><tr><td colspan="5">Belum ada pesanan.</td></tr><?php endif; ?></tbody></table></div>
<?php include 'includes/footer.php'; ?>
