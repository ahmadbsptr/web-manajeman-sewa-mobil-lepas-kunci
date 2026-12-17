<?php
require_once 'includes/functions.php';if(is_login())redirect('index.php');$error='';
if($_SERVER['REQUEST_METHOD']==='POST'){
 $nama=trim($_POST['nama']??'');$email=trim($_POST['email']??'');$pass=$_POST['password']??'';$phone=trim($_POST['telepon']??'');
 if(strlen($pass)<8)$error='Password minimal 8 karakter.';
 else {
  try{$stmt=db()->prepare("INSERT INTO users(nama,email,password,telepon,role) VALUES(?,?,?,?, 'user')");$stmt->execute([$nama,$email,password_hash($pass,PASSWORD_DEFAULT),$phone]);flash('Pendaftaran berhasil. Silakan login.');redirect('login.php');}
  catch(PDOException $e){$error=$e->getCode()==='23000'?'Email sudah terdaftar.':'Pendaftaran gagal. Periksa kembali data.';}
 }
}
$pageTitle='Daftar';include 'includes/header.php'; ?>
<div class="auth-wrap"><form class="auth-card" method="post"><p class="eyebrow">JOIN RODAKITA</p><h1>Buat akun baru</h1><p class="muted">Daftar dahulu sebelum melakukan penyewaan.</p><?php if($error): ?><div class="alert error"><?= e($error) ?></div><?php endif; ?><label>Nama lengkap</label><input name="nama" required value="<?= e($_POST['nama']??'') ?>"><label>Email</label><input type="email" name="email" required value="<?= e($_POST['email']??'') ?>"><label>Nomor telepon</label><input name="telepon"><label>Password (minimal 8 karakter)</label><input type="password" name="password" minlength="8" required><button class="btn btn-gold full">Daftar</button><p class="auth-foot">Sudah punya akun? <a href="login.php">Masuk</a></p></form></div>
<?php include 'includes/footer.php'; ?>
