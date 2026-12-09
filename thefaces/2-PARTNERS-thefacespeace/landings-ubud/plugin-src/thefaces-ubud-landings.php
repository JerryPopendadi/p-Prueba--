<?php
/**
 * Plugin Name: THE FACES · Ubud landings
 * Description: Four landing pages for THE FACES Ubud (EN + RU) at /ubud-lifestyle/, /ubud-investor/, /ubud-operating-partner/ and /ubud-family/. One shared simulator, Forminator 703 for leads. Settings → THE FACES Ubud.
 * Version: 2.0.0
 * Author: THE FACES PARTNERS
 * Requires at least: 5.8
 * Requires PHP: 7.4
 * Text Domain: thefaces-ubud
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'TFUL_VERSION', '2.0.0' );
define( 'TFUL_DIR', plugin_dir_path( __FILE__ ) );
define( 'TFUL_URL', plugin_dir_url( __FILE__ ) );

function tful_pages() {
	static $pages = null;
	if ( null === $pages ) {
		$json  = file_get_contents( TFUL_DIR . 'pages/pages.json' );
		$pages = $json ? json_decode( $json, true ) : array();
	}
	return is_array( $pages ) ? $pages : array();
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
	$p = tful_pages()[ $s ];
	return $p['title_en'];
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
		return $s ? home_url( '/' . $s . '/' ) : $c;
	} );
}
foreach ( array( 'wpseo_title', 'rank_math/frontend/title' ) as $f ) {
	add_filter( $f, function ( $t ) {
		$s = tful_current();
		return $s ? tful_pages()[ $s ]['title_en'] : $t;
	} );
}
foreach ( array( 'wpseo_metadesc', 'rank_math/frontend/description' ) as $f ) {
	add_filter( $f, function ( $d ) {
		$s = tful_current();
		return $s ? tful_pages()[ $s ]['desc'] : $d;
	} );
}

/* assets; theme styles are removed on these pages so the design is not altered */
add_action( 'wp_enqueue_scripts', function () {
	if ( ! tful_current() ) {
		return;
	}
	wp_enqueue_style( 'tful-fonts', 'https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap&subset=cyrillic', array(), null );
	wp_enqueue_style( 'tful', TFUL_URL . 'assets/site.css', array(), TFUL_VERSION );
	wp_enqueue_script( 'tful', TFUL_URL . 'assets/app.js', array(), TFUL_VERSION, true );
	$o = tful_opts();
	wp_add_inline_script( 'tful', 'window.TFUL_CFG=' . wp_json_encode( array(
		'leadMode'     => $o['lead_mode'],
		'forminatorId' => (int) $o['form_id'],
		'calendarUrl'  => esc_url_raw( $o['calendar_url'] ),
		'adsSendTo'    => sanitize_text_field( $o['ads_send_to'] ),
	) ) . ';', 'before' );
}, 20 );
add_action( 'wp_enqueue_scripts', function () {
	if ( ! tful_current() ) {
		return;
	}
	$keep = '/^(tful|tful-fonts|forminator|wpcode|admin-bar|dashicons|cookie|cmplz|complianz|borlabs|moove|cky|gdpr)/i';
	foreach ( (array) wp_styles()->queue as $h ) {
		if ( ! preg_match( $keep, $h ) ) {
			wp_dequeue_style( $h );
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
	$body = file_get_contents( TFUL_DIR . 'pages/' . $s . '.html' );
	$body = str_replace( '%%A%%', untrailingslashit( TFUL_URL . 'assets' ), $body );
	if ( ! $o['draft_banner'] ) {
		$body = preg_replace( '#<div class="draft">.*?</div>#s', '', $body, 1 );
	}
	status_header( 200 );
	nocache_headers();
	?><!doctype html>
<html <?php language_attributes(); ?>>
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
				<tr><th>Draft banner</th><td><label><input type="checkbox" name="tful_options[draft_banner]" value="1" <?php checked( $o['draft_banner'], 1 ); ?>> Show "Draft for review" at the top</label></td></tr>
			</table>
			<?php submit_button(); ?>
		</form>
		<p class="description">If a page shows "Not found" after activating: Settings → Permalinks → Save (no changes needed).</p>
	</div>
	<?php
}
