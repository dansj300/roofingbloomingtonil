<?php
/**
 * Site footer: closing call to action, link columns, legal line.
 * Column titles are plain labels, not headings, so every H2 on a page is a buyer question.
 */
?>
<section class="br-cta">
	<p class="br-cta-title">Ready for a free roof estimate?</p>
	<p>Call <?php echo esc_html( BR_NAME ); ?>, your residential roofing contractor in Bloomington, IL, or send the short form. We reply within one business day.</p>
	<a class="br-btn" href="<?php echo esc_attr( br_phone_href() ); ?>">Call <?php echo esc_html( br_phone() ); ?></a>
	<a class="br-btn br-btn--ghost" href="<?php echo esc_url( home_url( '/contact/' ) ); ?>">Get a Free Estimate</a>
</section>
<footer class="br-footer">
	<div class="br-wrap">
		<div class="br-cols">
			<div>
				<p class="br-brand"><?php echo esc_html( BR_NAME ); ?></p>
				<p>Residential roofing contractor based in Bloomington, IL, serving homes there and in nearby towns in McLean, DeWitt and Livingston counties.</p>
				<p class="br-address"><?php echo esc_html( BR_STREET ); ?><br><?php echo esc_html( BR_CITY . ', ' . BR_REGION . ' ' . BR_ZIP ); ?></p>
				<p class="br-hours"><?php echo esc_html( BR_HOURS_TEXT ); ?></p>
				<p><a href="<?php echo esc_attr( br_phone_href() ); ?>"><?php echo esc_html( br_phone() ); ?></a></p>
				<p class="br-recording">Calls to this number are recorded. <a href="<?php echo esc_url( home_url( '/privacy-policy/' ) ); ?>">Privacy policy</a></p>
			</div>
			<div>
				<p class="br-foot-title">Roofing services</p>
				<ul>
					<li><a href="<?php echo esc_url( home_url( '/services/roof-replacement/' ) ); ?>">Roof replacement</a></li>
					<li><a href="<?php echo esc_url( home_url( '/services/roof-repair/' ) ); ?>">Roof repair</a></li>
					<li><a href="<?php echo esc_url( home_url( '/services/hail-damage/' ) ); ?>">Hail damage and insurance claims</a></li>
					<li><a href="<?php echo esc_url( home_url( '/roof-permits-licenses/' ) ); ?>">Roof permits and roofer licenses</a></li>
				</ul>
			</div>
			<div>
				<p class="br-foot-title">Service areas</p>
				<ul>
					<li><a href="<?php echo esc_url( home_url( '/' ) ); ?>">Bloomington, IL</a></li>
					<li><a href="<?php echo esc_url( home_url( '/service-areas/normal-il/' ) ); ?>">Normal, IL</a></li>
					<li><a href="<?php echo esc_url( home_url( '/service-areas/hudson-il/' ) ); ?>">Hudson, IL</a></li>
					<li><a href="<?php echo esc_url( home_url( '/service-areas/clinton-il/' ) ); ?>">Clinton, IL</a></li>
					<li><a href="<?php echo esc_url( home_url( '/service-areas/pontiac-il/' ) ); ?>">Pontiac, IL</a></li>
				</ul>
			</div>
			<div>
				<p class="br-foot-title">Quick links</p>
				<ul>
					<li><a href="<?php echo esc_url( home_url( '/faq/' ) ); ?>">Roofing questions</a></li>
					<li><a href="<?php echo esc_url( home_url( '/about/' ) ); ?>">About</a></li>
					<li><a href="<?php echo esc_url( home_url( '/contact/' ) ); ?>">Free estimate</a></li>
					<li><a href="<?php echo esc_url( home_url( '/privacy-policy/' ) ); ?>">Privacy policy</a></li>
				</ul>
			</div>
		</div>
		<p class="br-legal">&copy; <?php echo esc_html( gmdate( 'Y' ) ); ?> <?php echo esc_html( BR_NAME ); ?>. Residential roofing contractor serving Bloomington, IL.</p>
		<?php if ( '' !== BR_DISCLOSURE && is_front_page() ) : ?>
		<p class="br-disclosure"><?php echo esc_html( BR_DISCLOSURE ); ?></p>
		<?php endif; ?>
	</div>
</footer>
<script>
(function(){var b=document.querySelector('.br-toggle'),n=document.getElementById('br-nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('is-open');b.setAttribute('aria-expanded',o?'true':'false');});})();
</script>
<?php wp_footer(); ?>
</body>
</html>
