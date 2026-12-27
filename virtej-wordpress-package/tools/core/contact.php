<?php
/**
 * Title: Virtej contact page
 * Slug: virtej/contact
 * Description: Contact page with a working form (handled by the theme).
 * Categories: virtej
 * Inserter: false
 */
?>
<!-- wp:html -->
<section class="hero page-hero" aria-labelledby="ph-h">
  <div class="wrap hero-inner">
    <h1 id="ph-h">Tell us what you need built or who you need to hire</h1>
    <p class="lead">What happens next: we read your message, then reply with questions or a proposed plan. You see the scope and price before anything starts.</p>
  </div>
</section>

<section class="sec contact-sec" aria-label="Contact form">
  <div class="wrap contact-grid">
    <form class="cform" id="cform" method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" novalidate>
      <input type="hidden" name="action" value="virtej_contact">
      <input type="hidden" name="ts" value="" data-ts>
      <p class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></p>
      <div class="notice ok" role="status" data-ok hidden>Thanks. Your message is on its way. We will reply with questions or a proposed plan.</div>
      <div class="notice bad" role="alert" data-bad hidden>We could not send your message. Check the highlighted fields, or try again in a minute.</div>
      <div class="row2">
        <label>Name<input name="name" type="text" autocomplete="name" required></label>
        <label>Work email<input name="email" type="email" autocomplete="email" required></label>
      </div>
      <div class="row2">
        <label>Company<input name="company" type="text" autocomplete="organization"></label>
        <label>Country<input name="country" type="text" autocomplete="country-name"></label>
      </div>
      <label>What do you need?
        <select name="need">
          <option>Add engineers</option>
          <option>Build software</option>
          <option>White-label for my agency</option>
          <option>Workplace monitoring</option>
          <option>Inventory or complaint system</option>
          <option>Other</option>
        </select>
      </label>
      <label>Message<textarea name="message" rows="6" required></textarea></label>
      <button class="send" type="submit">Send message</button>
      <p class="form-note">We use your details only to reply to you. See our <a href="/privacy-policy/">privacy policy</a>.</p>
    </form>

    <aside class="contact-side">
      <figure class="ph"><img src="/wp-content/themes/virtej/assets/img/photos/contact-call.jpg" alt="A video call between colleagues on a laptop" width="700" height="875" loading="lazy"></figure>
      <div class="hours-card"><h2>Hours</h2><p>Monday to Friday, 9:00 AM to 6:00 PM PKT (UTC+5)</p></div>
      <div class="hours-card"><h2>US and Canada</h2><p>We meet by scheduled video or phone call. Contracts are signed with Virtechion Inc.</p></div>
    </aside>
  </div>
</section>

<section class="sec offices-sec" aria-labelledby="of-h">
  <div class="wrap">
    <h2 id="of-h" class="big">Our offices</h2>
    <div class="office-grid">
      <article><h3>Karachi, Pakistan</h3><p class="tag-line">Registered office</p><address>Suite 1339, Regus The Centre, 13th Floor, JS Global Capital Building, Saddar, Karachi, Pakistan</address></article>
      <article><h3>Kuala Lumpur, Malaysia</h3><address>A-28-3A, Menara UOA, 5, Jalan Bangsar Utama 1, Bangsar, 59000 Wilayah Persekutuan Kuala Lumpur, Malaysia</address></article>
      <article><h3>Humble, Texas, USA</h3><p class="tag-line">Virtechion Inc.</p><address>7423 Seabiscuit Bay Ln, Humble, TX 77338, USA</address></article>
    </div>
  </div>
</section>
<!-- /wp:html -->
