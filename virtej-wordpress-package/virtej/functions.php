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


/* Contact form: validates, throttles and emails the site admin (change the address with the virtej_contact_to filter). */
function virtej_contact_submit() {
    $back = remove_query_arg(array('sent', 'error'), wp_get_referer() ? wp_get_referer() : home_url('/contact/'));
    $go = function ($arg) use ($back) { wp_safe_redirect(add_query_arg($arg, '1', $back)); exit; };

    // Bots: a filled honeypot, or a form posted within 3 seconds of loading, gets a fake success.
    $ts = isset($_POST['ts']) ? (int) $_POST['ts'] : 0;
    if (!empty($_POST['website']) || ($ts && time() - $ts < 3)) { $go('sent'); }

    $name    = sanitize_text_field(wp_unslash($_POST['name'] ?? ''));
    $email   = sanitize_email(wp_unslash($_POST['email'] ?? ''));
    $company = sanitize_text_field(wp_unslash($_POST['company'] ?? ''));
    $country = sanitize_text_field(wp_unslash($_POST['country'] ?? ''));
    $need    = sanitize_text_field(wp_unslash($_POST['need'] ?? ''));
    $message = sanitize_textarea_field(wp_unslash($_POST['message'] ?? ''));
    if ($name === '' || !is_email($email) || strlen($message) < 5) { $go('error'); }

    $key = 'virtej_c_' . md5(isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : 'x');
    $n = (int) get_transient($key);
    if ($n >= 5) { $go('error'); }
    set_transient($key, $n + 1, HOUR_IN_SECONDS);

    $to = apply_filters('virtej_contact_to', get_option('admin_email'));
    $body = "Name: $name\nEmail: $email\nCompany: $company\nCountry: $country\nNeed: $need\n\n$message\n";
    $headers = array('Reply-To: ' . $name . ' <' . $email . '>');
    $sent = wp_mail($to, 'New enquiry from ' . $name . ' (' . $need . ')', $body, $headers);
    $go($sent ? 'sent' : 'error');
}
add_action('admin_post_nopriv_virtej_contact', 'virtej_contact_submit');
add_action('admin_post_virtej_contact', 'virtej_contact_submit');
