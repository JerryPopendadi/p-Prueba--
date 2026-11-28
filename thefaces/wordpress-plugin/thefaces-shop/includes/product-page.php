<?php
/**
 * THE FACES · treatment page (one per product) in 9 languages.
 *
 * - URL per language: /producto/<slug>/?lang=ru … (English without the parameter). Each version is rendered
 *   on the server in its language, with its own title, description, canonical, hreflang and Product schema,
 *   so Google, Meta and Google Ads see a real page in each language.
 * - Visitors without ?lang are sent once to the language of their device (or the one they chose on the site);
 *   search engines and ad crawlers are never redirected.
 * - Meta Pixel and Google tag events: ViewContent / view_item, AddToCart / add_to_cart,
 *   InitiateCheckout / begin_checkout and Purchase / purchase, with the SKU as product id.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const TF_SHOP_LANGS = array( 'en', 'ru', 'es', 'de', 'fr', 'uk', 'id', 'th', 'ja' );

/** Language of the current request (?lang=xx), English by default. */
function tf_shop_lang() {
	$l = isset( $_GET['lang'] ) ? strtolower( sanitize_key( wp_unslash( $_GET['lang'] ) ) ) : ''; // phpcs:ignore WordPress.Security.NonceVerification
	return in_array( $l, TF_SHOP_LANGS, true ) ? $l : 'en';
}

/** URL of a page in a language (English = no parameter). */
function tf_shop_lang_url( $url, $lang ) {
	$url = remove_query_arg( 'lang', $url );
	return 'en' === $lang ? $url : add_query_arg( 'lang', $lang, $url );
}

function tf_shop_is_treatment() {
	return function_exists( 'is_product' ) && is_product();
}

/** Texts of the page in one language (falls back to English). */
function tf_shop_t( $key, $lang ) {
	$d = tf_shop_i18n();
	if ( isset( $d['pui'][ $lang ][ $key ] ) ) {
		return $d['pui'][ $lang ][ $key ];
	}
	return isset( $d['pui']['en'][ $key ] ) ? $d['pui']['en'][ $key ] : '';
}

function tf_shop_salon_name( $s, $lang ) {
	$n = array(
		'ubud'  => array( 'ru' => 'Убуд', 'uk' => 'Убуд', 'th' => 'อูบุด', 'ja' => 'ウブド' ),
		'sanur' => array( 'ru' => 'Санур', 'uk' => 'Санур', 'th' => 'ซานูร์', 'ja' => 'サヌール' ),
	);
	return isset( $n[ $s ][ $lang ] ) ? $n[ $s ][ $lang ] : ucfirst( $s );
}

function tf_shop_cat_name( $c, $lang ) {
	$t = array(
		'Face massage'      => array( 'ru' => 'Массаж лица', 'es' => 'Masaje facial', 'de' => 'Gesichtsmassage', 'fr' => 'Massage du visage', 'uk' => 'Масаж обличчя', 'id' => 'Pijat wajah', 'th' => 'นวดหน้า', 'ja' => 'フェイシャルマッサージ' ),
		'Air kiss & foam'   => array( 'ru' => 'Air kiss и пена', 'es' => 'Air kiss y espuma', 'de' => 'Air kiss & Schaum', 'fr' => 'Air kiss & mousse', 'uk' => 'Air kiss і піна', 'id' => 'Air kiss & busa', 'th' => 'Air kiss และโฟม', 'ja' => 'Air kiss & 泡' ),
		'Head spa & hair'   => array( 'ru' => 'Хэд-спа и волосы', 'es' => 'Head spa y cabello', 'de' => 'Head Spa & Haar', 'fr' => 'Head spa & cheveux', 'uk' => 'Хед-спа і волосся', 'id' => 'Head spa & rambut', 'th' => 'เฮดสปาและเส้นผม', 'ja' => 'ヘッドスパ & ヘア' ),
		'Cleansing & care'  => array( 'ru' => 'Чистка и уход', 'es' => 'Limpieza y cuidado', 'de' => 'Reinigung & Pflege', 'fr' => 'Nettoyage & soin', 'uk' => 'Чистка та догляд', 'id' => 'Pembersihan & perawatan', 'th' => 'ทำความสะอาดและดูแลผิว', 'ja' => 'クレンジング & ケア' ),
		'Five elements'     => array( 'ru' => 'Пять стихий', 'es' => 'Cinco elementos', 'de' => 'Fünf Elemente', 'fr' => 'Cinq éléments', 'uk' => 'Пʼять стихій', 'id' => 'Lima elemen', 'th' => 'ธาตุทั้งห้า', 'ja' => '五元素' ),
		'Packages'          => array( 'ru' => 'Пакеты', 'es' => 'Paquetes', 'de' => 'Pakete', 'fr' => 'Forfaits', 'uk' => 'Пакети', 'id' => 'Paket', 'th' => 'แพ็กเกจ', 'ja' => 'パッケージ' ),
		'For couples'       => array( 'ru' => 'Для пар', 'es' => 'Para parejas', 'de' => 'Für Paare', 'fr' => 'En duo', 'uk' => 'Для пар', 'id' => 'Untuk pasangan', 'th' => 'สำหรับคู่รัก', 'ja' => 'カップル' ),
		'For men'           => array( 'ru' => 'Для мужчин', 'es' => 'Para hombres', 'de' => 'Für Männer', 'fr' => 'Pour hommes', 'uk' => 'Для чоловіків', 'id' => 'Untuk pria', 'th' => 'สำหรับผู้ชาย', 'ja' => 'メンズ' ),
		'Body, feet & legs' => array( 'ru' => 'Тело, стопы и ноги', 'es' => 'Cuerpo, pies y piernas', 'de' => 'Körper, Füße & Beine', 'fr' => 'Corps, pieds & jambes', 'uk' => 'Тіло, стопи та ноги', 'id' => 'Tubuh, kaki & tungkai', 'th' => 'ร่างกาย เท้า และขา', 'ja' => 'ボディ・足・脚' ),
	);
	return isset( $t[ $c ][ $lang ] ) ? $t[ $c ][ $lang ] : $c;
}

/** "1 h 30 min" in the page language. */
function tf_shop_dur( $s, $lang ) {
	$u = array(
		'ru' => array( 'ч', 'мин', ' ' ), 'uk' => array( 'год', 'хв', ' ' ), 'de' => array( 'Std.', 'Min.', ' ' ),
		'id' => array( 'jam', 'mnt', ' ' ), 'th' => array( 'ชม.', 'นาที', ' ' ), 'ja' => array( '時間', '分', '' ),
	);
	if ( ! isset( $u[ $lang ] ) || '' === $s ) {
		return $s;
	}
	list( $h, $m, $sp ) = $u[ $lang ];
	$s = preg_replace( '/(\d+)\s*h\b/', '$1' . $sp . $h, $s );
	$s = preg_replace( '/(\d+)\s*min\b/', '$1' . $sp . $m, $s );
	if ( 'ja' === $lang ) {
		$s = preg_replace( '/\s+/u', '', $s );
	}
	return $s;
}

/** Everything the treatment page needs, in one language. */
function tf_shop_treatment( $lang ) {
	static $cache = array();
	$id = get_queried_object_id();
	if ( isset( $cache[ $id . $lang ] ) ) {
		return $cache[ $id . $lang ];
	}
	$all  = tf_shop_data();
	$item = null;
	foreach ( $all as $it ) {
		if ( (int) $it['id'] === (int) $id ) {
			$item = $it;
		}
	}
	if ( ! $item ) {
		return null;
	}
	$d    = tf_shop_i18n();
	$sku  = $item['sku'];
	$rich = isset( $d['rich'][ $sku ][ $lang ] ) ? $d['rich'][ $sku ][ $lang ] : ( isset( $d['rich'][ $sku ]['en'] ) ? $d['rich'][ $sku ]['en'] : array() );
	$name = isset( $d['names'][ $sku ][ $lang ] ) ? $d['names'][ $sku ][ $lang ] : $item['name'];
	$desc = isset( $d['desc'][ $sku ][ $lang ] ) ? $d['desc'][ $sku ][ $lang ] : $item['short'];
	$p    = wc_get_product( $id );
	$img  = $p && $p->get_image_id() ? wp_get_attachment_image_url( $p->get_image_id(), 'full' ) : $item['img'];
	$prices = wp_list_pluck( $item['buy'], 'price' );
	$related = array();
	foreach ( $all as $it ) {
		if ( $it['cat'] === $item['cat'] && $it['id'] !== $item['id'] && count( $related ) < 3 ) {
			$it['lname'] = isset( $d['names'][ $it['sku'] ][ $lang ] ) ? $d['names'][ $it['sku'] ][ $lang ] : $it['name'];
			$related[]   = $it;
		}
	}
	$cache[ $id . $lang ] = array(
		'item'    => $item,
		'name'    => $name,
		'desc'    => $desc,
		'rich'    => $rich,
		'img'     => $img,
		'min'     => (float) min( $prices ),
		'max'     => (float) max( $prices ),
		'related' => $related,
		'url'     => tf_shop_lang_url( get_permalink( $id ), $lang ),
	);
	return $cache[ $id . $lang ];
}

/* ---------- Routing ---------- */

function tf_shop_product_template( $template ) {
	if ( tf_shop_is_treatment() && tf_shop_treatment( tf_shop_lang() ) ) {
		return TF_SHOP_DIR . 'templates/product.php';
	}
	return $template;
}
add_filter( 'template_include', 'tf_shop_product_template', 99 );

/** Our page writes its own SEO head: switch off Yoast's and the core canonical / robots on it. */
function tf_shop_product_head_cleanup() {
	if ( ! tf_shop_is_treatment() ) {
		return;
	}
	add_filter( 'wpseo_frontend_presenters', '__return_empty_array', 99 );
	add_filter( 'wpseo_json_ld_output', '__return_false', 99 );
	remove_action( 'wp_head', 'rel_canonical' );
	remove_action( 'wp_head', 'wp_robots', 1 );
	remove_action( 'wp_head', 'wp_shortlink_wp_head', 10 );
	if ( function_exists( 'WC' ) && isset( WC()->structured_data ) ) {
		remove_action( 'wp_footer', array( WC()->structured_data, 'output_structured_data' ), 10 );
	}
}
add_action( 'wp', 'tf_shop_product_head_cleanup', 30 );

/** Title of the treatment page in its language. */
add_filter( 'pre_get_document_title', function ( $title ) {
	if ( ! tf_shop_is_treatment() ) {
		return $title;
	}
	$lang = tf_shop_lang();
	$t    = tf_shop_treatment( $lang );
	return $t ? str_replace( '{n}', $t['name'], tf_shop_t( 'title', $lang ) ) : $title;
}, 99 );

/** Remember the language for the cart / checkout pages. */
function tf_shop_remember_lang() {
	if ( ( tf_shop_is_treatment() || is_page( 'prepay-treatments' ) ) && isset( $_GET['lang'] ) && ! headers_sent() ) { // phpcs:ignore WordPress.Security.NonceVerification
		setcookie( 'tf_shop_lang', tf_shop_lang(), time() + 30 * DAY_IN_SECONDS, COOKIEPATH ? COOKIEPATH : '/', COOKIE_DOMAIN, is_ssl(), false );
	}
}
add_action( 'template_redirect', 'tf_shop_remember_lang', 5 );

/* ---------- SEO head: description, canonical, hreflang, Open Graph, Product schema ---------- */

function tf_shop_product_seo_head() {
	if ( ! tf_shop_is_treatment() ) {
		return;
	}
	$lang = tf_shop_lang();
	$t    = tf_shop_treatment( $lang );
	if ( ! $t ) {
		return;
	}
	$base   = get_permalink( get_queried_object_id() );
	$desc   = wp_html_excerpt( $t['desc'], 155, '…' );
	$title  = str_replace( '{n}', $t['name'], tf_shop_t( 'title', $lang ) );
	$robots = tf_shop_is_public() ? 'index, follow, max-image-preview:large' : 'noindex, nofollow';
	$locale = array( 'en' => 'en_US', 'ru' => 'ru_RU', 'es' => 'es_ES', 'de' => 'de_DE', 'fr' => 'fr_FR', 'uk' => 'uk_UA', 'id' => 'id_ID', 'th' => 'th_TH', 'ja' => 'ja_JP' );

	echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
	echo '<meta name="robots" content="' . esc_attr( $robots ) . '">' . "\n";
	echo '<link rel="canonical" href="' . esc_url( $t['url'] ) . '">' . "\n";
	foreach ( TF_SHOP_LANGS as $l ) {
		echo '<link rel="alternate" hreflang="' . esc_attr( $l ) . '" href="' . esc_url( tf_shop_lang_url( $base, $l ) ) . '">' . "\n";
	}
	echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( $base ) . '">' . "\n";
	$og = array(
		'og:type'                => 'product',
		'og:site_name'           => 'THE FACES Bali',
		'og:title'               => $title,
		'og:description'         => $desc,
		'og:url'                 => $t['url'],
		'og:image'               => $t['img'],
		'og:locale'              => $locale[ $lang ],
		'product:price:amount'   => (string) $t['min'],
		'product:price:currency' => 'IDR',
		'product:availability'   => 'in stock',
		'product:brand'          => 'THE FACES',
		'product:retailer_item_id' => $t['item']['sku'],
	);
	foreach ( $og as $k => $v ) {
		echo '<meta property="' . esc_attr( $k ) . '" content="' . esc_attr( $v ) . '">' . "\n";
	}
	echo '<meta name="twitter:card" content="summary_large_image">' . "\n";

	$offers = array();
	foreach ( $t['item']['buy'] as $salon => $b ) {
		$offers[] = array(
			'@type'           => 'Offer',
			'name'            => 'all' === $salon ? $t['name'] : $t['name'] . ' · THE FACES ' . ucfirst( $salon ),
			'price'           => (string) $b['price'],
			'priceCurrency'   => 'IDR',
			'availability'    => 'https://schema.org/InStock',
			'url'             => $t['url'],
			'seller'          => array( '@type' => 'DaySpa', 'name' => 'all' === $salon ? 'THE FACES' : 'THE FACES ' . ucfirst( $salon ) ),
		);
	}
	$ld = array(
		'@context'    => 'https://schema.org',
		'@graph'      => array(
			array(
				'@type'       => 'Product',
				'@id'         => $t['url'] . '#product',
				'name'        => $t['name'],
				'description' => wp_strip_all_tags( isset( $t['rich']['lead'] ) ? $t['rich']['lead'] : $t['desc'] ),
				'image'       => array( $t['img'] ),
				'sku'         => $t['item']['sku'],
				'brand'       => array( '@type' => 'Brand', 'name' => 'THE FACES' ),
				'category'    => $t['item']['cat'],
				'inLanguage'  => $lang,
				'offers'      => array(
					'@type'         => 'AggregateOffer',
					'lowPrice'      => (string) $t['min'],
					'highPrice'     => (string) $t['max'],
					'priceCurrency' => 'IDR',
					'offerCount'    => count( $offers ),
					'offers'        => $offers,
				),
			),
			array(
				'@type'           => 'BreadcrumbList',
				'itemListElement' => array(
					array( '@type' => 'ListItem', 'position' => 1, 'name' => 'THE FACES', 'item' => home_url( '/' ) ),
					array( '@type' => 'ListItem', 'position' => 2, 'name' => tf_shop_t( 'back', $lang ), 'item' => tf_shop_lang_url( tf_shop_page_url(), $lang ) ),
					array( '@type' => 'ListItem', 'position' => 3, 'name' => $t['name'], 'item' => $t['url'] ),
				),
			),
		),
	);
	echo '<script type="application/ld+json">' . wp_json_encode( $ld, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
}
add_action( 'wp_head', 'tf_shop_product_seo_head', 1 );

function tf_shop_page_url() {
	$page = get_page_by_path( 'prepay-treatments' );
	return $page ? get_permalink( $page ) : home_url( '/' );
}

/**
 * Before paint: a visitor without ?lang goes to the language they chose on the site or of their device.
 * Bots, ad crawlers and previews are never redirected, so every language keeps its own URL.
 */
function tf_shop_autolang_script() {
	if ( ! tf_shop_is_treatment() && ! is_page( 'prepay-treatments' ) ) {
		return;
	}
	?>
<script>(function(){try{var u=new URL(location.href);if(u.searchParams.get('lang'))return;
if(/bot|crawl|spider|slurp|google|bing|yandex|baidu|facebookexternalhit|facebot|meta-external|adsbot|lighthouse|headless|preview/i.test(navigator.userAgent))return;
var L=<?php echo wp_json_encode( TF_SHOP_LANGS ); ?>,l=null;try{l=localStorage.getItem('tf_lang_manual')}catch(e){}
if(!l||L.indexOf(l)<0){l='en';var p=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'en'];
for(var i=0;i<p.length;i++){var c=String(p[i]||'').toLowerCase().split(/[-_]/)[0];if(c==='in')c='id';if(c==='be'||c==='kk')c='ru';if(L.indexOf(c)>-1){l=c;break}}}
if(l!=='en'){u.searchParams.set('lang',l);location.replace(u.toString())}}catch(e){}})();</script>
	<?php
}
add_action( 'wp_head', 'tf_shop_autolang_script', 0 );

/* ---------- Cart & checkout in the visitor's language (when WordPress has that language installed) ---------- */

function tf_shop_cart_locale() {
	if ( is_admin() || ! function_exists( 'is_cart' ) || ! ( is_cart() || is_checkout() ) || empty( $_COOKIE['tf_shop_lang'] ) ) {
		return;
	}
	$map = array( 'ru' => 'ru_RU', 'es' => 'es_ES', 'de' => 'de_DE', 'fr' => 'fr_FR', 'uk' => 'uk', 'id' => 'id_ID', 'th' => 'th', 'ja' => 'ja' );
	$l   = sanitize_key( wp_unslash( $_COOKIE['tf_shop_lang'] ) );
	if ( isset( $map[ $l ] ) && in_array( $map[ $l ], get_available_languages(), true ) ) {
		switch_to_locale( $map[ $l ] );
	}
}
add_action( 'wp', 'tf_shop_cart_locale', 2 );

/* ---------- Ads tracking: Meta Pixel + Google tag (GA4 / Google Ads), only if they are on the site ---------- */

function tf_shop_track_js( $fb_event, $fb_data, $g_event, $g_data, $once = '' ) {
	$js  = 'window.dataLayer=window.dataLayer||[];dataLayer.push({ecommerce:null});dataLayer.push({event:' . wp_json_encode( $g_event ) . ',ecommerce:' . wp_json_encode( $g_data ) . '});';
	$js .= 'if(window.gtag){gtag("event",' . wp_json_encode( $g_event ) . ',' . wp_json_encode( $g_data ) . ')}';
	$js .= 'if(window.fbq){fbq("track",' . wp_json_encode( $fb_event ) . ',' . wp_json_encode( $fb_data ) . ( $once ? ',{eventID:' . wp_json_encode( $once ) . '}' : '' ) . ')}';
	return $js;
}

/** Checkout started. */
function tf_shop_track_checkout() {
	if ( ! function_exists( 'is_checkout' ) || ! is_checkout() || is_order_received_page() || ! WC()->cart ) {
		return;
	}
	$ids   = array();
	$items = array();
	foreach ( WC()->cart->get_cart() as $c ) {
		$p       = $c['data'];
		$parent  = $p->get_parent_id() ? wc_get_product( $p->get_parent_id() ) : $p;
		$ids[]   = $parent->get_sku();
		$items[] = array( 'item_id' => $parent->get_sku(), 'item_name' => $parent->get_name(), 'item_variant' => $p->get_attribute( 'pa_salon' ), 'price' => (float) $p->get_price(), 'quantity' => (int) $c['quantity'] );
	}
	$total = (float) WC()->cart->get_total( 'edit' );
	echo '<script>' . tf_shop_track_js( 'InitiateCheckout', array( 'content_ids' => $ids, 'content_type' => 'product', 'num_items' => count( $ids ), 'value' => $total, 'currency' => 'IDR' ), 'begin_checkout', array( 'currency' => 'IDR', 'value' => $total, 'items' => $items ) ) . '</script>' . "\n"; // phpcs:ignore WordPress.Security.EscapeOutput -- JSON encoded.
}
add_action( 'wp_footer', 'tf_shop_track_checkout', 30 );

/** Purchase, once per order. */
function tf_shop_track_purchase( $order_id ) {
	$order = wc_get_order( $order_id );
	if ( ! $order || $order->get_meta( '_tf_tracked' ) || $order->has_status( array( 'failed', 'cancelled' ) ) ) {
		return;
	}
	$ids   = array();
	$items = array();
	foreach ( $order->get_items() as $it ) {
		$p       = wc_get_product( $it->get_product_id() );
		$sku     = $p ? $p->get_sku() : (string) $it->get_product_id();
		$ids[]   = $sku;
		$items[] = array( 'item_id' => $sku, 'item_name' => $it->get_name(), 'price' => (float) $order->get_item_total( $it ), 'quantity' => (int) $it->get_quantity() );
	}
	$total = (float) $order->get_total();
	echo '<script>' . tf_shop_track_js( 'Purchase', array( 'content_ids' => $ids, 'content_type' => 'product', 'num_items' => count( $ids ), 'value' => $total, 'currency' => $order->get_currency() ), 'purchase', array( 'transaction_id' => (string) $order->get_order_number(), 'currency' => $order->get_currency(), 'value' => $total, 'items' => $items ), 'order-' . $order->get_id() ) . '</script>' . "\n"; // phpcs:ignore WordPress.Security.EscapeOutput -- JSON encoded.
	$order->update_meta_data( '_tf_tracked', 1 );
	$order->save();
}
add_action( 'woocommerce_thankyou', 'tf_shop_track_purchase', 20 );
