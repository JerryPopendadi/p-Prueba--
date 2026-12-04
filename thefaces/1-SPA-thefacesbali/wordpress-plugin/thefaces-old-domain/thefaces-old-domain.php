<?php
/**
 * Plugin Name: THE FACES · Old domain redirect
 * Description: Sends every visit to the old site thefacesworld.com (Tilda) to the same content on thefacesbali.com with a permanent 301 redirect, so Google moves the old site's history to the new one. It does nothing until thefacesworld.com points to this server.
 * Version:     1.0.0
 * Author:      THE FACES
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/** Old pages on thefacesworld.com → new pages on thefacesbali.com. Anything else goes to the home page. */
function tf_old_domain_map() {
	return array(
		''                   => '/',
		'prices'             => '/menu/',
		'certificate'        => '/certificates/',
		'page64689419.html'  => '/head-spa/',      // Vegan head spa rituals
		'page64689801.html'  => '/face-massage/',  // Timeless beauty rituals (myofascial face massage)
		'page64689905.html'  => '/body-massage/',  // Foot & leg bliss
		'page64689967.html'  => '/five-elements/', // Conceptual spa programs (element programs)
		'page64690089.html'  => '/skin-care/',     // Cleansing menu
	);
}

function tf_old_domain_redirect() {
	$host = isset( $_SERVER['HTTP_HOST'] ) ? strtolower( (string) $_SERVER['HTTP_HOST'] ) : '';
	$host = preg_replace( '/:\d+$/', '', $host );
	if ( 'thefacesworld.com' !== $host && 'www.thefacesworld.com' !== $host ) {
		return;
	}
	$uri  = isset( $_SERVER['REQUEST_URI'] ) ? (string) $_SERVER['REQUEST_URI'] : '/';
	$path = trim( (string) wp_parse_url( $uri, PHP_URL_PATH ), '/' );
	$map  = tf_old_domain_map();
	$to   = isset( $map[ $path ] ) ? $map[ $path ] : '/';

	// Keep campaign parameters (utm_*, gclid, fbclid) so the visit is still attributed.
	$query = (string) wp_parse_url( $uri, PHP_URL_QUERY );
	$url   = 'https://thefacesbali.com' . $to . ( '' !== $query ? '?' . $query : '' );

	header( 'X-Redirect-By: THE FACES old domain' );
	header( 'Location: ' . $url, true, 301 );
	exit;
}
add_action( 'plugins_loaded', 'tf_old_domain_redirect', 0 );
