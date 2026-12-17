<?php
require_once 'includes/functions.php';
if(is_login()) redirect(is_admin()?'admin/index.php':'index.php');
$error='';
if($_SERVER['REQUEST_METHOD']==='POST'){
 $email=trim($_POST['email']??'');$password=$_POST['password']??'';
 $stmt=db()->prepare("SELECT * FROM users WHERE email=? AND aktif=1 LIMIT 1");$stmt->execute([$email]);$u=$stmt->fetch();
 if($u && password_verify($password,$u['password'])){
  session_regenerate_id(true);$_SESSION['user']=['id_user'=>$u['id_user'],'nama'=>$u['nama'],'email'=>$u['email'],'role'=>$u['role']];
  redirect($u['role']==='admin'?'admin/index.php':'index.php');
 } else $error='Email atau password salah, atau akun belum aktif.';
}
$pageTitle='Login';include 'includes/header.php'; ?>
<div class="auth-wrap"><form class="auth-card" method="post"><p class="eyebrow">WELCOME BACK</p><h1>Masuk akun</h1><p class="muted">Silakan login untuk melanjutkan ke RodaKita.</p><?php if($error): ?><div class="alert error"><?= e($error) ?></div><?php endif; ?><label>Email</label><input type="email" name="email" required autocomplete="email"><label>Password</label><input type="password" name="password" required autocomplete="current-password"><button class="btn btn-gold full">Masuk</button><p class="auth-foot">Belum punya akun? <a href="register.php">Daftar sekarang</a></p></form></div>
<?php include 'includes/footer.php'; ?>
