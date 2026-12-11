<?php
/**
 * Page template. Prints the page content only: the single H1 lives in the content.
 */
get_header();
while ( have_posts() ) {
	the_post();
	echo '<main id="main" class="br-main">';
	the_content();
	echo '</main>';
}
get_footer();
