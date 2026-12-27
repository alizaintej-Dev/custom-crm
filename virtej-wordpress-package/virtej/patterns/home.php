<?php
/**
 * Title: Virtej homepage
 * Slug: virtej/home
 * Description: Homepage: team builder hero, ways to work with us, systems tabs, written terms, resources, closing CTA.
 * Categories: virtej
 * Inserter: false
 */
?>
<!-- wp:html -->
<section class="hero" aria-labelledby="hero-h">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="hero-h">Dedicated engineers and custom software for growing teams</h1>
      <p class="lead">Need more hands on your product, a team to build under your brand, or someone to build the whole thing? Pick what you need and see the team we would put together.</p>
      <ul class="ticks"><li>Free 30-minute call, no obligation</li><li>Scope and price in writing before you commit</li></ul>
    </div>

    <form class="builder" id="builder" aria-labelledby="bd-h" novalidate>
      <h2 id="bd-h">Build your team</h2>
      <div class="modes" role="tablist" aria-label="What do you need?">
        <button type="button" role="tab" aria-selected="true" data-mode="augment">Add engineers to my team</button>
        <button type="button" role="tab" aria-selected="false" data-mode="white">Build for my clients</button>
        <button type="button" role="tab" aria-selected="false" data-mode="product">Build me a product</button>
      </div>
      <p class="mode-note" data-note aria-live="polite"></p>
      <div class="chips" data-chips role="group" aria-label="Roles you need"></div>
      <div class="team" aria-live="polite">
        <p class="team-h">Your team</p>
        <ul class="seats" data-seats></ul>
        <p class="team-sum" data-sum></p>
      </div>
      <a class="go-btn" data-go href="/contact-us/">Book a free call about this team</a>
    </form>
  </div>
</section>

<section class="sec ways" aria-labelledby="w-h">
  <div class="wrap">
    <h2 id="w-h" class="big">Three ways to work with us</h2>
    <div class="bento">
      <a class="tile t-aug" href="/staff-augmentation/">
        <h3>Staff augmentation</h3>
        <p>Engineers join your team, your tools and your stand-ups. You set the priorities. We handle recruiting, payroll and equipment.</p>
        <div class="art art-aug" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
      </a>
      <a class="tile t-white" href="/white-label/">
        <h3>White-label development</h3>
        <p>For agencies. We build under your name, so your client sees your brand and your project manager.</p>
        <div class="art art-white" aria-hidden="true"><span>Your brand</span></div>
      </a>
      <a class="tile t-custom" href="/custom-software-development/">
        <h3>Custom software</h3>
        <p>Web apps, client portals and mobile apps, scoped and built end to end by a team that stays on after launch.</p>
        <div class="art art-custom" aria-hidden="true"><b></b><b></b><b></b></div>
      </a>
      <a class="tile t-place" href="/tech-placement/">
        <h3>Tech placement</h3>
        <p>Permanent hires for tech teams in Malaysia and Southeast Asia.</p>
      </a>
    </div>
  </div>
</section>

<section class="sec systems" aria-labelledby="s-h">
  <div class="wrap">
    <h2 id="s-h" class="big">Systems we have already built</h2>
    <p class="sec-lead">When an off-the-shelf tool doesn't fit, we start from one of these and change it to match how you work.</p>
    <div class="stabs" role="tablist" aria-label="Systems">
      <button type="button" role="tab" aria-selected="true" data-sys="inv">Inventory</button>
      <button type="button" role="tab" aria-selected="false" data-sys="cmp">Complaints</button>
      <button type="button" role="tab" aria-selected="false" data-sys="mon">Monitoring</button>
    </div>
    <div class="window" data-win>
      <div class="chrome" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="sys on" data-pane="inv">
        <div class="sys-copy"><h3>Inventory management system</h3><p>Track stock, suppliers and orders in one place across branches and warehouses.</p><a class="link" href="/solutions/inventory-management-system/">See the system</a></div>
        <div class="mock mock-inv" aria-hidden="true">
          <div class="mr head"><span>Item</span><span>Stock</span><span></span></div>
          <div class="mr"><span>Cable, Cat6</span><span>412</span><b style="--w:82%"></b></div>
          <div class="mr"><span>Router, AX3000</span><span>17</span><b class="low" style="--w:18%"></b></div>
          <div class="mr"><span>Switch, 24-port</span><span>96</span><b style="--w:60%"></b></div>
          <div class="mr"><span>UPS, 1500VA</span><span>6</span><b class="low" style="--w:9%"></b></div>
        </div>
      </div>
      <div class="sys" data-pane="cmp">
        <div class="sys-copy"><h3>Complaint management system</h3><p>Log, route and close customer complaints, with an owner and a deadline on every one.</p><a class="link" href="/solutions/complaint-management-system/">See the system</a></div>
        <div class="mock mock-cmp" aria-hidden="true">
          <div class="col"><h4>Logged</h4><div class="card c1">Late delivery</div><div class="card c2">Wrong invoice</div></div>
          <div class="col"><h4>In progress</h4><div class="card c3">Damaged item</div></div>
          <div class="col"><h4>Closed</h4><div class="card c4">Refund issued</div></div>
        </div>
      </div>
      <div class="sys" data-pane="mon">
        <div class="sys-copy"><h3>Workplace monitoring</h3><p>Policy-based activity and productivity reports that staff know about. Not covert, and not a replacement for management.</p><a class="link" href="/solutions/workplace-monitoring/">See the system</a></div>
        <div class="mock mock-mon" aria-hidden="true">
          <svg viewBox="0 0 320 160" preserveAspectRatio="none"><path class="area" d="M0 120 L40 96 L80 108 L120 64 L160 80 L200 40 L240 56 L280 24 L320 36 L320 160 L0 160Z"/><path class="line" d="M0 120 L40 96 L80 108 L120 64 L160 80 L200 40 L240 56 L280 24 L320 36"/></svg>
          <p>Active time by day</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec terms" aria-labelledby="t-h">
  <div class="wrap terms-grid">
    <div><h2 id="t-h" class="big">In writing before we start</h2><p class="sec-lead">No surprises after the first invoice. Every engagement starts with a one-page agreement that covers:</p></div>
    <ul class="checks" data-checks>
      <li><span class="bx" aria-hidden="true"></span>What we will build or who we will place</li>
      <li><span class="bx" aria-hidden="true"></span>Price, and how and when you are billed</li>
      <li><span class="bx" aria-hidden="true"></span>Working hours and public holidays</li>
      <li><span class="bx" aria-hidden="true"></span>Notice terms to add or release people</li>
      <li><span class="bx" aria-hidden="true"></span>Who owns the finished work</li>
    </ul>
  </div>
</section>

<section class="sec resources" aria-labelledby="r-h">
  <div class="wrap">
    <h2 id="r-h" class="big">Plain answers before you decide</h2>
    <div class="posts">
      <a href="/blog/what-is-staff-augmentation/"><span class="pg">Guide</span><h3>What is staff augmentation, and when does it fit?</h3></a>
      <a href="/blog/white-label-development-for-agencies/"><span class="pg">Guide</span><h3>White-label development: how agencies use it</h3></a>
      <a href="/blog/hire-dedicated-developers/"><span class="pg">Guide</span><h3>How to hire dedicated developers without a recruiter</h3></a>
    </div>
  </div>
</section>

<section class="closing" aria-labelledby="c-h">
  <div class="marquee" aria-hidden="true"><div><span>Let's build it</span><span>Let's build it</span><span>Let's build it</span><span>Let's build it</span></div></div>
  <div class="wrap closing-in">
    <h2 id="c-h">Tell us what you need to build.</h2>
    <a class="big-btn" href="/contact-us/">Book a free 30-minute call</a>
  </div>
</section>
<!-- /wp:html -->
