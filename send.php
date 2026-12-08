<?php
// Emails website form submissions to the office. Nothing is stored on the server.
$to='info@familydentistryofbuckeye.com';
$fields=['name','phone','email','message','day','patient','friend_name','friend_phone','position'];
$kinds=['contact'=>'Contact form','appointment'=>'Appointment request','referral'=>'Friend referral','careers'=>'Job application'];
$ok=false;$err='Please fill in your name, phone and a valid email.';
if($_SERVER['REQUEST_METHOD']!=='POST'){header('Location: index.html');exit;}
$g=fn($k)=>is_string($_POST[$k]??null)?trim($_POST[$k]):'';
$kind=$kinds[$g('form')]??'Contact form';
if($g('website')!==''){$ok=true;}
elseif($g('name')!==''&&$g('phone')!==''&&filter_var($g('email'),FILTER_VALIDATE_EMAIL)){
  $b="$kind\n\n";foreach($fields as $f){$v=substr($g($f),0,3000);if($v!=='')$b.=ucwords(str_replace('_',' ',$f)).": $v\n";}
  $ok=@mail($to,"Website: $kind",$b,"From: website@familydentistryofbuckeye.com\r\nReply-To: ".$g('email')."\r\nContent-Type: text/plain; charset=utf-8");
  $err='Your message could not be sent.';
}
if(!$ok)http_response_code(500);
?>
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Family Dentistry of Buckeye</title>
    <link rel="stylesheet" href="assets/fonts/fonts.css">
    <link rel="stylesheet" href="assets/css/style.css">
  </head>

  <body class="bg-sky font-sans text-base/relaxed text-navy antialiased">
    <main class="space-y-6 px-edge py-section">
      <h1 class="animate-blur-in text-title tracking-heading">
        <?= $ok ? 'Thank <i class="text-brand">you</i>' : 'Something <i class="text-brand">went wrong</i>' ?>
      </h1>
      <p class="animate-fade-up font-serif text-[clamp(1.85rem,3vw,3rem)] leading-none [--delay:150ms]">
        <?= $ok ? 'We received your message and will contact you soon.' : $err . ' Please call <a class="underline" href="tel:+16233863333">(623) 386-3333</a>.' ?>
      </p>
      <a class="inline-flex rounded-lg border border-brand bg-brand px-5 py-3 font-semibold text-white transition hover:-translate-y-0.5 hover:bg-navy" href="index.html">Back to home</a>
    </main>
  </body>
</html>
