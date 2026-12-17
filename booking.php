<?php
require_once 'includes/functions.php';require_login();
$id=(int)($_GET['id']??0);$s=db()->prepare("SELECT * FROM mobil WHERE id_mobil=? AND status='TERSEDIA'");$s->execute([$id]);$car=$s->fetch();if(!$car)exit('Mobil tidak tersedia.');
$err='';
if($_SERVER['REQUEST_METHOD']==='POST'){
 $mulai=$_POST['tgl_sewa']??'';$akhir=$_POST['tgl_kembali']??'';
 if(!$mulai||!$akhir||$akhir<=$mulai)$err='Tanggal kembali harus setelah tanggal sewa.';
 else{
  $days=(new DateTime($mulai))->diff(new DateTime($akhir))->days;
  try{
   db()->beginTransaction();
   $lock=db()->prepare("SELECT status FROM mobil WHERE id_mobil=? FOR UPDATE");$lock->execute([$id]);
   if($lock->fetchColumn()!=='TERSEDIA')throw new Exception('Mobil baru saja dipesan orang lain.');
   $p=db()->prepare("SELECT * FROM penyewa WHERE no_ktp=?");$p->execute([trim($_POST['no_ktp'])]);$tenant=$p->fetch();
   if(!$tenant){$p=db()->prepare("INSERT INTO penyewa(nama_lengkap,no_ktp,no_sim,no_telepon,alamat) VALUES(?,?,?,?,?)");$p->execute([$_SESSION['user']['nama'],trim($_POST['no_ktp']),trim($_POST['no_sim']),trim($_POST['telepon']),trim($_POST['alamat'])]);$tenantId=(int)db()->lastInsertId();}
   else $tenantId=(int)$tenant['id_penyewa'];
   $total=$days*(float)$car['tarif_harian'];
   $t=db()->prepare("INSERT INTO transaksi_sewa(id_penyewa,id_mobil,jenis_layanan,tgl_sewa,tgl_kembali_rencana,total_biaya,status,id_user) VALUES(?,?,'LEPAS_KUNCI',?,?,?,'BERJALAN',?)");
   $t->execute([$tenantId,$id,$mulai,$akhir,$total,current_user_id()]);
   db()->prepare("UPDATE mobil SET status='DISEWA' WHERE id_mobil=?")->execute([$id]);
   db()->commit();flash('Permintaan sewa berhasil dibuat. Silakan tunggu konfirmasi admin.');redirect('riwayat.php');
  }catch(Throwable $e){if(db()->inTransaction())db()->rollBack();$err=$e instanceof PDOException?'Gagal menyimpan pesanan. Periksa database.':$e->getMessage();}
 }
}
$pageTitle='Form Penyewaan';include 'includes/header.php'; ?>
<div class="form-page"><div><p class="eyebrow">BOOK YOUR RIDE</p><h1>Form penyewaan</h1><p class="muted">Mobil: <b><?= e($car['tipe']) ?></b> — <?= rupiah($car['tarif_harian']) ?>/hari.</p></div><form class="panel form-grid" method="post"><?php if($err): ?><div class="alert error span-2"><?= e($err) ?></div><?php endif; ?><label>Tanggal mulai<input type="date" name="tgl_sewa" min="<?= date('Y-m-d') ?>" required></label><label>Tanggal kembali<input type="date" name="tgl_kembali" min="<?= date('Y-m-d',strtotime('+1 day')) ?>" required></label><label>Nomor KTP<input name="no_ktp" required></label><label>Nomor SIM A<input name="no_sim" required></label><label>Nomor telepon<input name="telepon" required></label><label class="span-2">Alamat<input name="alamat" required></label><p class="muted span-2">Jenis layanan pada formulir ini adalah lepas kunci. Total biaya dihitung berdasarkan jumlah hari × tarif harian.</p><button class="btn btn-gold span-2">Kirim permintaan sewa</button></form></div>
<?php include 'includes/footer.php'; ?>
