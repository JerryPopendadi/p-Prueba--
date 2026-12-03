/*
 * THE FACES · Google Consent Mode v2 — default state BEFORE any Google tag.
 * WPCode → Add Snippet → "Add Your Custom Code" → Code type: PHP Snippet → Location: Run Everywhere → Activate.
 * Why PHP and not an HTML header snippet: Site Kit prints gtag.js at wp_head priority 9, before WPCode's header
 * location. This prints at priority 1, so the default is the first thing in <head>.
 * Uses the same choice the cookie banner already stores (localStorage "tf_consent" = granted / denied).
 * Visitors who never chose, or who rejected, start as "denied". Only "granted" starts as granted.
 */
add_action( 'wp_head', function () {
	if ( is_admin() ) {
		return;
	}
	echo <<<'TFCONSENT'
<script data-cfasync="false" data-no-optimize="1" data-pagespeed-no-defer>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
(function(){var g=false;try{g=localStorage.getItem('tf_consent')==='granted'}catch(e){}
var v=g?'granted':'denied';
gtag('consent','default',{ad_storage:v,analytics_storage:v,ad_user_data:v,ad_personalization:v,functionality_storage:'granted',security_storage:'granted',wait_for_update:500});
gtag('set','ads_data_redaction',!g);gtag('set','url_passthrough',true);})();
</script>
TFCONSENT;
}, 1 );
