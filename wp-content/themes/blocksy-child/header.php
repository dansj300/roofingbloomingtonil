<?php
/**
 * Site header: top bar with phone, brand, menu, call button.
 */
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class( 'br' ); ?>>
<?php wp_body_open(); ?>
<div class="br-topbar">Serving Bloomington, IL and nearby towns. Call <a href="<?php echo esc_attr( br_phone_href() ); ?>"><?php echo esc_html( br_phone() ); ?></a></div>
<header class="br-header">
	<div class="br-wrap">
		<a class="br-brand br-logo" href="<?php echo esc_url( home_url( '/' ) ); ?>"><img src="<?php echo esc_url( get_stylesheet_directory_uri() . '/assets/img/bloomington-roofing-logo.jpg' ); ?>" alt="<?php echo esc_attr( BR_NAME ); ?>" width="440" height="150"></a>
		<button class="br-toggle" type="button" aria-expanded="false" aria-controls="br-nav">Menu</button>
		<nav class="br-nav" id="br-nav" aria-label="Main">
			<?php
			wp_nav_menu(
				array(
					'theme_location' => 'br-primary',
					'container'      => false,
					'depth'          => 2,
					'fallback_cb'    => 'br_menu_fallback',
				)
			);
			?>
		</nav>
		<a class="br-btn" href="<?php echo esc_attr( br_phone_href() ); ?>">Call <?php echo esc_html( br_phone() ); ?></a>
	</div>
</header>
