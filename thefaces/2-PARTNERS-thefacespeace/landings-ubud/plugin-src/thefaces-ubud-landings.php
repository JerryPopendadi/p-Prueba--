<?php
/**
 * Plugin Name: THE FACES · Ubud landings
 * Description: Five pages in one plugin: the Ubud 49% page (/own-49-of-operating-spa-in-ubud-bali/) and four landing pages for THE FACES Ubud in 10 languages (?lang=es, ru, uk, ar, zh, ja, th, fr, de) at /ubud-lifestyle/, /ubud-investor/, /ubud-operating-partner/ and /ubud-family/. Two designs: Quiet Luxury (new, English) and Classic. Forminator 703 for leads. Settings → THE FACES Ubud.
 * Version: 2.5.0
 * Author: THE FACES PARTNERS
 * Requires at least: 5.8
 * Requires PHP: 7.4
 * Text Domain: thefaces-ubud
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'TFUL_VERSION', '2.5.0' );
define( 'TFUL_U49_SLUG', 'own-49-of-operating-spa-in-ubud-bali' );
define( 'TFUL_DIR', plugin_dir_path( __FILE__ ) );
define( 'TFUL_URL', plugin_dir_url( __FILE__ ) );

function tful_meta() {
	static $m = null;
	if ( null === $m ) {
		$json = file_get_contents( TFUL_DIR . 'pages/pages.json' );
		$m    = $json ? json_decode( $json, true ) : array();
	}
	return is_array( $m ) ? $m : array();
}
function tful_pages() {
	$m = tful_meta();
	return isset( $m['pages'] ) ? $m['pages'] : array();
}
function tful_langs() {
	$m = tful_meta();
	return isset( $m['langs'] ) ? $m['langs'] : array( 'en' );
}
/* language of the current request: ?lang=xx, English by default */
function tful_lang() {
	$l = isset( $_GET['lang'] ) ? sanitize_key( wp_unslash( $_GET['lang'] ) ) : 'en'; // phpcs:ignore WordPress.Security.NonceVerification
	return in_array( $l, tful_langs(), true ) ? $l : 'en';
}
function tful_url( $slug, $lang ) {
	$u = home_url( '/' . $slug . '/' );
	return 'en' === $lang ? $u : add_query_arg( 'lang', $lang, $u );
}
function tful_info( $slug ) {
	$p = tful_pages()[ $slug ];
	$l = tful_lang();
	if ( tful_quiet_file( $slug, $l ) && tful_quiet_meta( $slug ) ) {
		return tful_quiet_meta( $slug );
	}
	return isset( $p[ $l ] ) ? $p[ $l ] : $p['en'];
}

/* Quiet Luxury design: pages/quiet/<id>.<lang>.html, English for now; other languages keep the classic design */
function tful_quiet_file( $id, $lang = 'en' ) {
	if ( 'quiet' !== tful_opts()['design'] ) {
		return '';
	}
	$f = TFUL_DIR . 'pages/quiet/' . $id . '.' . $lang . '.html';
	return file_exists( $f ) ? $f : '';
}
function tful_quiet_now() {
	$s = tful_current();
	if ( $s ) {
		return (bool) tful_quiet_file( $s, tful_lang() );
	}
	return tful_u49() && tful_quiet_file( 'ubud49', tful_lang() );
}
/* extra fonts for scripts the Quiet Luxury fonts do not cover */
function tful_quiet_fonts( $lang ) {
	$f = array(
		'ar' => 'family=Noto+Naskh+Arabic:wght@400;500&family=Noto+Sans+Arabic:wght@400;500',
		'zh' => 'family=Noto+Serif+SC:wght@400;500&family=Noto+Sans+SC:wght@400;500',
		'ja' => 'family=Noto+Serif+JP:wght@400;500&family=Noto+Sans+JP:wght@400;500',
		'th' => 'family=Noto+Serif+Thai:wght@400;500&family=Noto+Sans+Thai:wght@400;500',
	);
	return isset( $f[ $lang ] ) ? 'https://fonts.googleapis.com/css2?' . $f[ $lang ] . '&display=swap' : '';
}
/* language menu options for any of our URLs */
function tful_lang_options( $slug, $cur ) {
	$names = isset( tful_meta()['names'] ) ? tful_meta()['names'] : array();
	$opts  = '';
	foreach ( tful_langs() as $l ) {
		$opts .= '<option value="' . esc_url( tful_url( $slug, $l ) ) . '" data-l="' . esc_attr( $l ) . '"' . selected( $l, $cur, false ) . '>' . esc_html( isset( $names[ $l ] ) ? $names[ $l ] : $l ) . '</option>';
	}
	return $opts;
}
function tful_quiet_meta( $id ) {
	static $m = null;
	if ( null === $m ) {
		$j = @file_get_contents( TFUL_DIR . 'pages/quiet/pages.json' ); // phpcs:ignore
		$m = $j ? json_decode( $j, true ) : array();
	}
	if ( ! isset( $m[ $id ] ) ) {
		return null;
	}
	$l = tful_lang();
	return isset( $m[ $id ][ $l ] ) ? $m[ $id ][ $l ] : ( isset( $m[ $id ]['en'] ) ? $m[ $id ]['en'] : null );
}

function tful_opts() {
	$defaults = array(
		'lead_mode'    => 'forminator', // forminator | prepare
		'form_id'      => 703,
		'print_form'   => 0,            // 1 = this plugin prints form 703 (only if the WPCode site-wide snippet is not active)
		'calendar_url' => '',
		'ads_send_to'  => '',
		'noindex'      => 1,
		'draft_banner' => 1,
		'u49'          => 1,            // 1 = serve the Ubud 49% page from this plugin (replaces the Elementor version)
		'design'       => 'quiet',      // quiet | classic
	);
	$o = get_option( 'tful_options', array() );
	return wp_parse_args( is_array( $o ) ? $o : array(), $defaults );
}

/* ---------- routes ---------- */
function tful_rewrite() {
	$slugs = array_map( 'preg_quote', array_keys( tful_pages() ) );
	if ( $slugs ) {
		add_rewrite_rule( '^(' . implode( '|', $slugs ) . ')/?$', 'index.php?tful_page=$matches[1]', 'top' );
	}
}
add_action( 'init', 'tful_rewrite' );
add_filter( 'query_vars', function ( $v ) {
	$v[] = 'tful_page';
	return $v;
} );
register_activation_hook( __FILE__, function () {
	tful_rewrite();
	flush_rewrite_rules();
} );
register_deactivation_hook( __FILE__, function () {
	flush_rewrite_rules();
} );

function tful_current() {
	$slug = get_query_var( 'tful_page' );
	$all  = tful_pages();
	return ( $slug && isset( $all[ $slug ] ) ) ? $slug : '';
}

add_filter( 'pre_handle_404', function ( $pre ) {
	return tful_current() ? true : $pre;
} );

/* title, robots, canonical for our pages (works with or without Yoast / Rank Math) */
add_filter( 'pre_get_document_title', function ( $title ) {
	$s = tful_current();
	if ( ! $s ) {
		return $title;
	}
	return tful_info( $s )['title'];
}, 99 );
add_filter( 'wp_robots', function ( $robots ) {
	if ( tful_current() && tful_opts()['noindex'] ) {
		$robots['noindex']  = true;
		$robots['nofollow'] = true;
	}
	return $robots;
} );
add_filter( 'wpseo_robots', function ( $r ) {
	return ( tful_current() && tful_opts()['noindex'] ) ? 'noindex, nofollow' : $r;
} );
add_filter( 'rank_math/frontend/robots', function ( $r ) {
	if ( tful_current() && tful_opts()['noindex'] ) {
		$r['index']  = 'noindex';
		$r['follow'] = 'nofollow';
	}
	return $r;
} );
foreach ( array( 'wpseo_canonical', 'rank_math/frontend/canonical' ) as $f ) {
	add_filter( $f, function ( $c ) {
		$s = tful_current();
		return $s ? tful_url( $s, tful_lang() ) : $c;
	} );
}
foreach ( array( 'wpseo_title', 'rank_math/frontend/title' ) as $f ) {
	add_filter( $f, function ( $t ) {
		$s = tful_current();
		return $s ? tful_info( $s )['title'] : $t;
	} );
}
foreach ( array( 'wpseo_metadesc', 'rank_math/frontend/description' ) as $f ) {
	add_filter( $f, function ( $d ) {
		$s = tful_current();
		return $s ? tful_info( $s )['desc'] : $d;
	} );
}

/* hreflang alternates, description, social preview */
add_action( 'wp_head', function () {
	if ( ! tful_current() && tful_u49() && tful_quiet_file( 'ubud49' ) ) {
		foreach ( tful_langs() as $l ) {
			if ( tful_quiet_file( 'ubud49', $l ) ) {
				echo '<link rel="alternate" hreflang="' . esc_attr( $l ) . '" href="' . esc_url( tful_url( TFUL_U49_SLUG, $l ) ) . '">' . "\n";
			}
		}
		echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( tful_url( TFUL_U49_SLUG, 'en' ) ) . '">' . "\n";
		return;
	}
	$s = tful_current();
	if ( ! $s ) {
		return;
	}
	foreach ( tful_langs() as $l ) {
		echo '<link rel="alternate" hreflang="' . esc_attr( $l ) . '" href="' . esc_url( tful_url( $s, $l ) ) . '">' . "\n";
	}
	echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( tful_url( $s, 'en' ) ) . '">' . "\n";
	if ( ! defined( 'WPSEO_VERSION' ) && ! class_exists( 'RankMath' ) ) {
		$i = tful_info( $s );
		echo '<meta name="description" content="' . esc_attr( $i['desc'] ) . '">' . "\n";
		echo '<link rel="canonical" href="' . esc_url( tful_url( $s, tful_lang() ) ) . '">' . "\n";
		echo '<meta property="og:title" content="' . esc_attr( $i['title'] ) . '">' . "\n";
		echo '<meta property="og:description" content="' . esc_attr( $i['desc'] ) . '">' . "\n";
		echo '<meta property="og:image" content="' . esc_url( TFUL_URL . 'assets/img/tea-room.jpg' ) . '">' . "\n";
	}
}, 2 );

/* assets; theme styles are removed on these pages so the design is not altered */
add_action( 'wp_enqueue_scripts', function () {
	if ( tful_quiet_now() ) {
		wp_enqueue_style( 'tful-q-fonts', 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Manrope:wght@300;400;500;600&display=swap&subset=cyrillic', array(), null );
		if ( tful_quiet_fonts( tful_lang() ) ) {
			wp_enqueue_style( 'tful-q-fonts-2', tful_quiet_fonts( tful_lang() ), array(), null );
		}
		wp_enqueue_style( 'tful-q', TFUL_URL . 'assets/quiet/quiet.css', array(), TFUL_VERSION );
		wp_enqueue_script( 'tful-q', TFUL_URL . 'assets/quiet/quiet.js', array(), TFUL_VERSION, true );
		wp_enqueue_script( 'tful-gate', TFUL_URL . 'assets/wa-gate.js', array( 'tful-q' ), TFUL_VERSION, true );
		return;
	}
	if ( ! tful_current() ) {
		return;
	}
	wp_enqueue_style( 'tful-fonts', 'https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap&subset=cyrillic', array(), null );
	$fonts = isset( tful_meta()['fonts'][ tful_lang() ] ) ? tful_meta()['fonts'][ tful_lang() ] : '';
	if ( $fonts ) {
		wp_enqueue_style( 'tful-fonts-2', 'https://fonts.googleapis.com/css2?family=' . $fonts . ':wght@300;400;500;600&display=swap', array(), null );
	}
	wp_enqueue_style( 'tful', TFUL_URL . 'assets/site.css', array(), TFUL_VERSION );
	wp_enqueue_script( 'tful', TFUL_URL . 'assets/app.js', array(), TFUL_VERSION, true );
	wp_enqueue_script( 'tful-gate', TFUL_URL . 'assets/wa-gate.js', array( 'tful' ), TFUL_VERSION, true );
	$o = tful_opts();
	wp_add_inline_script( 'tful', 'window.TFUL_CFG=' . wp_json_encode( array(
		'leadMode'     => $o['lead_mode'],
		'forminatorId' => (int) $o['form_id'],
		'calendarUrl'  => esc_url_raw( $o['calendar_url'] ),
		'adsSendTo'    => sanitize_text_field( $o['ads_send_to'] ),
	) ) . ';', 'before' );
}, 20 );
add_action( 'wp_enqueue_scripts', function () {
	if ( ! tful_current() && ! tful_u49() ) {
		return;
	}
	$keep = '/^(tful|forminator|wpcode|admin-bar|dashicons|cookie|cmplz|complianz|borlabs|moove|cky|gdpr)/i';
	foreach ( (array) wp_styles()->queue as $h ) {
		if ( ! preg_match( $keep, $h ) ) {
			wp_dequeue_style( $h );
		}
	}
	/* our pages are not built with Elementor: its front-end script would only throw an error here */
	foreach ( (array) wp_scripts()->queue as $h ) {
		if ( preg_match( '/^(elementor|e-sticky|elementor-pro|swiper)/i', $h ) ) {
			wp_dequeue_script( $h );
		}
	}
}, 9999 );

/* the page itself */
add_action( 'template_redirect', function () {
	$s = tful_current();
	if ( ! $s ) {
		return;
	}
	$o    = tful_opts();
	$lang = tful_lang();
	$file = tful_quiet_file( $s, $lang );
	if ( ! $file ) {
		$file = TFUL_DIR . 'pages/' . $s . '.' . $lang . '.html';
	}
	if ( ! file_exists( $file ) ) {
		$lang = 'en';
		$file = TFUL_DIR . 'pages/' . $s . '.en.html';
	}
	$body  = file_get_contents( $file );
	$names = isset( tful_meta()['names'] ) ? tful_meta()['names'] : array();
	$opts  = '';
	foreach ( tful_langs() as $l ) {
		$opts .= '<option value="' . esc_url( tful_url( $s, $l ) ) . '" data-l="' . esc_attr( $l ) . '"' . selected( $l, $lang, false ) . '>' . esc_html( isset( $names[ $l ] ) ? $names[ $l ] : $l ) . '</option>';
	}
	$body = str_replace( array( '%%A%%', '%%Q%%', '%%LANGSEL%%' ), array( untrailingslashit( TFUL_URL . 'assets' ), untrailingslashit( TFUL_URL . 'assets/quiet' ), $opts ), $body );
	if ( ! $o['draft_banner'] ) {
		$body = preg_replace( '#<div class="draft">.*?</div>#s', '', $body, 1 );
	}
	status_header( 200 );
	nocache_headers();
	?><!doctype html>
<html lang="<?php echo esc_attr( $lang ); ?>"<?php echo 'ar' === $lang ? ' dir="rtl"' : ''; ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width,initial-scale=1">
<?php wp_head(); ?>
</head>
<body class="tful-body tful-<?php echo esc_attr( $s ); ?>">
<?php
	if ( function_exists( 'wp_body_open' ) ) {
		wp_body_open();
	}
	echo $body; // phpcs:ignore WordPress.Security.EscapeOutput -- static file shipped with the plugin
	if ( $o['print_form'] && 'forminator' === $o['lead_mode'] && shortcode_exists( 'forminator_form' ) ) {
		echo '<div id="tful-form-src" style="display:none">' . do_shortcode( '[forminator_form id="' . (int) $o['form_id'] . '"]' ) . '</div>';
	}
	wp_footer();
	?>
</body>
</html>
	<?php
	exit;
}, 1 );


/* ---------- page 5: the Ubud 49% page, served from pages/ubud49.html ---------- */
function tful_u49() {
	static $r = null;
	if ( null !== $r ) {
		return $r;
	}
	$r = false;
	$o = tful_opts();
	if ( empty( $o['u49'] ) || is_admin() || ! file_exists( TFUL_DIR . 'pages/ubud49.html' ) ) {
		return $r;
	}
	$path = isset( $_SERVER['REQUEST_URI'] ) ? (string) wp_parse_url( wp_unslash( $_SERVER['REQUEST_URI'] ), PHP_URL_PATH ) : ''; // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
	$base = trim( (string) wp_parse_url( home_url( '/' ), PHP_URL_PATH ), '/' );
	$path = trim( $path, '/' );
	if ( $base && 0 === strpos( $path, $base . '/' ) ) {
		$path = substr( $path, strlen( $base ) + 1 );
	}
	$r = ( TFUL_U49_SLUG === $path );
	return $r;
}
add_filter( 'pre_handle_404', function ( $pre ) {
	return tful_u49() ? true : $pre;
} );
add_action( 'template_redirect', function () {
	if ( ! tful_u49() ) {
		return;
	}
	$lang = tful_lang();
	$q    = tful_quiet_file( 'ubud49', $lang );
	if ( ! $q ) {
		$lang = 'en';
		$q    = tful_quiet_file( 'ubud49', 'en' );
	}
	$body = file_get_contents( $q ? $q : TFUL_DIR . 'pages/ubud49.html' );
	$body = str_replace( array( '%%Q%%', '%%LANGSEL%%' ), array( untrailingslashit( TFUL_URL . 'assets/quiet' ), tful_lang_options( TFUL_U49_SLUG, $lang ) ), $body );
	status_header( 200 );
	?><!doctype html>
<html lang="<?php echo esc_attr( $q ? $lang : get_bloginfo( 'language' ) ); ?>"<?php echo ( $q && 'ar' === $lang ) ? ' dir="rtl"' : ''; ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width,initial-scale=1">
<?php wp_head(); ?>
<style>html,body{margin:0;padding:0}body.tful-u49{background:<?php echo $q ? '#F5F1E9' : '#F8F7F3'; ?>}</style>
</head>
<body class="tful-body tful-u49">
<?php
	if ( function_exists( 'wp_body_open' ) ) {
		wp_body_open();
	}
	echo $body; // phpcs:ignore WordPress.Security.EscapeOutput -- static file shipped with the plugin
	$o = tful_opts();
	if ( $o['print_form'] && shortcode_exists( 'forminator_form' ) ) {
		echo '<div id="tf-form-703-src" style="display:none">' . do_shortcode( '[forminator_form id="' . (int) $o['form_id'] . '"]' ) . '</div>';
	}
	wp_footer();
	?>
</body>
</html>
	<?php
	exit;
}, 1 );

/* ---------- settings: Settings → THE FACES Ubud ---------- */
add_action( 'admin_init', function () {
	register_setting( 'tful', 'tful_options', array(
		'sanitize_callback' => function ( $in ) {
			return array(
				'lead_mode'    => ( isset( $in['lead_mode'] ) && 'prepare' === $in['lead_mode'] ) ? 'prepare' : 'forminator',
				'form_id'      => isset( $in['form_id'] ) ? absint( $in['form_id'] ) : 703,
				'print_form'   => empty( $in['print_form'] ) ? 0 : 1,
				'calendar_url' => isset( $in['calendar_url'] ) ? esc_url_raw( trim( $in['calendar_url'] ) ) : '',
				'ads_send_to'  => isset( $in['ads_send_to'] ) ? sanitize_text_field( $in['ads_send_to'] ) : '',
				'noindex'      => empty( $in['noindex'] ) ? 0 : 1,
				'draft_banner' => empty( $in['draft_banner'] ) ? 0 : 1,
				'u49'          => empty( $in['u49'] ) ? 0 : 1,
			);
		},
	) );
} );
add_action( 'admin_menu', function () {
	add_options_page( 'THE FACES Ubud', 'THE FACES Ubud', 'manage_options', 'tful', 'tful_settings_page' );
} );
add_filter( 'plugin_action_links_' . plugin_basename( __FILE__ ), function ( $l ) {
	array_unshift( $l, '<a href="' . esc_url( admin_url( 'options-general.php?page=tful' ) ) . '">Settings</a>' );
	return $l;
} );

function tful_settings_page() {
	$o  = tful_opts();
	$ok = shortcode_exists( 'forminator_form' );
	?>
	<div class="wrap">
		<h1>THE FACES · Ubud landings</h1>
		<p><strong>Pages:</strong>
		<?php foreach ( tful_pages() as $slug => $p ) : ?>
			<a href="<?php echo esc_url( home_url( '/' . $slug . '/' ) ); ?>" target="_blank" style="margin-right:14px">/<?php echo esc_html( $slug ); ?>/</a>
		<?php endforeach; ?>
			<a href="<?php echo esc_url( home_url( '/' . TFUL_U49_SLUG . '/' ) ); ?>" target="_blank">/<?php echo esc_html( TFUL_U49_SLUG ); ?>/</a>
		</p>
		<p>Forminator: <?php echo $ok ? '<span style="color:#2F6B4A">active ✓</span>' : '<span style="color:#9B3B2E">not found: the form will prepare the message for e-mail / WhatsApp instead</span>'; ?></p>
		<form method="post" action="options.php">
			<?php settings_fields( 'tful' ); ?>
			<table class="form-table" role="presentation">
				<tr><th>Leads</th><td>
					<label><input type="radio" name="tful_options[lead_mode]" value="forminator" <?php checked( $o['lead_mode'], 'forminator' ); ?>> Forminator form (recommended)</label><br>
					<label><input type="radio" name="tful_options[lead_mode]" value="prepare" <?php checked( $o['lead_mode'], 'prepare' ); ?>> Prepared message only (e-mail / WhatsApp / copy, no sending)</label>
				</td></tr>
				<tr><th>Forminator form ID</th><td><input type="number" name="tful_options[form_id]" value="<?php echo esc_attr( $o['form_id'] ); ?>" class="small-text"> <span class="description">703 · do not edit the form itself.</span></td></tr>
				<tr><th>Print the form</th><td><label><input type="checkbox" name="tful_options[print_form]" value="1" <?php checked( $o['print_form'], 1 ); ?>> Tick only if the WPCode snippet "form 703 site-wide" is <strong>not</strong> active.</label></td></tr>
				<tr><th>Booking link (call with the founders)</th><td><input type="url" name="tful_options[calendar_url]" value="<?php echo esc_attr( $o['calendar_url'] ); ?>" class="regular-text" placeholder="https://calendar.app.google/…"><p class="description">Empty = the call buttons open WhatsApp.</p></td></tr>
				<tr><th>Google Ads conversion (send_to)</th><td><input type="text" name="tful_options[ads_send_to]" value="<?php echo esc_attr( $o['ads_send_to'] ); ?>" class="regular-text" placeholder="AW-…/…"><p class="description">Only if Tag Assistant shows that the conversion is not recorded otherwise. Fires only after Forminator confirms the submission.</p></td></tr>
				<tr><th>Hide from Google</th><td><label><input type="checkbox" name="tful_options[noindex]" value="1" <?php checked( $o['noindex'], 1 ); ?>> noindex (keep ticked until the pages are approved)</label></td></tr>
				<tr><th>Design</th><td>
					<label><input type="radio" name="tful_options[design]" value="quiet" <?php checked( $o['design'], 'quiet' ); ?>> Quiet Luxury (new · 5 pages, 10 languages, opens in the visitor's device language)</label><br>
					<label><input type="radio" name="tful_options[design]" value="classic" <?php checked( $o['design'], 'classic' ); ?>> Classic (previous design, 10 languages)</label>
				</td></tr>
				<tr><th>Ubud 49% page</th><td><label><input type="checkbox" name="tful_options[u49]" value="1" <?php checked( $o['u49'], 1 ); ?>> Serve /<?php echo esc_html( TFUL_U49_SLUG ); ?>/ from this plugin (untick to go back to the Elementor page)</label></td></tr>
				<tr><th>Draft banner</th><td><label><input type="checkbox" name="tful_options[draft_banner]" value="1" <?php checked( $o['draft_banner'], 1 ); ?>> Show "Draft for review" at the top</label></td></tr>
			</table>
			<?php submit_button(); ?>
		</form>
		<p class="description">If a page shows "Not found" after activating: Settings → Permalinks → Save (no changes needed).</p>
	</div>
	<?php
}
