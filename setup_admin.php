<?php
// Buka sekali melalui browser: http://localhost/rental-mobil-web/setup_admin.php
require_once 'includes/functions.php';
$email='admin@rodakita.local';$password='Admin12345';
$q=db()->prepare("SELECT id_user FROM users WHERE email=?");$q->execute([$email]);
if($q->fetch()) { echo "Akun admin sudah ada. Hapus file setup_admin.php setelah selesai."; exit; }
$q=db()->prepare("INSERT INTO users(nama,email,password,role) VALUES(?,?,?,'admin')");
$q->execute(['Administrator RodaKita',$email,password_hash($password,PASSWORD_DEFAULT)]);
echo "Admin berhasil dibuat.<br>Email: ".$email."<br>Password: ".$password."<br><b>Segera hapus file setup_admin.php setelah berhasil login.</b>";
