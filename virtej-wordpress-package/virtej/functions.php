<?php
add_action('after_setup_theme', function () {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('responsive-embeds');
});

add_action('wp_enqueue_scripts', function () {
    $u = get_template_directory_uri();
    $v = wp_get_theme()->get('Version');
    wp_enqueue_style('virtej', $u . '/assets/css/site.css', [], $v);
    wp_enqueue_script('virtej', $u . '/assets/js/site.js', [], $v, ['strategy' => 'defer', 'in_footer' => true]);
});

add_action('init', function () {
    register_block_pattern_category('virtej', ['label' => 'Virtej']);
});


/* The contact form is a Fluent Forms form (shortcode in the Contact page). Field list and settings: fluent-forms-contact-form.md in the package. */


/* Site-wide schema: Organization and WebSite, printed once on the front page. Email, phone, logo and sameAs links are left out until confirmed:
   add them in the arrays below, or through the virtej_organization_schema filter. */
add_action('wp_head', function () {
    if (!is_front_page()) return;
    $site = 'https://virtejtechnologies.com';
    $addr = function ($street, $city, $region, $postal, $country) {
        return ['@type' => 'PostalAddress', 'streetAddress' => $street, 'addressLocality' => $city, 'addressRegion' => $region, 'postalCode' => $postal, 'addressCountry' => $country];
    };
    $org = [
        '@type' => 'Organization', '@id' => $site . '/#organization', 'name' => 'Virtej Technologies', 'url' => $site . '/',
        'description' => 'Virtej Technologies supplies dedicated software engineers and builds custom software from Karachi, Pakistan and Kuala Lumpur, Malaysia.',
        'logo' => get_template_directory_uri() . '/assets/img/virtej-logo.png',
        'address' => $addr('Suite 1339, Regus The Centre, 13th Floor, JS Global Capital Building, Saddar', 'Karachi', '', '', 'PK'),
        'location' => [
            ['@type' => 'Place', 'name' => 'Karachi office (registered office)', 'address' => $addr('Suite 1339, Regus The Centre, 13th Floor, JS Global Capital Building, Saddar', 'Karachi', '', '', 'PK')],
            ['@type' => 'Place', 'name' => 'Kuala Lumpur office', 'address' => $addr('A-28-3A, Menara UOA, 5, Jalan Bangsar Utama 1, Bangsar', 'Kuala Lumpur', 'Wilayah Persekutuan Kuala Lumpur', '59000', 'MY')],
            ['@type' => 'Place', 'name' => 'Humble, Texas (Virtechion Inc.)', 'address' => $addr('7423 Seabiscuit Bay Ln', 'Humble', 'TX', '77338', 'US')],
        ],
        'areaServed' => ['United States', 'Canada', 'United Kingdom', 'Malaysia', 'Singapore', 'United Arab Emirates', 'Pakistan', 'Australia', 'New Zealand', 'Germany', 'Netherlands', 'Spain'],
    ];
    $web = ['@type' => 'WebSite', '@id' => $site . '/#website', 'url' => $site . '/', 'name' => 'Virtej Technologies', 'publisher' => ['@id' => $site . '/#organization'], 'inLanguage' => 'en'];
    $graph = apply_filters('virtej_organization_schema', ['@context' => 'https://schema.org', '@graph' => [$org, $web]]);
    echo '<script type="application/ld+json">' . wp_json_encode($graph, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . "</script>\n";
}, 5);

/* Rank Math prints its own Organization and WebSite on the front page. Drop them so the two do not conflict (safe if the keys differ). */
add_filter('rank_math/json_ld', function ($data) {
    if (is_front_page()) { unset($data['publisher'], $data['WebSite'], $data['website']); }
    return $data;
}, 99);

/* Pages in German, Dutch and Spanish carry their own language tag on the <html> element. */
add_filter('language_attributes', function ($out) {
    $path = isset($_SERVER['REQUEST_URI']) ? strtok($_SERVER['REQUEST_URI'], '?') : '';
    foreach (array('/de/' => 'de-DE', '/nl/' => 'nl-NL', '/es/' => 'es-ES') as $prefix => $tag) {
        if (strpos($path, $prefix) === 0) { return preg_replace('/lang="[^"]*"/', 'lang="' . $tag . '"', $out); }
    }
    return $out;
});

/* [virtej_posts count="12"]: lists the newest posts as cards, the first one larger. Used on the Resources page. */
add_shortcode('virtej_posts', function ($atts) {
    $a = shortcode_atts(array('count' => 12), $atts);
    $q = new WP_Query(array('post_type' => 'post', 'post_status' => 'publish', 'posts_per_page' => (int) $a['count'], 'ignore_sticky_posts' => true));
    ob_start();
    if ($q->have_posts()) {
        echo '<div class="rs-grid">';
        $n = 0;
        while ($q->have_posts()) {
            $q->the_post();
            $cats = get_the_category();
            $cat = $cats ? $cats[0] : null;
            $desc = get_post_meta(get_the_ID(), 'rank_math_description', true);
            if (!$desc) { $desc = wp_trim_words(get_the_excerpt(), 28); }
            printf('<a class="rs-card%s cat-%s" href="%s"><span class="rs-cat">%s</span><h3>%s</h3><p>%s</p><span class="read">Read the guide</span></a>',
                $n === 0 ? ' rs-feature' : '', esc_attr($cat ? $cat->slug : 'guide'), esc_url(get_permalink()), esc_html($cat ? $cat->name : 'Guide'), esc_html(get_the_title()), esc_html($desc));
            $n++;
        }
        echo '</div>';
    } else {
        echo '<p>New guides are on the way.</p>';
    }
    wp_reset_postdata();
    return ob_get_clean();
});

/* Placeholder logo mark used as the browser tab icon. Replace with the final favicon when it is ready. */
add_action('wp_head', function () {
    echo '<link rel="icon" href="' . esc_url(get_template_directory_uri() . '/assets/img/virtej-mark.svg') . '" type="image/svg+xml">' . "\n";
}, 1);
