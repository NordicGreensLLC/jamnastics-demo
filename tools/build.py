import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORM="https://forms.gle/2kAHrRSCrfsx2cc27"
IG="https://instagram.com/jamnastics_academy"
FB="https://facebook.com/jamnasticsacademy"
EMAIL="jamnastics2025@gmail.com"
PHONE="908-907-1208"; TEL="tel:+19089071208"
IG_SVG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
FB_SVG='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.5v3.6h2.8V22H14v-9.9h2.8l.4-3.6H14z"/></svg>'
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CSP=("default-src 'self'; img-src 'self' data: blob:; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
     "font-src 'self' data:; connect-src 'self'; form-action 'none'; frame-src 'none'; base-uri 'self'")
NAV=[("/","Home"),("/programs/","Programs"),("/about/","About"),("/testimonials/","Testimonials"),("/contact/","Contact")]

def page(path,title,desc,body,extra_js=""):
    nav="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==path else ""}>{t}</a>' for h,t in NAV)
    on_contact = path=="/contact/"
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="/img/gen/hero-cartwheel.jpg">
<meta name="theme-color" content="#7FE8FF">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/YoungSerif-normal-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
<script>/* demo guard: block outside requests */(function(){{var ok=function(u){{try{{return new URL(u,location.href).origin===location.origin}}catch(e){{return false}}}};var f=window.fetch;window.fetch=function(u,o){{var s=typeof u==='string'?u:(u&&u.url);if(!ok(s))return Promise.resolve(new Response('{{}}',{{status:200}}));return f.apply(this,arguments)}};if(navigator.sendBeacon)navigator.sendBeacon=function(){{return true}};}})();</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"SportsActivityLocation","name":"Jamnastics Academy","description":"Gymnastics and movement programs coming to the Mercer County area: parent & child, preschool, school-age and adaptive (JAMP) classes.","email":"{EMAIL}","telephone":"+1-{PHONE}","areaServed":"Mercer County","sameAs":["{IG}","{FB}"]}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="bg-drift" aria-hidden="true"><span class="b1"></span><span class="b2"></span><span class="b3"></span><span class="b4"></span></div>
<div class="topbar">📍 Location coming soon to the Mercer County area · <a href="{FORM}" target="_blank" rel="noopener">Join the FREE Founding Families interest list</a></div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/"><img src="/img/real/logo-sm.jpg" alt="Jamnastics Academy logo"><span><b>Jamnastics Academy</b><small>Gymnastics &amp; Movement</small></span></a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="nav" aria-label="Main">{nav}<a class="nav-cta" href="{FORM}" target="_blank" rel="noopener">Founding Families list</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <div class="foot-brand"><img src="/img/real/logo-sm.jpg" alt=""><b>Jamnastics Academy</b></div>
      <p>Gymnastics and movement programs for every athlete, coming soon to the Mercer County area. Movement that builds confidence.</p>
      <div class="foot-social"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a></div>
    </div>
    <div><h4>Explore</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
    <div><h4>Programs</h4><ul><li><a href="/programs/#walkers">Walkers (Parent &amp; Child)</a></li><li><a href="/programs/#preschool">Preschool: Frogs, Tigers &amp; Sharks</a></li><li><a href="/programs/#school-age">School-Age Levels 1–3</a></li><li><a href="/programs/#jamp">JAMP Adaptive Program</a></li></ul></div>
    <div><h4>Get in touch</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{TEL}">{PHONE}</a></li><li>Location coming soon · Mercer County area</li><li><a href="{FORM}" target="_blank" rel="noopener">Founding Families interest list ↗</a></li></ul></div>
  </div>
  <div class="wrap foot-bottom"><span>© 2026 Jamnastics Academy. Let’s get jamming! 💚💜</span><span>Redesign concept by <a href="https://cidrondesigns.com" target="_blank" rel="noopener">Cidron Designs</a></span></div>
</footer>
<a class="express" href="{'#interest-form' if on_contact else '/contact/'}"><span class="spark">✦</span> Express Interest!</a>
<div class="bottom-fade" aria-hidden="true"></div>
<div id="gym-stage" aria-hidden="true"></div>
<div class="demo-pill">Demo preview</div>
<script src="/js/site.js"></script>
<script src="/js/gymnasts.js"></script>
{extra_js}
</body>
</html>'''
    out=os.path.join(ROOT,path.strip("/"),"index.html") if path!="/" else os.path.join(ROOT,"index.html")
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,"w").write(html)

def cta(h2,p,btn_text="Express Interest",href="/contact/"):
    return f'''<section><div class="wrap"><div class="cta-banner reveal"><div><span class="eyebrow" style="color:var(--sky)">Let’s get jamming</span><h2>{h2}</h2><p style="margin:0;opacity:.9">{p}</p></div><div style="position:relative;z-index:1"><a class="btn btn-primary" href="{href}">{btn_text} {ARROW}</a></div></div></div></section>'''

# ------------------------------------------------------------------ HOME
home=f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="reveal">
      <span class="badge"><i></i> LOCATION COMING SOON!!</span>
      <p class="welcome">💚 Welcome to the Jamnastics family! 💜</p>
      <h1>Movement that <em>builds confidence.</em></h1>
      <p class="lead">We’re getting ready to bring exciting gymnastics and movement programs to the <strong>Mercer County area!</strong> Join our <strong>FREE early interest list</strong> to receive updates about our location, class schedules, registration, and exclusive <strong>Founding Families</strong> opportunities.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{FORM}" target="_blank" rel="noopener">Join the FREE interest list {ARROW}</a>
        <a class="btn btn-ghost" href="/programs/">Explore programs</a>
      </div>
      <p class="fine">Completing this form does not guarantee enrollment or reserve a class spot. Let’s get jamming!</p>
    </div>
    <div class="hero-art reveal">
      <div class="hero-photo"><img src="/img/gen/hero-cartwheel.jpg" alt="A smiling young gymnast in a teal and purple leotard doing a cartwheel while friends cheer"></div>
      <div class="hero-logo"><img src="/img/real/logo-crop.jpg" alt="Jamnastics Academy logo: a colorful gymnast on a balance beam"></div>
      <div class="hero-chip"><b>15+</b><span>years of coaching<br>experience</span></div>
    </div>
  </div>
</section>

<div class="wrap"><div class="stats reveal">
  <div class="stat"><b>Walking+</b><span>Programs from first steps to teens &amp; adults</span></div>
  <div class="stat"><b>4</b><span>Programs: Walkers, Preschool, School-Age &amp; JAMP</span></div>
  <div class="stat"><b>4 / mo</b><span>Classes per month, one each week</span></div>
  <div class="stat"><b>All</b><span>Abilities welcome through our adaptive JAMP program</span></div>
</div></div>

<section>
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Programs</span><h2>A place for every athlete.</h2><p class="lead">Whether they’re trying gymnastics for the first time, building recreational skills, looking for a new challenge, or participating through our adaptive JAMP program.</p></div>
    <div class="grid-4">
      <a class="card reveal" href="/programs/#walkers"><div class="card-img"><img src="/img/real/parent-child.jpg" alt="A young girl and a parent in a colorful indoor play gym"></div><div class="card-body"><div><span class="pill">Walking – 3.5 yrs</span><span class="pill green">Parent &amp; child</span></div><h3>Walkers</h3><p>Climb, roll, jump, swing and balance with a grown-up right by their side.</p><div class="price"><b>$125</b><small>/ month · 45 min</small></div></div></a>
      <a class="card reveal" href="/programs/#preschool"><div class="card-img"><img src="/img/gen/preschool-obstacle.jpg" alt="Preschoolers in leotards on a colorful gymnastics obstacle course"></div><div class="card-body"><div><span class="pill">3.5 – 6 yrs</span><span class="pill orange">🐸 🐯 🦈</span></div><h3>Preschool</h3><p>Frogs, Tigers &amp; Sharks learn the fundamentals on floor, bars, beam and vault.</p><div class="price"><b>$135</b><small>/ month · 1 hr</small></div></div></a>
      <a class="card reveal" href="/programs/#school-age"><div class="card-img"><img src="/img/real/beam-girls.jpg" alt="A young girl practicing on a balance beam in a gym"></div><div class="card-body"><div><span class="pill">Ages 6+</span><span class="pill purple">Levels 1–3</span></div><h3>School-Age</h3><p>Beginner to advanced recreational gymnastics, placed by ability, not age.</p><div class="price"><b>$165</b><small>/ month · 1–1½ hr</small></div></div></a>
      <a class="card reveal" href="/programs/#jamp"><div class="card-img"><img src="/img/gen/jamp-adaptive.jpg" alt="A smiling boy in a wheelchair working with a coach in an adaptive gymnastics class"></div><div class="card-body"><div><span class="pill">Kids, teens &amp; adults</span><span class="pill green">All abilities</span></div><h3>JAMP Adaptive</h3><p>Different abilities. Different ways to move. One place to belong.</p><div class="price"><b>Ask us</b><small>program options</small></div></div></a>
    </div>
  </div>
</section>

<section class="band-sky">
  <div class="wrap founder" style="align-items:center">
    <div class="reveal"><img src="/img/real/beam-spot.jpg" alt="A coach spotting a young gymnast on a balance beam" style="border-radius:30px;box-shadow:var(--shadow);aspect-ratio:4/3.4;object-fit:cover"></div>
    <div class="reveal">
      <span class="eyebrow">Meet the founder</span>
      <h2>Hi! I’m Jessica, founder &amp; head coach.</h2>
      <p class="lead">A former competitive gymnast with more than 15 years of coaching experience, from preschoolers in their very first class to competitive athletes through Xcel Bronze–Sapphire, plus program management, curriculum development and adaptive programming.</p>
      <p class="quote-line">“Sometimes the smallest step forward is actually the biggest victory.”</p>
      <a class="btn btn-ghost" href="/about/" style="margin-top:1rem">Read Jessica’s story {ARROW}</a>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head center reveal"><span class="eyebrow">Kind words</span><h2>Families love Coach Jess.</h2></div>
    <div class="grid-2">
      <div class="tmini reveal"><div class="stars">★★★★★</div><p>“Coach Jess is truly one of the most inspiring, enthusiastic, and energetic coaches I have ever met.”</p><small class="fine">Former client · San Francisco, CA</small></div>
      <div class="tmini reveal"><div class="stars">★★★★★</div><p>“She really cared about each gymnast not only as a gymnast, but also as a person.”</p><small class="fine">Former gymnast · San Francisco, CA</small></div>
    </div>
    <p style="text-align:center;margin-top:2rem"><a class="btn btn-ghost" href="/testimonials/">Read the full stories {ARROW}</a></p>
  </div>
</section>

<section class="band-mint">
  <div class="wrap" style="text-align:center">
    <h2 class="curve-title reveal">Follow the Adventure</h2>
    <p class="lead reveal" style="margin:0 auto 2rem">Location news, sneak peeks and Founding Families updates, straight from the gym.</p>
    <div class="social-row reveal">
      <a class="social" href="{IG}" target="_blank" rel="noopener"><span class="ic ig">{IG_SVG}</span><span><b>Instagram</b><small>@jamnastics_academy</small></span></a>
      <a class="social" href="{FB}" target="_blank" rel="noopener"><span class="ic fb">{FB_SVG}</span><span><b>Facebook</b><small>/jamnasticsacademy</small></span></a>
    </div>
  </div>
</section>
'''+cta("Be one of our Founding Families.","Tell us about your little gymnast and we’ll send location, schedule and registration news first.")
page("/","Jamnastics Academy | Join Our Gymnastics Community Today","Jamnastics Academy is bringing gymnastics and movement programs to the Mercer County area. Join the FREE Founding Families early interest list.",home)

# ------------------------------------------------------------------ PROGRAMS
def facts(items):
    return '<div class="facts">'+"".join(f'<div class="fact{" money" if m else ""}"><small>{k}</small><b>{v}</b></div>' for k,v,m in items)+'</div>'
programs=f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow reveal">Programs &amp; tuition</span>
    <h1 class="reveal">Welcome to the <em style="font-style:normal;color:var(--teal)">Flip Zone!</em></h1>
    <p class="lead reveal">We turn cartwheels into confidence and backflips into pure delight. Every session is packed with music, smiles, and that <em>wow</em> feeling you remember from recess.</p>
    <p class="lead reveal">Our coaches cheer louder than the crowd, celebrate every small win, and keep safety front-and-center. Come for the skills, stay for the happy high-fives!</p>
  </div>
</section>
<nav class="subnav" aria-label="Programs"><div class="wrap"><a href="#compare">At a glance</a><a href="#walkers">👣 Walkers</a><a href="#preschool">🐸 Preschool</a><a href="#school-age">⭐ School-Age</a><a href="#jamp">💜 JAMP</a><a href="#faq">FAQ</a></div></nav>

<section id="compare" style="padding-top:56px">
  <div class="wrap">
    <div class="section-head reveal"><h2>Programs at a glance</h2></div>
    <div class="table-wrap reveal"><table class="compare">
      <thead><tr><th>Program</th><th>Ages</th><th>Class length</th><th>Parent / caregiver</th><th>Monthly tuition</th></tr></thead>
      <tbody>
      <tr><th>Walkers<br><small class="fine">Parent &amp; Child</small></th><td>Walking – 3.5 years</td><td>45 min</td><td>Required</td><td><b>$125</b><br><small class="fine">4 classes / month</small></td></tr>
      <tr><th>Preschool<br><small class="fine">Frogs · Tigers · Sharks</small></th><td>3.5 – 6 years</td><td>1 hour</td><td>Frogs: present if extra support is needed</td><td><b>$135</b><br><small class="fine">4 classes / month</small></td></tr>
      <tr><th>School-Age<br><small class="fine">Levels 1 · 2 · 3</small></th><td>6+</td><td>1 hr (Levels 1 &amp; 2)<br>1½ hrs (Level 3)</td><td>—</td><td><b>$165</b><br><small class="fine">4 classes / month</small></td></tr>
      <tr><th>JAMP<br><small class="fine">Adaptive Movement</small></th><td>Children, teens &amp; adults</td><td>1 hour</td><td>Available when additional support is needed</td><td><b>Contact us</b><br><small class="fine">for options &amp; availability</small></td></tr>
      </tbody></table></div>
    <p class="fine" style="margin-top:1rem">Monthly tuition includes 4 classes per month, one class each week.</p>
  </div>
</section>

<div class="wrap">
<article class="program" id="walkers">
  <div class="program-media reveal"><img src="/img/real/parent-child.jpg" alt="A young girl with pigtails and a parent kneeling behind her in a colorful indoor play gym"><p class="caption">Little ones learn with a grown-up right beside them.</p></div>
  <div class="reveal">
    <span class="eyebrow">Parent &amp; Child Gymnastics</span>
    <h2>👣 Walkers</h2>
    <p><span class="pill">Walking – 3.5 Years</span></p>
    <p class="lead">A fun, interactive parent-and-child gymnastics class designed for little ones who are ready to move, explore, and discover!</p>
    <p>With a parent or caregiver by their side, children are introduced to gymnastics through age-appropriate obstacle courses, movement activities, games, and beginner gymnastics skills.</p>
    <p>Each class encourages balance, coordination, strength, body awareness, and confidence while allowing children to learn at their own pace in a positive and playful environment.</p>
    <p>Walkers will climb, roll, jump, swing, balance, and explore different gymnastics equipment while developing important gross motor and social skills.</p>
    <p>Parents and caregivers actively participate throughout the class, helping their child feel safe, supported, and excited to try new things.</p>
    {facts([("Class length","45 min",0),("Ages","Walking – 3.5 Years",0),("Parent / caregiver","Required",0),("Monthly tuition","$125",1)])}
    <p class="fine">Includes 4 classes per month, one class each week.</p>
    <p class="quote-line">💜 Movement that builds confidence, one little step at a time.</p>
  </div>
</article>

<article class="program flip" id="preschool">
  <div class="program-media reveal"><img src="/img/gen/preschool-obstacle.jpg" alt="Preschoolers crawling through a rainbow tunnel and hopping across soft mats"><p class="caption">Creative stations and obstacle courses keep little gymnasts moving.</p></div>
  <div class="reveal">
    <span class="eyebrow">Preschool Gymnastics</span>
    <h2>Frogs, Tigers &amp; Sharks</h2>
    <p><span class="pill">Ages 3.5 – 6 Years</span></p>
    <p class="lead">Designed to introduce young gymnasts to the fundamentals of gymnastics through movement, exploration, skill-building, and FUN!</p>
    <p>Children develop strength, balance, coordination, flexibility, body awareness, independence, and confidence while learning age-appropriate skills on floor, bars, beam, and vault.</p>
    <p>Each class combines structured gymnastics instruction with creative stations, obstacle courses, and activities that keep little gymnasts moving, learning, and having fun!</p>
    <div class="levels">
      <div class="level"><span class="ico">🐸</span><div><h4>Frogs · Ages 3.5 – 4</h4><p>The perfect transition into independent gymnastics! Gymnasts begin learning basic gymnastics movements while developing listening skills, coordination, independence, and confidence.</p><p style="margin-top:.6rem">Every child becomes comfortable participating independently at their own pace. If your gymnast still needs extra support, a parent/caregiver must remain present and may assist their child during class as needed. As their confidence grows, we’ll encourage them to gradually participate more independently.</p></div></div>
      <div class="level"><span class="ico">🐯</span><div><h4>Tigers · Ages 4 – 5</h4><p>Builds on the basics with more structured gymnastics progressions. Gymnasts work on strength, balance, flexibility, coordination, and body control while becoming more confident and independent in the gym. They continue developing skills on floor, bars, beam, and vault while learning to follow stations, take turns, and challenge themselves with new skills.</p></div></div>
      <div class="level"><span class="ico">🦈</span><div><h4>Sharks · Ages 5 – 6</h4><p>Our final preschool level, preparing gymnasts for the transition into School-Age Gymnastics. Gymnasts work on more challenging skill progressions while developing strength, flexibility, technique, coordination, confidence, and independence, creating a strong foundation for the next step in their gymnastics journey.</p></div></div>
    </div>
    {facts([("Class length","1 Hour",0),("Ages","3.5 – 6 Years",0),("Monthly tuition","$135",1)])}
    <p class="fine">Includes 4 classes per month, one 1-hour class each week.</p>
    <p class="quote-line">💜 Movement that builds confidence.</p>
  </div>
</article>

<article class="program" id="school-age">
  <div class="program-media reveal"><img src="/img/real/beam-girls.jpg" alt="A young girl practicing gymnastics on a balance beam, with another girl behind her and rings in the background"><p class="caption">Structured progressions on floor, bars, beam and vault.</p></div>
  <div class="reveal">
    <span class="eyebrow">School-Age Gymnastics</span>
    <h2>⭐ Levels 1, 2 &amp; 3</h2>
    <p><span class="pill">Ages 6+</span></p>
    <p class="lead">For gymnasts of all experience levels, from kids stepping into the gym for the very first time to those ready to take their skills to the next level!</p>
    <p>Classes focus on developing strength, flexibility, coordination, balance, body awareness, technique, and confidence while learning skills on floor, bars, beam, and vault. Gymnasts progress at their own pace through structured skill progressions, stations, drills, conditioning, and challenges designed to keep them moving, learning, and having FUN!</p>
    <div class="levels">
      <div class="level"><span class="ico ico-stars ico-stars-1"><picture><source type="image/webp" srcset="/img/ui/stars-1.webp"><img src="/img/ui/stars-1.png" alt="" width="34" height="34"></picture></span><div><h4>Level 1 · Beginner</h4><p>Perfect for gymnasts who are new to gymnastics or still developing their foundational skills. Athletes work on basic gymnastics positions, rolls, handstands, cartwheels, bridges, jumps, balances, beginner bar skills, vault fundamentals, and overall strength and flexibility. <strong>No previous gymnastics experience is required!</strong></p></div></div>
      <div class="level"><span class="ico ico-stars ico-stars-2"><picture><source type="image/webp" srcset="/img/ui/stars-2.webp"><img src="/img/ui/stars-2.png" alt="" width="68" height="34"></picture></span><div><h4>Level 2 · Intermediate</h4><p>For gymnasts who have developed a strong foundation and are ready for more challenging skills and combinations. Athletes keep improving technique while working toward more advanced tumbling, bars, beam, and vault progressions, with a greater focus on strength, flexibility, body control, and connecting skills together.</p></div></div>
      <div class="level"><span class="ico ico-stars ico-stars-3"><picture><source type="image/webp" srcset="/img/ui/stars-3.webp"><img src="/img/ui/stars-3.png" alt="" width="102" height="34"></picture></span><div><h4>Level 3 · Advanced</h4><p>For experienced recreational gymnasts ready to challenge themselves with higher-level skills and progressions: advanced tumbling, skill connections, stronger bar work, beam combinations, vault progressions, strength, flexibility, and overall technique. Placement is based on skill readiness and coach recommendation so each gymnast can progress safely and confidently.</p></div></div>
    </div>
    {facts([("Class length","1 hr (Levels 1 + 2) · 1½ hrs (Level 3)",0),("Ages","6+",0),("Monthly tuition","$165",1)])}
    <p class="fine">Includes 4 classes per month, one class each week.</p>
    <p class="note">Levels are based on ability and skill readiness rather than age. Every gymnast progresses differently, and our coaches will help determine the level that allows each athlete to be challenged while continuing to feel successful.</p>
    <p class="quote-line">💜 Build skills. Build strength. Build confidence.</p>
  </div>
</article>

<article class="program flip" id="jamp">
  <div class="program-media reveal"><img src="/img/gen/jamp-adaptive.jpg" alt="A smiling boy using a wheelchair works with an encouraging coach in an adaptive gymnastics class"><p class="caption">Every athlete discovers their own way to move.</p></div>
  <div class="reveal">
    <span class="eyebrow">Jamnastics Adaptive Movement Program</span>
    <h2>💜 JAMP</h2>
    <p><span class="pill green">Adaptive Gymnastics</span><span class="pill">Movement</span><span class="pill purple">Confidence</span><span class="pill orange">Inclusion</span></p>
    <p class="lead">Our adaptive gymnastics and movement program gives athletes of all abilities the opportunity to move, learn, play, and experience gymnastics in a safe, supportive, and encouraging environment.</p>
    <p>We believe gymnastics should be accessible to everyone. JAMP meets each athlete where they are, allowing them to participate at the level that works best for their individual abilities, comfort, and needs. Classes incorporate gymnastics, balance, strength, coordination, flexibility, gross motor development, games, and social interaction through fun and adaptable activities.</p>
    <h3 style="margin-top:1.6rem">Adapted for every athlete</h3>
    <p>Activities and gymnastics stations can be modified to provide different levels of participation:</p>
    <div class="levels">
      <div class="level"><span class="ico">🤝</span><div><h4>Level 1 · Assisted</h4><p>Athletes participate with additional physical or instructional support.</p></div></div>
      <div class="level"><span class="ico">🙌</span><div><h4>Level 2 · Partially Assisted</h4><p>Athletes complete activities with some assistance, modifications, or guidance.</p></div></div>
      <div class="level"><span class="ico">🌟</span><div><h4>Level 3 · Independent</h4><p>Athletes complete activities independently with coaching and encouragement.</p></div></div>
    </div>
    <p>Adaptations can also be made for athletes who use <strong>wheelchairs, walkers, crutches, canes, or other mobility supports.</strong></p>
    <p class="note">Our goal isn’t for every athlete to perform a skill the same way. Our goal is to help each athlete discover their own way to move, participate, progress, and succeed.</p>
    <h3 style="margin-top:1.6rem">⭐ What we work on</h3>
    <p>JAMP classes may include gymnastics skills, balance, strength, coordination, body awareness, motor development, obstacle courses, interactive games, communication, and social activities. Most importantly, we create opportunities for every athlete to experience success, build confidence, make connections, and have FUN!</p>
    {facts([("Class length","1 Hour",0),("Ages","Children, Teens &amp; Adults",0),("Ability level","All abilities welcome",0),("Parent / caregiver","Available when additional support is needed",0),("Pricing","Contact us for options &amp; availability",1)])}
    <p class="quote-line">💜 Different abilities. Different ways to move. One place to belong.</p>
  </div>
</article>
</div>

<section id="faq" class="band-cloud">
  <div class="narrow">
    <div class="section-head center reveal"><span class="eyebrow">Good to know</span><h2>Quick answers</h2></div>
    <details class="faq reveal"><summary>Where is Jamnastics Academy located?</summary><p>Our location is coming soon to the Mercer County area! Join the FREE early interest list to be the first to hear where we land.</p></details>
    <details class="faq reveal"><summary>Does joining the interest list reserve a spot?</summary><p>Completing the interest form does not guarantee enrollment or reserve a class spot, but it does put you first in line for updates on our location, class schedules, registration, and exclusive Founding Families opportunities.</p></details>
    <details class="faq reveal"><summary>What does monthly tuition include?</summary><p>Each program’s monthly tuition includes 4 classes per month, one class each week. Walkers is $125, Preschool is $135 and School-Age is $165. Contact us for JAMP program options and availability.</p></details>
    <details class="faq reveal"><summary>Does my child need gymnastics experience?</summary><p>Nope! School-Age Level 1 requires no previous gymnastics experience, and levels are based on ability and skill readiness rather than age.</p></details>
    <details class="faq reveal"><summary>Do parents stay during class?</summary><p>For Walkers, parent/caregiver participation is required. In Frogs, a parent/caregiver must remain present if their gymnast still needs extra support. In JAMP, parent/caregiver participation is available when additional support is needed.</p></details>
    <details class="faq reveal"><summary>Is JAMP only for kids?</summary><p>No. JAMP welcomes children, teens and adults of all abilities, with adaptations for athletes who use wheelchairs, walkers, crutches, canes, or other mobility supports.</p></details>
  </div>
</section>
'''+cta("Ready to roll, jump, and fly?","Hit the form and let’s make something awesome together. Book now and enjoy the fun!")
page("/programs/","Programs | Join the Fun – Build Skills Today | Jamnastics Academy","Walkers parent & child, Preschool (Frogs, Tigers & Sharks), School-Age Levels 1–3 and the JAMP adaptive program. Ages, class lengths and monthly tuition.",programs)

# ------------------------------------------------------------------ ABOUT
about=f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow reveal">About</span>
    <h1 class="reveal">Meet the Founder:<br>Jessica Machlovitz</h1>
    <p class="lead reveal">Founder and head coach of Jamnastics Academy.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap founder">
    <aside class="founder-card reveal">
      <img src="/img/real/logo-crop.jpg" alt="Jamnastics Academy logo">
      <h3>Coach Jess</h3>
      <p class="role">Founder &amp; Head Coach</p>
      <ul>
        <li><span>🤸</span>Grew up as a competitive gymnast</li>
        <li><span>🏅</span>15+ years of coaching experience</li>
        <li><span>⭐</span>Preschool “first class” to competitive Xcel Bronze–Sapphire</li>
        <li><span>📋</span>Gymnastics program management</li>
        <li><span>📚</span>Curriculum development</li>
        <li><span>💜</span>Adaptive programs for athletes with different abilities and support needs</li>
      </ul>
    </aside>
    <div class="letter reveal">
      <p class="hand" style="font-size:2.4rem;margin-bottom:1rem">Hi! I’m Jessica,</p>
      <p>the founder and head coach of Jamnastics Academy.</p>
      <p>Gymnastics has been a part of my life for as long as I can remember. I grew up as a competitive gymnast and eventually turned my love for the sport into a career that has now included more than 15 years of coaching experience.</p>
      <p>Throughout my career, I’ve had the opportunity to coach athletes of all ages and abilities, from preschoolers taking their very first gymnastics class to school-age recreational gymnasts and competitive athletes through Xcel Bronze–Sapphire. I also have experience in gymnastics program management, curriculum development, and creating adaptive programs for athletes with different abilities and support needs.</p>
      <p>For me, gymnastics has never been only about learning skills.</p>
      <p class="big">It’s about helping a child become stronger, more confident, more independent, and proud of what their body can do.</p>
      <p>That belief is what inspired me to create Jamnastics Academy.</p>
      <p>I wanted to build a gymnastics program where every athlete has a place, whether they are trying gymnastics for the first time, building recreational skills, looking for a new challenge, or participating through our adaptive JAMP program.</p>
      <p>My coaching philosophy is centered around creating a positive, safe, inclusive, and encouraging environment where athletes are challenged while still being allowed to learn and progress at their own pace.</p>
      <p class="big">Every athlete is different. Every accomplishment looks different. And sometimes the smallest step forward is actually the biggest victory.</p>
      <p>At Jamnastics Academy, my goal is for athletes to leave class feeling stronger, braver, more confident, and excited to come back.</p>
      <p>Because gymnastics skills are amazing, but the confidence athletes build along the way can stay with them far beyond the gym.</p>
      <p class="sign-off">💜 Let’s get jamming!</p>
      <p class="fine">— Jessica</p>
    </div>
  </div>
</section>
<section class="band-sky">
  <div class="wrap">
    <div class="section-head center reveal"><span class="eyebrow">Coaching philosophy</span><h2>Movement that builds confidence.</h2></div>
    <div class="pillars">
      <div class="pillar reveal"><div class="ico">😊</div><h4>Positive</h4></div>
      <div class="pillar reveal"><div class="ico">🛡️</div><h4>Safe</h4></div>
      <div class="pillar reveal"><div class="ico">🤝</div><h4>Inclusive</h4></div>
      <div class="pillar reveal"><div class="ico">📣</div><h4>Encouraging</h4></div>
    </div>
    <p class="lead reveal" style="text-align:center;margin:2rem auto 0">Athletes are challenged while still being allowed to learn and progress at their own pace.</p>
  </div>
</section>
'''+cta("Ready to Flip Into Something Awesome?","Pop in your info, and let’s plan a fun-packed session you’ll love!")
page("/about/","About | Meet Coach Jess | Jamnastics Academy","Meet Jessica Machlovitz, founder and head coach of Jamnastics Academy: former competitive gymnast with 15+ years of coaching experience.",about)

# ------------------------------------------------------------------ TESTIMONIALS
testi=f'''
<section class="page-hero">
  <div class="wrap"><span class="eyebrow reveal">Testimonials</span><h1 class="reveal">The Coach Jess effect.</h1><p class="lead reveal">Words from the families and gymnasts Jessica has coached.</p></div>
</section>
<section style="padding-top:0">
  <div class="narrow" style="display:grid;gap:2.5rem">
    <article class="tcard reveal">
      <div class="stars">★★★★★</div>
      <p class="pull">“Coach Jess is truly one of the most inspiring, enthusiastic, and energetic coaches I have ever met.”</p>
      <p>We met her when my daughter started gymnastics at just 18 months old. From the moment we walked into the gym, she had this incredible aura about her that my daughter immediately gravitated toward. I will always be thankful that Coach Jess was her very first coach. I truly believe she is the reason my daughter fell in love with gymnastics almost instantly.</p>
      <p>We started in a mommy-and-me class, and even after my daughter moved up levels and Coach Jess was no longer her direct coach, she never stopped cheering her on. They would lock eyes across the gym, and Jess would offer encouraging words or a quick smile that meant the world. Those little moments fueled her confidence more than she’ll probably ever know.</p>
      <p>Now at just 6 years old, my daughter is working toward competing in compulsory Level 4, and I credit so much of that drive, confidence, and love of the sport to Coach Jess. Her wisdom, positivity, and genuine passion for gymnastics leave a lasting impact on every child she coaches.</p>
      <p>When we found out she was moving across the country to open her own gym, we were heartbroken to see her go, but so incredibly excited for her. You can feel that this is her calling. She cares deeply about each gymnast and wants nothing but the absolute best for them.</p>
      <p>Even now, if my daughter is struggling with a skill, I can send Coach Jess a video and within 24 hours she responds with corrections or encouraging words. When I read those messages to my daughter, the smile on her face says it all. That’s the kind of impact she has.</p>
      <footer><span class="av">👩‍👧</span><span>Former client<small>San Francisco, CA</small></span></footer>
    </article>
    <article class="tcard reveal">
      <div class="stars">★★★★★</div>
      <p class="pull">“She really cared about each gymnast not only as a gymnast, but also as a person.”</p>
      <p>Jess was my coach for as long as I can remember throughout my gymnastics career. While I also had other coaches along the way, Coach Jess was always so uplifting and had such a positive attitude when it came to coaching. She never made me feel bad or put me down, but instead she would make me feel confident in my skills.</p>
      <p>She would always come to practice with new drills specific to each gymnast on our team depending on what skills they were working on. Also, during my senior season Coach Jess wrote one of my letters of recommendation, which was more than I ever could have asked for in a coach.</p>
      <footer><span class="av">🤸‍♀️</span><span>Former gymnast<small>San Francisco, CA</small></span></footer>
    </article>
  </div>
</section>
'''+cta("Your gymnast’s story starts here.","Join the Jamnastics family and be first to hear about our location, schedules and registration.")
page("/testimonials/","Testimonials | Jamnastics Academy","What families and former gymnasts say about Coach Jess, founder of Jamnastics Academy.",testi)

# ------------------------------------------------------------------ CONTACT
contact=open(os.path.join(ROOT,"tools","contact_body.html")).read().replace("{FORM}",FORM).replace("{EMAIL}",EMAIL).replace("{PHONE}",PHONE).replace("{TEL}",TEL).replace("{IG}",IG).replace("{FB}",FB).replace("{IG_SVG}",IG_SVG).replace("{FB_SVG}",FB_SVG).replace("{ARROW}",ARROW)
page("/contact/","Contact | Get in Touch & Start Today | Jamnastics Academy","Tell us about your little gymnast! Join the Jamnastics Academy Founding Families interest list or get in touch with Coach Jess.",contact,'<script src="/js/interest.js"></script>')
print("built")
