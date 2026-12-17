<?php
require_once 'includes/functions.php';$_SESSION=[];session_regenerate_id(true);flash('Kamu berhasil keluar.');redirect('login.php');
