<?php
/**
 * THE FACES · treatment page (one product) in the visitor's language.
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
$lang = tf_shop_lang();
$t    = tf_shop_treatment( $lang );
$it   = $t['item'];
$r    = $t['rich'];
$base = get_permalink( $it['id'] );
$shop = tf_shop_lang_url( tf_shop_page_url(), $lang );
$keys = array_keys( $it['buy'] );
$same = count( array_unique( wp_list_pluck( $it['buy'], 'price' ) ) ) === 1;
$salons = implode( ' · ', array_map( function ( $s ) use ( $lang ) { return tf_shop_salon_name( $s, $lang ); }, array_diff( $keys, array( 'all' ) ) ) );
$d      = tf_shop_i18n();
$senses = isset( $d['senses'] ) ? $d['senses'] : array();
$media  = defined( 'TF_SPA_URL' ) ? TF_SPA_URL . 'assets/media/' : '';
$first  = $it['buy'][ $keys[0] ];
$from   = ( $same ? '' : tf_shop_t( 'from_', $lang ) . ' ' ) . tf_shop_price( $t['min'] ) . ' IDR';
$words  = preg_split( '/\s+/u', $t['name'] );
$view   = array(
	'id'    => $it['sku'],
	'name'  => $it['name'],
	'cat'   => $it['cat'],
	'value' => $t['min'],
	'lang'  => $lang,
);
remove_action( 'wp_head', '_wp_render_title_tag', 1 );
remove_action( 'wp_head', '_block_template_viewport_meta_tag', 0 );
?><!doctype html>
<html lang="<?php echo esc_attr( $lang ); ?>">
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title><?php echo esc_html( str_replace( '{n}', $t['name'], tf_shop_t( 'title', $lang ) ) ); ?></title>
<link rel="preload" as="image" href="<?php echo esc_url( $t['img'] ); ?>">
<?php wp_head(); ?>
<style>
#tfp{--g:#B08D45;--g2:#E7C67A;--ink:#16130f;--mut:#7d776c;--line:#ece6db;--bg:#f8f5ef;font-family:Montserrat,system-ui,sans-serif;color:var(--ink);background:#fff;overflow-x:clip}
#tfp *{box-sizing:border-box}#tfp a{text-decoration:none;color:inherit}
#tfp .eye{font-size:11px;letter-spacing:.34em;text-transform:uppercase;color:var(--g);font-weight:500;margin:0 0 18px}
#tfp h2{font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;font-size:clamp(34px,4.6vw,58px);line-height:1.05;margin:0 0 28px}
#tfp .in{max-width:1180px;margin:0 auto;padding:0 24px}
/* hero */
#tfp .ph{position:relative;min-height:100svh;display:flex;align-items:flex-end;color:#fff;overflow:hidden;background:#14110d}
#tfp .ph .bg{position:absolute;inset:0}
#tfp .ph .bg img,#tfp .ph .bg video{width:100%;height:100%;object-fit:cover;transform:scale(1.18);animation:tfp-kb 14s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes tfp-kb{to{transform:scale(1.02)}}
#tfp .ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,8,6,.55) 0%,rgba(10,8,6,.15) 35%,rgba(10,8,6,.85) 100%)}
#tfp .ph .in{position:relative;z-index:1;width:100%;padding-bottom:clamp(60px,11vh,120px);padding-top:140px}
#tfp .crumb{display:inline-flex;gap:10px;align-items:center;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.75);margin-bottom:34px;transition:color .3s}
#tfp .crumb:hover{color:var(--g2)}#tfp .crumb:before{content:"";width:28px;height:1px;background:currentColor;transition:width .4s}#tfp .crumb:hover:before{width:44px}
#tfp .ph .eye{color:var(--g2)}
#tfp h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;font-size:clamp(44px,8.4vw,120px);line-height:.98;margin:0;max-width:14ch;letter-spacing:.005em}
#tfp h1 .w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em;margin-right:.22em}
#tfp h1 .w span{display:inline-block;transform:translateY(105%);animation:tfp-up 1.3s cubic-bezier(.2,.75,.15,1) forwards}
@keyframes tfp-up{to{transform:none}}
#tfp .en{font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:rgba(255,255,255,.6);margin:18px 0 0}
#tfp .facts{display:flex;flex-wrap:wrap;gap:10px 28px;list-style:none;margin:34px 0 0;padding:0;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.85)}
#tfp .facts li{display:flex;align-items:center;gap:10px}#tfp .facts li:before{content:"";width:5px;height:5px;border:1px solid var(--g2);transform:rotate(45deg)}
#tfp .cta{display:flex;align-items:center;gap:26px;flex-wrap:wrap;margin-top:42px}
#tfp .pr{font-family:'Cormorant Garamond',Georgia,serif;font-size:34px;font-weight:300}
#tfp .btn{position:relative;overflow:hidden;display:inline-flex;align-items:center;gap:12px;background:var(--g);color:#fff;border-radius:40px;padding:17px 34px;font-size:12px;letter-spacing:.22em;text-transform:uppercase;font-weight:500;border:0;cursor:pointer;transition:color .4s,box-shadow .4s;box-shadow:0 10px 40px rgba(176,141,69,.35)}
#tfp .btn:before{content:"";position:absolute;inset:0;background:var(--ink);transform:translateX(-101%);transition:transform .55s cubic-bezier(.2,.7,.2,1)}
#tfp .btn:hover:before{transform:none}#tfp .btn>*{position:relative}
#tfp .btn i{width:18px;height:1px;background:currentColor;position:relative}#tfp .btn i:after{content:"";position:absolute;right:0;top:-3px;width:7px;height:7px;border-top:1px solid;border-right:1px solid;transform:rotate(45deg)}
#tfp .ph .reveal{opacity:0;transform:translateY(22px);animation:tfp-in 1.2s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes tfp-in{to{opacity:1;transform:none}}
#tfp .scroll{position:absolute;right:24px;bottom:34px;z-index:1;writing-mode:vertical-rl;font-size:10px;letter-spacing:.34em;text-transform:uppercase;color:rgba(255,255,255,.7);display:flex;align-items:center;gap:14px}
#tfp .scroll:after{content:"";width:1px;height:60px;background:linear-gradient(var(--g2),transparent);animation:tfp-drop 2.4s ease-in-out infinite}
@keyframes tfp-drop{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
/* story */
#tfp .story{padding:clamp(90px,14vw,170px) 0 clamp(60px,9vw,110px);text-align:center;background:radial-gradient(ellipse at 50% 0,var(--bg),#fff 70%)}
#tfp .orn{display:block;width:1px;height:70px;margin:0 auto 40px;background:linear-gradient(transparent,var(--g))}
#tfp .lead{font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-weight:300;font-size:clamp(25px,3.3vw,42px);line-height:1.42;max-width:900px;margin:0 auto}
#tfp .lead .x{opacity:.12;transition:opacity .9s ease}#tfp .lead.on .x{opacity:1}
#tfp .story .sd{max-width:640px;margin:34px auto 0;font-size:15px;font-weight:300;line-height:1.8;color:#5c574e}
/* ritual split */
#tfp .split{padding:clamp(40px,7vw,90px) 0 clamp(80px,10vw,130px)}
#tfp .split .in{display:grid;grid-template-columns:5fr 6fr;gap:clamp(36px,7vw,100px);align-items:start}
#tfp .pic{position:sticky;top:110px}
#tfp .frame{position:relative;aspect-ratio:4/5;overflow:hidden;border-radius:240px 240px 4px 4px}
#tfp .frame img{width:100%;height:118%;object-fit:cover;will-change:transform}
#tfp .pic:after{content:"";position:absolute;inset:-14px;border:1px solid var(--g2);border-radius:254px 254px 6px 6px;pointer-events:none;opacity:.6}
#tfp .blk{margin:0 0 56px}
#tfp .steps{list-style:none;margin:0;padding:0;position:relative}
#tfp .steps:before{content:"";position:absolute;left:21px;top:10px;bottom:10px;width:1px;background:var(--line)}
#tfp .steps:after{content:"";position:absolute;left:21px;top:10px;width:1px;height:calc(var(--p,0)*100% - 20px);background:var(--g);transition:height .2s linear}
#tfp .steps li{position:relative;padding:4px 0 26px 66px;font-size:17px;font-weight:300;line-height:1.55}
#tfp .steps li b{position:absolute;left:0;top:0;width:43px;height:43px;border-radius:50%;background:#fff;border:1px solid var(--g);color:var(--g);font-family:'Cormorant Garamond',serif;font-size:18px;font-weight:400;display:flex;align-items:center;justify-content:center;z-index:1}
#tfp .bens{list-style:none;margin:0;padding:0;display:grid;gap:14px}
#tfp .bens li{display:flex;gap:22px;align-items:baseline;padding:22px 26px;background:var(--bg);border-radius:3px;font-size:16px;font-weight:300;line-height:1.5;transition:transform .5s cubic-bezier(.2,.7,.2,1),background .4s}
#tfp .bens li:hover{transform:translateX(8px);background:#f3ede2}
#tfp .bens li span{font-family:'Cormorant Garamond',serif;font-size:30px;color:var(--g);line-height:1;min-width:38px}
#tfp .ideal{border-left:1px solid var(--g);padding:4px 0 4px 26px;font-family:'Cormorant Garamond',Georgia,serif;font-size:24px;font-style:italic;font-weight:300;line-height:1.45;margin:0}
#tfp h3{font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--g);font-weight:500;margin:0 0 18px}
/* senses */
#tfp .senses{background:#14110d;color:#fff;padding:clamp(80px,10vw,130px) 0}
#tfp .senses .eye{color:var(--g2)}#tfp .senses h2{max-width:16ch}
#tfp .track{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;padding:10px max(24px,calc((100vw - 1132px)/2)) 30px;scrollbar-width:none;cursor:grab}
#tfp .track::-webkit-scrollbar{display:none}
#tfp .sense{flex:0 0 min(330px,78vw);scroll-snap-align:start;margin:0;position:relative;border-radius:3px;overflow:hidden;background:#221d17}
#tfp .sense img{width:100%;aspect-ratio:3/4;object-fit:cover;display:block;opacity:.72;transition:transform 1.4s cubic-bezier(.2,.7,.2,1),opacity .6s}
#tfp .sense:hover img{transform:scale(1.08);opacity:.5}
#tfp .sense figcaption{position:absolute;inset:auto 0 0 0;padding:26px;background:linear-gradient(transparent,rgba(10,8,6,.92) 40%)}
#tfp .sense b{display:block;font-family:'Cormorant Garamond',serif;font-weight:400;font-size:30px}
#tfp .sense i{display:block;font-style:normal;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--g2);margin:6px 0 0}
#tfp .sense p{margin:0;font-size:13px;font-weight:300;line-height:1.65;color:rgba(255,255,255,.82);max-height:0;overflow:hidden;transition:max-height .7s ease,margin .5s}
#tfp .sense:hover p,#tfp .sense:focus-within p{max-height:200px;margin-top:14px}
@media(hover:none){#tfp .sense p{max-height:none;margin-top:14px}}
/* reserve */
#tfp .reserve{padding:clamp(90px,11vw,140px) 0;text-align:center;background:linear-gradient(#fff,var(--bg))}
#tfp .salons{display:flex;justify-content:center;gap:22px;flex-wrap:wrap;margin:10px 0 40px}
#tfp .salon{position:relative;width:min(330px,100%);border:1px solid var(--line);border-radius:4px;background:#fff;padding:0;cursor:pointer;overflow:hidden;text-align:left;font:inherit;color:var(--ink);transition:border-color .4s,box-shadow .5s,transform .5s cubic-bezier(.2,.7,.2,1)}
#tfp .salon img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;filter:saturate(.8);transition:filter .5s,transform 1.2s}
#tfp .salon span{display:block;padding:0 22px}
#tfp .salon .sn{font-family:'Cormorant Garamond',serif;font-size:28px;padding-top:18px}
#tfp .salon .sp{font-size:12px;letter-spacing:.16em;color:var(--mut);padding-bottom:20px;padding-top:4px}
#tfp .salon:after{content:"";position:absolute;top:14px;right:14px;width:26px;height:26px;border-radius:50%;background:#fff;border:1px solid var(--line);transition:all .4s}
#tfp .salon.on{border-color:var(--g);box-shadow:0 24px 60px rgba(22,19,15,.12);transform:translateY(-6px)}
#tfp .salon.on img{filter:none;transform:scale(1.04)}
#tfp .salon.on:after{background:var(--g) radial-gradient(circle,#fff 3px,transparent 4px);border-color:var(--g)}
#tfp .valid{font-size:12px;letter-spacing:.14em;color:var(--mut);margin:22px 0 0;text-transform:uppercase}
#tfp .how{display:grid;grid-template-columns:repeat(3,1fr);gap:30px;list-style:none;margin:70px auto 0;padding:0;max-width:960px;text-align:left}
#tfp .how li{font-size:14px;font-weight:300;line-height:1.7;color:#4a453d;border-top:1px solid var(--g2);padding-top:20px}
#tfp .how b{display:block;font-family:'Cormorant Garamond',serif;font-size:34px;font-weight:300;color:var(--g);line-height:1;margin-bottom:12px}
#tfp .ask{margin:54px 0 0;font-size:13px;color:var(--mut)}#tfp .ask a{color:var(--g);border-bottom:1px solid transparent;transition:border-color .3s}#tfp .ask a:hover{border-color:var(--g)}
/* related */
#tfp .more{padding:clamp(80px,10vw,120px) 0}
#tfp .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}
#tfp .card{display:block}#tfp .card .im{aspect-ratio:4/5;overflow:hidden;border-radius:3px;background:var(--bg)}
#tfp .card img{width:100%;height:100%;object-fit:cover;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}#tfp .card:hover img{transform:scale(1.08)}
#tfp .card b{display:block;font-family:'Cormorant Garamond',serif;font-weight:400;font-size:25px;line-height:1.15;margin:18px 0 6px}
#tfp .card small{font-size:11px;letter-spacing:.18em;color:var(--g);text-transform:uppercase}
#tfp .langs{display:flex;justify-content:center;flex-wrap:wrap;gap:4px;padding:0 0 60px}
#tfp .langs a{font-size:11px;letter-spacing:.14em;padding:8px 10px;color:var(--mut)}#tfp .langs a.on{color:var(--g);font-weight:600}
/* dock */
#tfp .dock{position:fixed;left:50%;bottom:18px;z-index:90;transform:translate(-50%,140%);display:flex;align-items:center;gap:18px;background:rgba(22,19,15,.94);backdrop-filter:blur(12px);color:#fff;border-radius:60px;padding:8px 8px 8px 28px;box-shadow:0 20px 60px rgba(0,0,0,.3);transition:transform .7s cubic-bezier(.2,.7,.2,1);max-width:calc(100vw - 24px)}
#tfp .dock.on{transform:translate(-50%,0)}
#tfp .dock .dn{font-family:'Cormorant Garamond',serif;font-size:19px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:320px}
#tfp .dock .dp{font-size:12px;letter-spacing:.1em;color:var(--g2);white-space:nowrap}
#tfp .dock .btn{padding:13px 24px;box-shadow:none}
/* reveal on scroll */
#tfp .rv{opacity:0;transform:translateY(34px);transition:opacity 1s ease,transform 1.2s cubic-bezier(.2,.7,.2,1)}#tfp .rv.on{opacity:1;transform:none}
@media(max-width:860px){#tfp .split .in{grid-template-columns:1fr}#tfp .pic{position:relative;top:0;max-width:420px;margin:0 auto}#tfp .how,#tfp .cards{grid-template-columns:1fr}#tfp .cards{gap:40px}#tfp .scroll{display:none}#tfp .dock .dn{display:none}#tfp .dock{padding-left:22px}}
@media(prefers-reduced-motion:reduce){#tfp *{animation:none!important;transition:none!important}#tfp h1 .w span,#tfp .ph .reveal,#tfp .rv{transform:none;opacity:1}#tfp .lead .x{opacity:1}}
body.tf-canvas{margin:0;background:#fff}
</style>
</head>
<body <?php body_class( 'tf-canvas tf-product-page' ); ?>>
<?php
wp_body_open();
if ( shortcode_exists( 'thefaces' ) ) {
	echo tf_shop_lang_links( do_shortcode( '[thefaces block="header" lang="' . $lang . '"]' ), $base ); // phpcs:ignore WordPress.Security.EscapeOutput -- plugin markup.
}
?>
<main id="tfp" data-view="<?php echo esc_attr( wp_json_encode( $view ) ); ?>">

<section class="ph">
<div class="bg">
<?php if ( $it['video'] ) : ?>
<video autoplay muted loop playsinline poster="<?php echo esc_url( $t['img'] ); ?>" src="<?php echo esc_url( $it['video'] ); ?>"></video>
<?php else : ?>
<img src="<?php echo esc_url( $t['img'] ); ?>" alt="<?php echo esc_attr( $t['name'] ); ?>" fetchpriority="high">
<?php endif; ?>
</div>
<div class="in">
<a class="crumb reveal" href="<?php echo esc_url( $shop ); ?>"><?php echo esc_html( tf_shop_t( 'back', $lang ) ); ?></a>
<p class="eye reveal" style="animation-delay:.1s">THE FACES · <?php echo esc_html( tf_shop_cat_name( $it['cat'], $lang ) ); ?></p>
<h1><?php foreach ( $words as $i => $w ) : ?><span class="w"><span style="animation-delay:<?php echo esc_attr( 0.25 + $i * 0.09 ); ?>s"><?php echo esc_html( $w ); ?></span></span><?php endforeach; ?></h1>
<?php if ( 'en' !== $lang && $t['name'] !== $it['name'] ) : ?>
<p class="en reveal" style="animation-delay:.7s"><?php echo esc_html( $it['name'] ); ?></p>
<?php endif; ?>
<ul class="facts reveal" style="animation-delay:.85s">
<?php if ( $it['dur'] ) : ?><li><?php echo esc_html( tf_shop_dur( $it['dur'], $lang ) ); ?></li><?php endif; ?>
<?php if ( $salons ) : ?><li><?php echo esc_html( $salons ); ?></li><?php endif; ?>
<li>★ <?php echo esc_html( tf_shop_t( 'rating', $lang ) ); ?></li>
</ul>
<div class="cta reveal" style="animation-delay:1s">
<span class="pr"><?php echo esc_html( $from ); ?></span>
<a class="btn" href="#reserve"><span><?php echo esc_html( tf_shop_t( 'reserve', $lang ) ); ?></span><i></i></a>
</div>
</div>
<a class="scroll" href="#story"><?php echo esc_html( tf_shop_t( 'scroll', $lang ) ); ?></a>
</section>

<section class="story" id="story">
<div class="in">
<span class="orn" aria-hidden="true"></span>
<p class="lead" data-words><?php echo esc_html( isset( $r['lead'] ) ? $r['lead'] : $t['desc'] ); ?></p>
<?php if ( isset( $r['lead'] ) && $t['desc'] && false === strpos( $r['lead'], $t['desc'] ) ) : ?>
<p class="sd rv"><?php echo esc_html( $t['desc'] ); ?></p>
<?php endif; ?>
</div>
</section>

<?php if ( ! empty( $r['includes'] ) || ! empty( $r['benefits'] ) || ! empty( $r['ideal'] ) ) : ?>
<section class="split">
<div class="in">
<div class="pic rv"><div class="frame"><img src="<?php echo esc_url( $t['img'] ); ?>" alt="" loading="lazy" data-par></div></div>
<div class="txt">
	<?php if ( ! empty( $r['includes'] ) ) : ?>
<div class="blk rv"><p class="eye"><?php echo esc_html( tf_shop_t( 'inc', $lang ) ); ?></p>
<ol class="steps">
		<?php foreach ( $r['includes'] as $i => $x ) : ?>
<li><b><?php echo esc_html( array( 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII' )[ min( $i, 6 ) ] ); ?></b><?php echo esc_html( $x ); ?></li>
		<?php endforeach; ?>
</ol></div>
	<?php endif; ?>
	<?php if ( ! empty( $r['benefits'] ) ) : ?>
<div class="blk rv"><p class="eye"><?php echo esc_html( tf_shop_t( 'ben', $lang ) ); ?></p>
<ul class="bens">
		<?php foreach ( $r['benefits'] as $i => $x ) : ?>
<li><span><?php echo esc_html( sprintf( '%02d', $i + 1 ) ); ?></span><?php echo esc_html( $x ); ?></li>
		<?php endforeach; ?>
</ul></div>
	<?php endif; ?>
	<?php if ( ! empty( $r['ideal'] ) ) : ?>
<div class="blk rv"><h3><?php echo esc_html( tf_shop_t( 'ideal', $lang ) ); ?></h3><p class="ideal"><?php echo esc_html( $r['ideal'] ); ?></p></div>
	<?php endif; ?>
</div>
</div>
</section>
<?php endif; ?>

<?php if ( $senses && $media ) : ?>
<section class="senses">
<div class="in rv"><p class="eye"><?php echo esc_html( tf_shop_t( 'senses', $lang ) ); ?></p><h2><?php echo esc_html( tf_shop_t( 'senses_t', $lang ) ); ?></h2></div>
<div class="track" tabindex="0">
	<?php foreach ( $senses as $s ) : ?>
<figure class="sense"><img src="<?php echo esc_url( $media . $s['img'] ); ?>" alt="" loading="lazy">
<figcaption><b><?php echo esc_html( $s['name'][ $lang ] ); ?></b><i><?php echo esc_html( $s['line'][ $lang ] ); ?></i><p><?php echo esc_html( $s['text'][ $lang ] ); ?></p></figcaption></figure>
	<?php endforeach; ?>
</div>
</section>
<?php endif; ?>

<section class="reserve" id="reserve">
<div class="in">
<p class="eye rv"><?php echo esc_html( tf_shop_t( 'valid', $lang ) ); ?></p>
<h2 class="rv"><?php echo esc_html( count( $keys ) > 1 ? tf_shop_t( 'salon', $lang ) : $t['name'] ); ?></h2>
<div class="salons rv">
<?php foreach ( $it['buy'] as $s => $b ) : ?>
<button type="button" class="salon<?php echo $s === $keys[0] ? ' on' : ''; ?>" data-url="<?php echo esc_url( $b['url'] ); ?>" data-price="<?php echo esc_attr( $b['price'] ); ?>" data-s="<?php echo esc_attr( $s ); ?>">
	<?php if ( $media && 'all' !== $s ) : ?><img src="<?php echo esc_url( $media . 'salon-' . $s . '.jpg' ); ?>" alt="" loading="lazy"><?php endif; ?>
<span class="sn"><?php echo esc_html( 'all' === $s ? 'Ubud · Sanur' : 'THE FACES ' . tf_shop_salon_name( $s, $lang ) ); ?></span>
<span class="sp"><?php echo esc_html( tf_shop_price( $b['price'] ) ); ?> IDR</span>
</button>
<?php endforeach; ?>
</div>
<a class="btn rv" id="tfp-go" href="<?php echo esc_url( $first['url'] ); ?>" rel="nofollow"><span><?php echo esc_html( tf_shop_t( 'reserve', $lang ) ); ?> · <em class="gp" style="font-style:normal"><?php echo esc_html( tf_shop_price( $first['price'] ) ); ?> IDR</em></span><i></i></a>
<ol class="how">
<li class="rv"><b>01</b><?php echo esc_html( tf_shop_t( 'h1', $lang ) ); ?></li>
<li class="rv"><b>02</b><?php echo esc_html( tf_shop_t( 'h2', $lang ) ); ?></li>
<li class="rv"><b>03</b><?php echo esc_html( tf_shop_t( 'h3', $lang ) ); ?></li>
</ol>
<p class="ask"><?php echo esc_html( tf_shop_t( 'ask', $lang ) ); ?>: <a href="https://wa.me/6282266999965" target="_blank" rel="noopener">Ubud +62 822 6699 9965</a> · <a href="https://wa.me/6281337709190" target="_blank" rel="noopener">Sanur +62 813 3770 9190</a></p>
</div>
</section>

<?php if ( $t['related'] ) : ?>
<section class="more">
<div class="in">
<h2 class="rv"><?php echo esc_html( tf_shop_t( 'more', $lang ) ); ?></h2>
<div class="cards">
	<?php foreach ( $t['related'] as $x ) : ?>
<a class="card rv" href="<?php echo esc_url( tf_shop_lang_url( $x['url'], $lang ) ); ?>"><div class="im"><img src="<?php echo esc_url( $x['img'] ); ?>" alt="" loading="lazy"></div>
<b><?php echo esc_html( $x['lname'] ); ?></b><small><?php echo esc_html( tf_shop_t( 'from_', $lang ) . ' ' . tf_shop_price( min( wp_list_pluck( $x['buy'], 'price' ) ) ) ); ?> IDR</small></a>
	<?php endforeach; ?>
</div>
</div>
</section>
<?php endif; ?>

<nav class="langs" aria-label="Language">
<?php foreach ( TF_SHOP_LANGS as $l ) : ?>
<a href="<?php echo esc_url( tf_shop_lang_url( $base, $l ) ); ?>" hreflang="<?php echo esc_attr( $l ); ?>" class="<?php echo $l === $lang ? 'on' : ''; ?>"><?php echo esc_html( strtoupper( $l ) ); ?></a>
<?php endforeach; ?>
</nav>

<div class="dock" aria-hidden="true">
<span class="dn"><?php echo esc_html( $t['name'] ); ?></span><span class="dp"><?php echo esc_html( $from ); ?></span>
<a class="btn" href="#reserve" tabindex="-1"><span><?php echo esc_html( tf_shop_t( 'reserve', $lang ) ); ?></span></a>
</div>
</main>
<script>
(function(){
var root=document.getElementById('tfp');if(!root){return}
var V={};try{V=JSON.parse(root.getAttribute('data-view'))}catch(e){}
function $$(s){return [].slice.call(root.querySelectorAll(s))}
function track(fe,fd,ge,gd){window.dataLayer=window.dataLayer||[];dataLayer.push({ecommerce:null});dataLayer.push({event:ge,ecommerce:gd});if(window.gtag){gtag('event',ge,gd)}if(window.fbq){fbq('track',fe,fd)}}
function item(p,s){return {item_id:V.id,item_name:V.name,item_category:V.cat,item_variant:s||'',price:p}}
/* view */
var sent=false;function view(){if(sent){return}sent=true;track('ViewContent',{content_ids:[V.id],content_type:'product',content_name:V.name,content_category:V.cat,value:V.value,currency:'IDR'},'view_item',{currency:'IDR',value:V.value,items:[item(V.value)]})}
if(document.readyState==='complete'){setTimeout(view,300)}else{window.addEventListener('load',function(){setTimeout(view,300)})}
/* language choice is remembered for the whole site */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[hreflang]');if(a){try{localStorage.setItem('tf_lang_manual',a.getAttribute('hreflang'))}catch(x){}}});
/* words of the story light up as you scroll */
$$('[data-words]').forEach(function(p){var w=p.textContent.split(/(\s+)/);p.innerHTML='';w.forEach(function(x,i){if(/^\s+$/.test(x)){p.appendChild(document.createTextNode(x))}else{var s=document.createElement('span');s.className='x';s.textContent=x;s.style.transitionDelay=(i*0.018)+'s';p.appendChild(s)}})});
/* reveal */
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.18,rootMargin:'0px 0px -8% 0px'});$$('.rv,[data-words]').forEach(function(el){io.observe(el)})}else{$$('.rv,[data-words]').forEach(function(el){el.classList.add('on')})}
/* parallax + timeline + dock */
var par=root.querySelector('[data-par]'),steps=root.querySelector('.steps'),dock=root.querySelector('.dock'),hero=root.querySelector('.ph'),res=document.getElementById('reserve'),tick=false;
function frame(){tick=false;var h=window.innerHeight;
if(par){var r=par.parentNode.getBoundingClientRect();var k=(r.top+r.height/2-h/2)/h;par.style.transform='translateY('+Math.max(-15,Math.min(0,-7-k*9))+'%)'}
if(steps){var s=steps.getBoundingClientRect();var p=Math.min(1,Math.max(0,(h*.75-s.top)/s.height));steps.style.setProperty('--p',p)}
if(dock&&hero&&res){var hb=hero.getBoundingClientRect().bottom,rr=res.getBoundingClientRect();var show=hb<0&&!(rr.top<h&&rr.bottom>0);dock.classList.toggle('on',show);dock.setAttribute('aria-hidden',show?'false':'true')}}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(frame)}},{passive:true});frame();
/* drag to scroll the senses */
var tr=root.querySelector('.track');if(tr){var down=false,sx=0,sl=0;tr.addEventListener('mousedown',function(e){down=true;sx=e.pageX;sl=tr.scrollLeft;tr.style.scrollSnapType='none'});window.addEventListener('mouseup',function(){if(down){down=false;tr.style.scrollSnapType=''}});tr.addEventListener('mousemove',function(e){if(down){e.preventDefault();tr.scrollLeft=sl-(e.pageX-sx)}})}
/* salon choice */
var go=document.getElementById('tfp-go'),cur=$$('.salon.on')[0];
$$('.salon').forEach(function(b){b.addEventListener('click',function(){$$('.salon').forEach(function(x){x.classList.toggle('on',x===b)});cur=b;go.setAttribute('href',b.getAttribute('data-url'));var gp=go.querySelector('.gp');if(gp){gp.textContent=Number(b.getAttribute('data-price')).toLocaleString('en').replace(/,/g,' ')+' IDR'}})});
/* add to cart → checkout */
go.addEventListener('click',function(e){var p=cur?Number(cur.getAttribute('data-price')):V.value,s=cur?cur.getAttribute('data-s'):'';
track('AddToCart',{content_ids:[V.id],content_type:'product',content_name:V.name,value:p,currency:'IDR'},'add_to_cart',{currency:'IDR',value:p,items:[item(p,s)]});
e.preventDefault();var u=go.getAttribute('href');setTimeout(function(){location.href=u},280)});
/* smooth anchors */
$$('a[href="#reserve"],a[href="#story"]').forEach(function(a){a.addEventListener('click',function(e){var el=document.querySelector(a.getAttribute('href'));if(el){e.preventDefault();el.scrollIntoView({behavior:'smooth'})}})});
})();
</script>
<?php
if ( shortcode_exists( 'thefaces' ) ) {
	echo tf_shop_lang_links( do_shortcode( '[thefaces block="footer" lang="' . $lang . '"]' ), $base ); // phpcs:ignore WordPress.Security.EscapeOutput -- plugin markup.
}
wp_footer();
?>
</body>
</html>
