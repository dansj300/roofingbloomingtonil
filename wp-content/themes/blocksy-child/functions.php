<?php
/**
 * Bloomington Roofing child theme.
 *
 * One place for the name, the phone number, page titles, meta descriptions and schema.
 * Built from the Metairie Roofing theme (sister site), prefix br_.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'BR_NAME', 'Bloomington Roofing' );

// The business phone number, supplied by the owner 2026-12-19.
// Change it here only, then run scripts/build-schema.py; the header, footer and every page pick it up.
define( 'BR_PHONE', '309-250-3740' );
define( 'BR_PLACEHOLDER', '[TRACKING NUMBER]' );

// The owner's referral-service disclosure for the homepage footer (owner's wording, 2026-12-19). Printed verbatim.
define( 'BR_DISCLOSURE', 'This site is a free referral service connecting homeowners with qualified local contractors. All contractors are independent, fully-licensed service providers.' );

// The business address, supplied by the owner 2026-12-19. Written exactly this way everywhere.
// Shown in the footer, the Contact page and the schema.
define( 'BR_STREET', '1713 Tullamore Ave, Suite A' );
define( 'BR_CITY', 'Bloomington' );
define( 'BR_REGION', 'IL' );
define( 'BR_ZIP', '61704' );

// Opening hours (owner, 2026-12-19: same as the Harrisburg and Metairie sites), the same every day of the week.
// 24-hour times for the schema, plain words for the page.
define( 'BR_OPENS', '09:00' );
define( 'BR_CLOSES', '17:00' );
define( 'BR_HOURS_TEXT', 'Open every day, 9 a.m. to 5 p.m.' );

function br_phone() {
	return BR_PHONE;
}

function br_phone_is_real() {
	return BR_PHONE !== BR_PLACEHOLDER;
}

function br_phone_href() {
	if ( ! br_phone_is_real() ) {
		return '#';
	}
	return 'tel:+1' . preg_replace( '/\D/', '', BR_PHONE );
}

// Pages are pasted with the placeholder in them. Swap it for the real number on output.
function br_swap_phone( $content ) {
	if ( ! br_phone_is_real() ) {
		return str_replace( 'href="tel:' . BR_PLACEHOLDER . '"', 'href="#"', $content );
	}
	$content = str_replace( 'tel:' . BR_PLACEHOLDER, br_phone_href(), $content );
	return str_replace( BR_PLACEHOLDER, BR_PHONE, $content );
}
add_filter( 'the_content', 'br_swap_phone', 20 );

// No RSS feed links in the page head: the site has no blog, and the links print the WordPress Site Title.
remove_action( 'wp_head', 'feed_links', 2 );
remove_action( 'wp_head', 'feed_links_extra', 3 );

function br_setup() {
	register_nav_menus( array( 'br-primary' => 'Header menu (Bloomington Roofing)' ) );
	add_theme_support( 'title-tag' );
}
add_action( 'after_setup_theme', 'br_setup', 20 );

function br_menu_fallback() {
	$items = array(
		'/'               => 'Home',
		'/services/'      => 'Services',
		'/service-areas/' => 'Service Areas',
		'/about/'         => 'About',
		'/contact/'       => 'Contact',
	);
	echo '<ul>';
	foreach ( $items as $path => $label ) {
		echo '<li><a href="' . esc_url( home_url( $path ) ) . '">' . esc_html( $label ) . '</a></li>';
	}
	echo '</ul>';
}

// Styles. Blocksy's own stylesheet is not needed: this theme prints its own header, footer and page layout.
function br_assets() {
	wp_enqueue_style( 'br-fonts', 'https://fonts.googleapis.com/css2?family=Domine:wght@700&family=Poppins:wght@400;500;600&display=swap', array(), null );
	wp_enqueue_style( 'br-style', get_stylesheet_uri(), array(), filemtime( get_stylesheet_directory() . '/style.css' ) );
}
add_action( 'wp_enqueue_scripts', 'br_assets', 30 );

/**
 * Title tag and meta description for each page, keyed by its path.
 * Rule: service plus town, aim for 55 characters, never reach 60.
 */
function br_seo_map() {
	return array(
		''                              => array( 'Residential Roofing Contractor in Bloomington, IL', 'Residential roofing contractor based in Bloomington, IL: Bloomington Roofing replaces and repairs roofs and fixes hail damage. Reply in one business day.' ),
		'services'                      => array( 'Residential Roofing Services in Bloomington, IL', 'Bloomington Roofing offers roof replacement, roof repair and hail damage repair for homes in Bloomington, IL and nearby towns. Free estimate.' ),
		'services/roof-replacement'     => array( 'Roof Replacement in Bloomington, IL | Free Estimate', 'Roof replacement in Bloomington, IL: the old roof comes off to the deck and a new one goes on, under a City of Bloomington roof permit. Free estimate.' ),
		'services/roof-repair'          => array( 'Roof Repair in Bloomington, IL | Free Estimate', 'Roof repair in Bloomington, IL for leaks, hail-bruised or missing shingles, failed flashing and ice dams. We find where the water gets in. Free estimate.' ),
		'services/hail-damage'          => array( 'Hail Damage Roof Repair and Claims in Bloomington, IL', 'Hail damage roof repair in Bloomington, IL: a full roof check after the storm, temporary cover, and what Illinois law says about your insurance claim.' ),
		'service-areas'                 => array( 'Roofing Service Areas Near Bloomington, IL', 'Based in Bloomington, IL, Bloomington Roofing repairs and replaces roofs in Normal, Hudson, Clinton and Pontiac too. Free estimate, reply in one business day.' ),
		'service-areas/normal-il'       => array( 'Residential Roofing Contractor in Normal, IL', 'Bloomington Roofing replaces and repairs roofs on homes in Normal, IL, with the Town of Normal permit checked first. Free estimate, reply in one business day.' ),
		'service-areas/hudson-il'       => array( 'Residential Roofing Contractor in Hudson, IL', 'Bloomington Roofing replaces and repairs roofs on homes in Hudson, IL, under the Village of Hudson building permit. Free estimate, reply in one business day.' ),
		'service-areas/clinton-il'      => array( 'Residential Roofing Contractor in Clinton, IL', 'Bloomington Roofing replaces and repairs roofs on homes in Clinton, IL, under the City of Clinton roof permit. Free estimate, reply in one business day.' ),
		'service-areas/pontiac-il'      => array( 'Residential Roofing Contractor in Pontiac, IL', 'Bloomington Roofing replaces and repairs roofs in Pontiac, IL: city roof permit, ice shield rule and the TIF roof grant explained. Free estimate.' ),
		'roof-permits-licenses'         => array( 'Roof Permits and Roofer Licenses in Bloomington, IL', 'Who issues roof permits in Bloomington, IL, Normal, Hudson, Clinton and Pontiac, and how to check an Illinois roofing license before you sign.' ),
		'about'                         => array( 'About Bloomington Roofing in Bloomington, IL', 'Bloomington Roofing is a residential roofing contractor based in Bloomington, IL, homes only: what we do, which towns we serve, how to reach us.' ),
		'contact'                       => array( 'Schedule a Free Roof Estimate in Bloomington, IL', 'To schedule a free roof estimate in Bloomington, IL, call Bloomington Roofing or send the short form, and we reply within one business day.' ),
		'faq'                           => array( 'Roofing Questions Answered for Bloomington, IL Homes', 'Plain answers to roofing questions from Bloomington, IL homeowners: hail, insurance claims, permits, roofer licenses, repair or replace, free estimates.' ),
		'privacy-policy'                => array( 'Privacy Policy | Bloomington Roofing', 'How Bloomington Roofing, a residential roofing contractor serving Bloomington, IL, collects and uses the details you give when you ask for a roof estimate.' ),
	);
}

function br_current_key() {
	if ( is_front_page() ) {
		return '';
	}
	if ( is_page() ) {
		return trim( (string) get_page_uri( get_queried_object_id() ), '/' );
	}
	return null;
}

function br_document_title( $title ) {
	$key = br_current_key();
	$map = br_seo_map();
	if ( null !== $key && isset( $map[ $key ] ) ) {
		return $map[ $key ][0];
	}
	return $title;
}
add_filter( 'pre_get_document_title', 'br_document_title', 99 );

/**
 * Read this page's schema file from the theme's schema folder.
 * Files are named after the page path, with "/" written as "--" and the home page as "home".
 * Returns an empty string if the file is missing or is not valid JSON.
 */
function br_schema_json( $key ) {
	$name = ( '' === $key ) ? 'home' : str_replace( '/', '--', $key );
	if ( ! preg_match( '/^[a-z0-9-]+$/', $name ) ) {
		return '';
	}
	$file = get_stylesheet_directory() . '/schema/' . $name . '.json';
	if ( ! is_readable( $file ) ) {
		return '';
	}
	$json = (string) file_get_contents( $file );
	$json = str_replace(
		array( '{{HOME}}', '{{THEME}}' ),
		array( untrailingslashit( home_url() ), get_stylesheet_directory_uri() ),
		$json
	);
	if ( null === json_decode( $json ) ) {
		return '';
	}
	return $json;
}

function br_head_meta() {
	$key = br_current_key();
	$map = br_seo_map();
	if ( null !== $key && isset( $map[ $key ] ) ) {
		echo '<meta name="description" content="' . esc_attr( $map[ $key ][1] ) . '">' . "\n";
	}

	// Schema for this page, built and validated by scripts/build-schema.py.
	$json = ( null !== $key ) ? br_schema_json( $key ) : '';
	if ( '' === $json ) {
		// Fallback: the plain business facts. No hours or ratings until they are real.
		$schema = array(
			'@context'    => 'https://schema.org',
			'@type'       => 'RoofingContractor',
			'@id'         => home_url( '/#business' ),
			'name'        => BR_NAME,
			'url'         => home_url( '/' ),
			'logo'        => get_stylesheet_directory_uri() . '/assets/img/bloomington-roofing-logo.jpg',
			'address'     => array(
				'@type'           => 'PostalAddress',
				'streetAddress'   => BR_STREET,
				'addressLocality' => BR_CITY,
				'addressRegion'   => BR_REGION,
				'postalCode'      => BR_ZIP,
				'addressCountry'  => 'US',
			),
			'description' => 'Residential roofing contractor based in Bloomington, IL, serving homes there and in nearby towns.',
			'openingHoursSpecification' => array(
				array(
					'@type'     => 'OpeningHoursSpecification',
					'dayOfWeek' => array( 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday' ),
					'opens'     => BR_OPENS,
					'closes'    => BR_CLOSES,
				),
			),
			'areaServed'  => array(
				array( '@type' => 'City', 'name' => 'Bloomington, IL' ),
				array( '@type' => 'City', 'name' => 'Normal, IL' ),
				array( '@type' => 'City', 'name' => 'Hudson, IL' ),
				array( '@type' => 'City', 'name' => 'Clinton, IL' ),
				array( '@type' => 'City', 'name' => 'Pontiac, IL' ),
			),
		);
		if ( br_phone_is_real() ) {
			$schema['telephone'] = '+1-' . BR_PHONE;
		}
		$json = wp_json_encode( $schema, JSON_UNESCAPED_SLASHES );
	}
	echo '<script type="application/ld+json">' . $json . '</script>' . "\n";
}
add_action( 'wp_head', 'br_head_meta', 5 );

// Favicon: the small icon in the browser tab and on phone home screens (owner's icon, 2026-12-19).
function br_favicon() {
	$base = get_stylesheet_directory_uri() . '/assets/img/';
	echo '<link rel="icon" type="image/png" sizes="32x32" href="' . esc_url( $base . 'favicon-32.png' ) . '">' . "\n";
	echo '<link rel="icon" type="image/png" sizes="192x192" href="' . esc_url( $base . 'favicon-192.png' ) . '">' . "\n";
	echo '<link rel="apple-touch-icon" sizes="180x180" href="' . esc_url( $base . 'favicon-180.png' ) . '">' . "\n";
	// Tints the phone browser's address bar in the logo navy.
	echo '<meta name="theme-color" content="#08213e">' . "\n";
}
add_action( 'wp_head', 'br_favicon', 4 );

// Speed: give each theme photo its width and height, load the first one first and the rest when scrolled to.
function br_image_attrs( $content ) {
	$sizes = array(
		'roofers-laying-shingles-near-water-tower.jpg' => array( 800, 533 ),
		'roofers-installing-new-roof.jpg'              => array( 800, 533 ),
		'roofer-repairing-shingles-in-autumn.jpg'      => array( 800, 533 ),
		'roofer-replacing-damaged-shingle.jpg'         => array( 800, 600 ),
		'crew-tarping-storm-damaged-roof.jpg'          => array( 800, 533 ),
		'storm-damaged-roof-inspection.jpg'            => array( 800, 600 ),
		'crew-repairing-storm-torn-roof.jpg'           => array( 800, 533 ),
		'roofers-sealing-vent-flashing.jpg'            => array( 800, 450 ),
		'roofer-checking-chimney-flashing.jpg'         => array( 800, 533 ),
		'roof-inspector-with-tablet.jpg'               => array( 800, 533 ),
		'roofers-examining-shingles.jpg'               => array( 800, 533 ),
		'roofer-checking-attic-with-flashlight.jpg'    => array( 800, 533 ),
	);
	$first = true;
	return preg_replace_callback(
		'/<img\b[^>]*>/i',
		function ( $m ) use ( $sizes, &$first ) {
			$tag = $m[0];
			if ( ! preg_match( '#/([^/"\']+)["\']#', strstr( $tag, 'src=' ), $s ) || ! isset( $sizes[ $s[1] ] ) ) {
				return $tag;
			}
			$add = '';
			if ( false === strpos( $tag, ' width=' ) ) {
				$add .= ' width="' . $sizes[ $s[1] ][0] . '" height="' . $sizes[ $s[1] ][1] . '"';
			}
			if ( $first ) {
				$add .= ' fetchpriority="high"';
			} elseif ( false === strpos( $tag, 'loading=' ) ) {
				$add .= ' loading="lazy"';
			}
			$first = false;
			return '<img' . $add . substr( $tag, 4 );
		},
		$content
	);
}
add_filter( 'the_content', 'br_image_attrs', 30 );

// The site is pages only (as on the sister sites). Keep blog posts, categories and user archives out of the sitemap.
function br_sitemap_post_types( $post_types ) {
	unset( $post_types['post'] );
	return $post_types;
}
add_filter( 'wp_sitemaps_post_types', 'br_sitemap_post_types' );

function br_sitemap_providers( $provider, $name ) {
	if ( 'users' === $name || 'taxonomies' === $name ) {
		return false;
	}
	return $provider;
}
add_filter( 'wp_sitemaps_add_provider', 'br_sitemap_providers', 10, 2 );

// Anything that is not one of the pages (blog posts, author, category and date archives) goes to the home page.
function br_pages_only() {
	// Never redirect the front page itself: before a static front page is set, it is also is_home(), and would loop.
	if ( is_front_page() ) {
		return;
	}
	if ( is_author() || is_category() || is_tag() || is_date() || is_home() || is_singular( 'post' ) || is_attachment() ) {
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}
}
add_action( 'template_redirect', 'br_pages_only' );

// Do not list user names to visitors who are not logged in.
function br_hide_user_list( $endpoints ) {
	if ( ! is_user_logged_in() ) {
		unset( $endpoints['/wp/v2/users'], $endpoints['/wp/v2/users/(?P<id>[\d]+)'] );
	}
	return $endpoints;
}
add_filter( 'rest_endpoints', 'br_hide_user_list' );

// Speed and tidiness: no emoji script, no ?p= shortlink, and open the font connection early.
function br_trim_head() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'wp_enqueue_scripts', 'wp_enqueue_emoji_styles' );
	remove_action( 'wp_head', 'wp_shortlink_wp_head', 10 );
	remove_action( 'template_redirect', 'wp_shortlink_header', 11 );
	// Pre-launch inspection (2026-12-19): drop head links a brochure site never uses (RSD/xmlrpc, oEmbed discovery, REST link).
	remove_action( 'wp_head', 'rsd_link' );
	remove_action( 'wp_head', 'wp_oembed_add_discovery_links' );
	remove_action( 'wp_head', 'rest_output_link_wp_head', 10 );
	remove_action( 'template_redirect', 'rest_output_link_header', 11 );
}
add_action( 'init', 'br_trim_head' );

function br_resource_hints( $urls, $relation_type ) {
	if ( 'preconnect' === $relation_type ) {
		$urls[] = array( 'href' => 'https://fonts.gstatic.com', 'crossorigin' => 'anonymous' );
		$urls[] = array( 'href' => 'https://fonts.googleapis.com' );
	}
	return $urls;
}
add_filter( 'wp_resource_hints', 'br_resource_hints', 10, 2 );

// Outbound links on the Home page, under the towns list. One entry per site, one line each.
// 'lead' is the bold opening, 'before' runs up to the link. Add an entry here and deploy; no page re-paste.
function br_outbound_links() {
	return array(
		array(
			'lead'   => 'Need concrete work too?',
			'before' => 'For a driveway, patio or foundation in Bloomington, IL, see',
			'text'   => 'Bloomington Concrete',
			'url'    => 'https://bloomingtonilconcrete.com/',
		),
	);
}

function br_outbound_lines( $content ) {
	if ( ! is_front_page() || ! in_the_loop() || ! is_main_query() ) {
		return $content;
	}
	$marker = 'All roofing service areas near Bloomington, IL</a></li>';
	$at     = strpos( $content, $marker );
	$end    = false === $at ? false : strpos( $content, '</ul>', $at );
	if ( false === $end ) {
		return $content;
	}
	$lines = '';
	foreach ( br_outbound_links() as $l ) {
		$lines .= sprintf(
			'<p class="br-outside"><strong>%s</strong> %s <a href="%s">%s</a>.</p>',
			esc_html( $l['lead'] ),
			esc_html( $l['before'] ),
			esc_url( $l['url'] ),
			esc_html( $l['text'] )
		);
	}
	$end += strlen( '</ul>' );
	return substr( $content, 0, $end ) . $lines . substr( $content, $end );
}
add_filter( 'the_content', 'br_outbound_lines', 25 );
