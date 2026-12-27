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
