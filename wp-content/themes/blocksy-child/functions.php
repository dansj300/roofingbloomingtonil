<?php
/**
 * Bloomington Roofing child theme.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

// Load the parent Blocksy stylesheet, then ours on top of it.
function br_enqueue_styles() {
	wp_enqueue_style(
		'blocksy-parent-style',
		get_template_directory_uri() . '/style.css',
		array(),
		wp_get_theme( 'blocksy' )->get( 'Version' )
	);
	wp_enqueue_style(
		'blocksy-child-style',
		get_stylesheet_uri(),
		array( 'blocksy-parent-style' ),
		wp_get_theme()->get( 'Version' )
	);
}
add_action( 'wp_enqueue_scripts', 'br_enqueue_styles', 20 );
