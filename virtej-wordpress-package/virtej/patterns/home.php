<?php
/**
 * Title: Virtej homepage
 * Slug: virtej/home
 * Description: Homepage: hero with live office clocks, services, solutions, process, statement, resources, closing CTA.
 * Categories: virtej
 * Inserter: false
 */
?>
<!-- wp:html -->
<section class="hero" id="hero" aria-labelledby="hero-h">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="hero-h"><span class="ln"><span>Dedicated engineers</span></span> <span class="ln"><span>and custom software,</span></span> <span class="ln"><span>delivered from Pakistan</span></span> <span class="ln"><span>and Malaysia</span></span></h1>
      <p class="lead">We place full-time engineers inside your team and build software for companies in the US, Canada, the Gulf and Southeast Asia. You run the work. We handle hiring, payroll and delivery.</p>
      <div class="actions"><a class="btn btn-signal" href="/contact-us/">Book a free call</a><a class="btn btn-line" href="#services">See services</a></div>
    </div>

    <div class="board" id="board" aria-label="Office working hours, 9 AM to 6 PM local time">
      <div class="board-head">
        <h2>Who is at their desk</h2>
        <button type="button" class="board-now" data-now>Back to now</button>
      </div>
      <p class="board-status" data-status aria-live="polite">Loading office hours</p>
      <div class="rows" data-rows>
        <div class="row" data-city="Houston" data-tz="America/Chicago" data-name="Humble, Texas"></div>
        <div class="row" data-city="Karachi" data-tz="Asia/Karachi" data-name="Karachi"></div>
        <div class="row" data-city="Kuala Lumpur" data-tz="Asia/Kuala_Lumpur" data-name="Kuala Lumpur"></div>
      </div>
      <div class="axis" aria-hidden="true"><span>0:00 UTC</span><span>6:00</span><span>12:00</span><span>18:00</span><span>24:00</span></div>
      <p class="board-note">Drag across the bars to move the clock. Shaded blocks are 9 AM to 6 PM local time.</p>
    </div>
  </div>
</section>

<section class="sec services" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    <h2 id="svc-h">What you can hire us for</h2>
    <ul class="acc" data-acc>
      <li class="open">
        <button type="button" aria-expanded="true"><span class="acc-t">Staff augmentation</span><span class="acc-i" aria-hidden="true"></span></button>
        <div class="acc-b"><div><p>Engineers who join your team, your tools and your stand-ups. You set the priorities. We handle recruiting, payroll and equipment, and you pay month to month.</p><a class="more" href="/staff-augmentation/">How staff augmentation works</a></div></div>
      </li>
      <li>
        <button type="button" aria-expanded="false"><span class="acc-t">White-label development</span><span class="acc-i" aria-hidden="true"></span></button>
        <div class="acc-b"><div><p>For agencies and consultancies. We build under your name, so your client sees your brand, your process and your project manager.</p><a class="more" href="/white-label/">How white-label works</a></div></div>
      </li>
      <li>
        <button type="button" aria-expanded="false"><span class="acc-t">Custom software</span><span class="acc-i" aria-hidden="true"></span></button>
        <div class="acc-b"><div><p>Web apps, client portals and mobile apps, scoped and built end to end by one team that stays on after launch.</p><a class="more" href="/custom-software-development/">What we build</a></div></div>
      </li>
      <li>
        <button type="button" aria-expanded="false"><span class="acc-t">Tech placement</span><span class="acc-i" aria-hidden="true"></span></button>
        <div class="acc-b"><div><p>Permanent hires for tech teams in Malaysia and Southeast Asia, from a recruiter who understands the work.</p><a class="more" href="/tech-placement/">How placement works</a></div></div>
      </li>
    </ul>
  </div>
</section>

<section class="solutions" aria-labelledby="sol-h">
  <div class="wrap">
    <h2 id="sol-h">Systems we have already built</h2>
    <p class="sol-lead">When an off-the-shelf tool doesn't fit, we start from one of these and change it to match how you work.</p>
  </div>
  <div class="wrap panels">
    <article class="panel" data-panel>
      <div class="panel-copy"><h3>Inventory management</h3><p>Track stock, suppliers and orders in one place, across branches and warehouses.</p><a class="more more-light" href="/solutions/inventory-management-system/">See the system</a></div>
      <div class="viz viz-stock" aria-hidden="true">
        <div class="vrow"><i>Cable, Cat6</i><b style="--w:82%"></b><em>412</em></div>
        <div class="vrow"><i>Router, AX3000</i><b style="--w:34%" class="low"></b><em>17</em></div>
        <div class="vrow"><i>Switch, 24-port</i><b style="--w:61%"></b><em>96</em></div>
        <div class="vrow"><i>UPS, 1500VA</i><b style="--w:12%" class="low"></b><em>6</em></div>
      </div>
    </article>
    <article class="panel" data-panel>
      <div class="panel-copy"><h3>Complaint management</h3><p>Log, route and close customer complaints, with an owner and a deadline on every one.</p><a class="more more-light" href="/solutions/complaint-management-system/">See the system</a></div>
      <div class="viz viz-flow" aria-hidden="true">
        <span class="stage">Logged</span><span class="stage">Assigned</span><span class="stage on">In progress</span><span class="stage">Closed</span>
        <div class="dot"></div>
      </div>
    </article>
    <article class="panel" data-panel>
      <div class="panel-copy"><h3>Workplace monitoring</h3><p>Policy-based activity and productivity reports that staff know about. Not covert, and not a replacement for management.</p><a class="more more-light" href="/solutions/workplace-monitoring/">See the system</a></div>
      <div class="viz viz-bars" aria-hidden="true"><i style="--h:42%"></i><i style="--h:68%"></i><i style="--h:55%"></i><i style="--h:84%"></i><i style="--h:63%"></i><i style="--h:92%"></i><i style="--h:48%"></i></div>
    </article>
  </div>
</section>

<section class="sec process" aria-labelledby="pr-h">
  <div class="wrap">
    <h2 id="pr-h">From first call to first commit</h2>
    <ol class="steps">
      <li><h3>Free 30-minute call</h3><p>Tell us the project or the role. We tell you if we are the right fit, and if we aren't, we say so.</p></li>
      <li><h3>Scope and price in writing</h3><p>You get the team, hours, price and notice terms on paper before anyone starts.</p></li>
      <li><h3>Your engineers start</h3><p>They join your tools and stand-ups, on working hours we agree up front.</p></li>
      <li><h3>Change the team as needed</h3><p>Add seats or release them on the notice terms you agreed. No recruiter fees.</p></li>
    </ol>
  </div>
</section>

<section class="statement" aria-labelledby="st-h">
  <div class="wrap">
    <h2 id="st-h" class="sr">About Virtej</h2>
    <p class="scrub" data-scrub>We are a small engineering company registered in Karachi, with offices in Kuala Lumpur and Humble, Texas. We put scope, price and notice terms in writing before work starts, and we tell you on the first call what we can't do.</p>
    <a class="btn btn-ink" href="/about-us/">About Virtej</a>
  </div>
</section>

<section class="sec resources" aria-labelledby="rs-h">
  <div class="wrap">
    <h2 id="rs-h">Plain answers on hiring and building offshore</h2>
    <ul class="posts">
      <li><a href="/blog/what-is-staff-augmentation/"><h3>What is staff augmentation, and when does it fit?</h3><span class="read">Read the guide</span></a></li>
      <li><a href="/blog/white-label-development-for-agencies/"><h3>White-label development: how agencies use it</h3><span class="read">Read the guide</span></a></li>
      <li><a href="/blog/hire-dedicated-developers/"><h3>How to hire dedicated developers without a recruiter</h3><span class="read">Read the guide</span></a></li>
    </ul>
  </div>
</section>

<section class="closing" aria-labelledby="cl-h">
  <div class="wrap">
    <h2 id="cl-h">Tell us what you need to build.</h2>
    <p>Book a free 30-minute call. Bring the project, the role or the problem, and leave with a plan and a price range you can check.</p>
    <a class="btn btn-signal btn-xl" href="/contact-us/">Book a free call</a>
  </div>
</section>
<!-- /wp:html -->
