"""Builds the static MorVeda pages from one shared layout.
Run:  python3 build.py   (writes the .html files next to this script)
Edit page bodies below, or edit the generated .html files directly if you prefer."""
import pathlib, datetime
ROOT = pathlib.Path(__file__).parent
YEAR = 2026

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-leaf" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M5 21c.5 -4.5 2.5 -8 7 -10" />  <path d="M9 18c6.218 0 10.5 -3.288 11 -12v-2h-4.014c-9 0 -11.986 4 -12 9c0 1 0 3 2 5h3l.014 0" /></symbol>
<symbol id="i-tooth" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M12 5.5c-1.074 -.586 -2.583 -1.5 -4 -1.5c-2.1 0 -4 1.247 -4 5c0 4.899 1.056 8.41 2.671 10.537c.573 .756 1.97 .521 2.567 -.236c.398 -.505 .819 -1.439 1.262 -2.801c.292 -.771 .892 -1.504 1.5 -1.5c.602 0 1.21 .737 1.5 1.5c.443 1.362 .864 2.295 1.262 2.8c.597 .759 2 .993 2.567 .237c1.615 -2.127 2.671 -5.637 2.671 -10.537c0 -3.74 -1.908 -5 -4 -5c-1.423 0 -2.92 .911 -4 1.5" />  <path d="M12 5.5l3 1.5" /></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" />  <path d="M15 19l2 2l4 -4" /></symbol>
<symbol id="i-sparkle" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2m0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2m-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6" /></symbol>
<symbol id="i-truck" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M5 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" />  <path d="M15 17a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" />  <path d="M5 17h-2v-4m-1 -8h11v12m-4 0h6m4 0h2v-6h-8m0 -5h5l3 5" />  <path d="M3 9l4 0" /></symbol>
<symbol id="i-box" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" />  <path d="M12 12l8 -4.5" />  <path d="M12 12l0 9" />  <path d="M12 12l-8 -4.5" />  <path d="M16 5.25l-8 4.5" /></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M5 12l-2 0l9 -9l9 9l-2 0" />  <path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-7" />  <path d="M9 21v-6a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v6" /></symbol>
<symbol id="i-tag" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M9 15l6 -6" />  <path d="M9 9.5a.5 .5 0 1 0 1 0a.5 .5 0 1 0 -1 0" fill="currentColor" />  <path d="M14 14.5a.5 .5 0 1 0 1 0a.5 .5 0 1 0 -1 0" fill="currentColor" />  <path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M3 21l1.65 -3.8a9 9 0 1 1 3.4 2.9l-5.05 .9" />  <path d="M9 10a.5 .5 0 0 0 1 0v-1a.5 .5 0 0 0 -1 0v1a5 5 0 0 0 5 5h1a.5 .5 0 0 0 0 -1h-1a.5 .5 0 0 0 0 1" /></symbol>
<symbol id="i-bag" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M6.331 8h11.339a2 2 0 0 1 1.977 2.304l-1.255 8.152a3 3 0 0 1 -2.966 2.544h-6.852a3 3 0 0 1 -2.965 -2.544l-1.255 -8.152a2 2 0 0 1 1.977 -2.304" />  <path d="M9 11v-5a3 3 0 0 1 6 0v5" /></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M5 12l14 0" />  <path d="M13 18l6 -6" />  <path d="M13 6l6 6" /></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M5 12l5 5l10 -10" /></symbol>
<symbol id="i-minus" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M5 12l14 0" /></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M12 5l0 14" />  <path d="M5 12l14 0" /></symbol>
<symbol id="i-zoom" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" />  <path d="M7 10l6 0" />  <path d="M10 7l0 6" />  <path d="M21 21l-6 -6" /></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M4 6l16 0" />  <path d="M4 12l16 0" />  <path d="M4 18l16 0" /></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M18 6l-12 12" />  <path d="M6 6l12 12" /></symbol>
<symbol id="i-hap" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M4 18v-5l4 -2l4 2v5l-4 2l-4 -2" />  <path d="M8 11v-5l4 -2l4 2v5" />  <path d="M12 13l4 -2l4 2v5l-4 2l-4 -2" /></symbol>
<symbol id="i-neem" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M2 9a10 10 0 1 0 20 0" />  <path d="M12 19a10 10 0 0 1 10 -10" />  <path d="M2 9a10 10 0 0 1 10 10" />  <path d="M12 4a9.7 9.7 0 0 1 2.99 7.5" />  <path d="M9.01 11.5a9.7 9.7 0 0 1 2.99 -7.5" /></symbol>
<symbol id="i-drop" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M7.502 19.423c2.602 2.105 6.395 2.105 8.996 0c2.602 -2.105 3.262 -5.708 1.566 -8.546l-4.89 -7.26c-.42 -.625 -1.287 -.803 -1.936 -.397a1.376 1.376 0 0 0 -.41 .397l-4.893 7.26c-1.695 2.838 -1.035 6.441 1.567 8.546" /></symbol>
<symbol id="i-bank" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M3 21l18 0" />  <path d="M3 10l18 0" />  <path d="M5 6l7 -3l7 3" />  <path d="M4 10l0 11" />  <path d="M20 10l0 11" />  <path d="M8 14l0 3" />  <path d="M12 14l0 3" />  <path d="M16 14l0 3" /></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><g fill="currentColor" stroke="none"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M6 4v16a1 1 0 0 0 1.524 .852l13 -8a1 1 0 0 0 0 -1.704l-13 -8a1 1 0 0 0 -1.524 .852z" /></g></symbol>
<symbol id="i-rotate" viewBox="0 0 24 24"><path stroke="none" d="M0 0h24v24H0z" fill="none" />  <path d="M4.05 11a8 8 0 1 1 .5 4m-.5 5v-5h5" /></symbol>
<symbol id="p-visa" viewBox="0 0 24 24"><g fill="#1A1F71" stroke="none"><path d="M9.112 8.262L5.97 15.758H3.92L2.374 9.775c-.094-.368-.175-.503-.461-.658C1.447 8.864.677 8.627 0 8.479l.046-.217h3.3a.904.904 0 01.894.764l.817 4.338 2.018-5.102zm8.033 5.049c.008-1.979-2.736-2.088-2.717-2.972.006-.269.262-.555.822-.628a3.66 3.66 0 011.913.336l.34-1.59a5.207 5.207 0 00-1.814-.333c-1.917 0-3.266 1.02-3.278 2.479-.012 1.079.963 1.68 1.698 2.04.756.367 1.01.603 1.006.931-.005.504-.602.725-1.16.734-.975.015-1.54-.263-1.992-.473l-.351 1.642c.453.208 1.289.39 2.156.398 2.037 0 3.37-1.006 3.377-2.564m5.061 2.447H24l-1.565-7.496h-1.656a.883.883 0 00-.826.55l-2.909 6.946h2.036l.405-1.12h2.488zm-2.163-2.656l1.02-2.815.588 2.815zm-8.16-4.84l-1.603 7.496H8.34l1.605-7.496z"/></g></symbol>
<symbol id="p-mastercard" viewBox="0 0 24 24"><g fill="#EB001B" stroke="none"><path d="M11.343 18.031c.058.049.12.098.181.146-1.177.783-2.59 1.238-4.107 1.238C3.32 19.416 0 16.096 0 12c0-4.095 3.32-7.416 7.416-7.416 1.518 0 2.931.456 4.105 1.238-.06.051-.12.098-.165.15C9.6 7.489 8.595 9.688 8.595 12c0 2.311 1.001 4.51 2.748 6.031zm5.241-13.447c-1.52 0-2.931.456-4.105 1.238.06.051.12.098.165.15C14.4 7.489 15.405 9.688 15.405 12c0 2.31-1.001 4.507-2.748 6.031-.058.049-.12.098-.181.146 1.177.783 2.588 1.238 4.107 1.238C20.68 19.416 24 16.096 24 12c0-4.094-3.32-7.416-7.416-7.416zM12 6.174c-.096.075-.189.15-.28.231C10.156 7.764 9.169 9.765 9.169 12c0 2.236.987 4.236 2.551 5.595.09.08.185.158.28.232.096-.074.189-.152.28-.232 1.563-1.359 2.551-3.359 2.551-5.595 0-2.235-.987-4.236-2.551-5.595-.09-.08-.184-.156-.28-.231z"/></g></symbol>
</svg>'''

def ic(n, cls='ic'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'

NAV = [('index.html', 'Home', 'home'), ('toothpaste.html', 'Toothpaste', 'toothpaste'), ('blogs.html', 'Blogs', 'blogs'), ('contact.html', 'Contact', 'contact')]
POLICIES = [('privacy-policy.html', 'Privacy policy'), ('terms.html', 'Terms & conditions'), ('shipping-policy.html', 'Shipping policy'),
            ('return-refund.html', 'Return & refund policy'), ('cancellation-policy.html', 'Cancellation policy'), ('disclaimer.html', 'Disclaimer')]

def layout(file, title, desc, body, active='', extra_js='', body_cls=''):
    nav = ''.join(f'<a href="{h}"{" class=on aria-current=page" if k == active else ""}>{t}</a>' for h, t, k in NAV)
    bnav = ''.join(f'<a href="{h}"{" class=on" if k == active else ""}>{ic(ii)}<span>{t}</span></a>' for (h, t, k), ii in zip(NAV, ['home','bag','leaf','chat']))
    pol = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in POLICIES)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="A multi-page online store for MorVeda, a dentist-formulated Ayurvedic herbal toothpaste with hydroxyapatite. Visitors browse a collection with tabs, open a quick-view product window with an image carousel and order on WhatsApp. Pearl-toned luxury layout with emerald accents, a star cursor with sparkles, blogs, about, founder and policy pages, like a boutique jewellery-style brand site.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#12452c">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/img/p-lifestyle.jpg">
<link rel="icon" href="assets/img/emblem.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Manrope:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body{f' class="{body_cls}"' if body_cls else ''}>
{SPRITE}
<a class="sr" href="#main">Skip to content</a>
<div class="ann" role="region" aria-label="Offers"><span class="on">Free shipping on orders above ₹499</span><span>Extra 5% off on prepaid UPI orders</span><span><a href="toothpaste.html">Launch offer: up to 25% off packs</a></span></div>
<div class="prog" aria-hidden="true"><i></i></div>
<header class="hdr">
 <div class="wrap">
  <a class="logo" href="index.html" aria-label="MorVeda home"><img src="assets/img/wordmark.png" alt="MorVeda" width="600" height="165"></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <div class="hx"><a class="icb" href="toothpaste.html" aria-label="Shop toothpaste">{ic('bag')}</a><a class="connect" data-wa href="contact.html">{ic('chat')}<span>Connect</span></a></div>
 </div>
</header>
<main id="main">
{body}
</main>
<footer>
 <div class="wrap">
  <div class="fnews"><div><span class="kl">The MorVeda circle</span><h2 class="d" style="font-size:clamp(28px,3vw,40px)">Offers and oral care tips, <em>on WhatsApp.</em></h2></div><div class="row"><a class="btn" data-wa="Hi MorVeda, please add me to the MorVeda circle for offers and tips." href="contact.html">{ic('chat')}Join on WhatsApp</a></div></div>
  <div class="fgrid">
   <div><img src="assets/img/lockup.png" alt="MorVeda Herbal Toothpaste with hydroxyapatite" width="520" height="283"><p class="mute" style="max-width:34ch;font-size:14.5px">Ancient wisdom. Modern oral care. Dentist-formulated herbal toothpaste from India.</p></div>
   <div><h4>Shop</h4><ul><li><a href="toothpaste.html">Herbal Toothpaste</a></li><li><a href="toothpaste.html?tab=packs">Value packs</a></li><li><a href="product.html">Product details</a></li><li><a href="blogs.html">Blogs</a></li></ul></div>
   <div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="founder.html">Our founder</a></li><li><a href="contact.html">Contact</a></li><li><a data-wa href="contact.html">WhatsApp: +91 98224 14886</a></li></ul></div>
   <div><h4>Policies</h4><ul>{pol}</ul></div>
  </div>
  <div class="fbot"><span>© {YEAR} MorVeda · Made in India</span><div class="pay" aria-label="Payment methods"><span title="UPI" class="t upi">UPI</span><span title="Visa"><svg><use href="#p-visa"/></svg></span><span title="Mastercard"><svg><use href="#p-mastercard"/></svg></span><span title="RuPay" class="t rupay">RuPay</span><span title="Net banking" class="t nb"><svg class="ic"><use href="#i-bank"/></svg>Net banking</span></div></div>
 </div>
</footer>
<a class="fab" data-wa href="contact.html" aria-label="Chat with MorVeda on WhatsApp">{ic('chat')}</a>
<nav class="bnav" aria-label="Quick menu">{bnav}</nav>
<div class="cur" aria-hidden="true"></div><div class="curdot" aria-hidden="true"></div><canvas class="spark" aria-hidden="true"></canvas>
<div class="qv" id="qv" hidden role="dialog" aria-modal="true" aria-labelledby="qvT">
 <div class="qvbox">
  <div class="qvimg"><div class="qvtrack" id="qvTrack"></div><div class="qvdots" id="qvDots"></div><div class="qvnav"><button type="button" id="qvP" aria-label="Previous image"><svg class="ic" style="transform:scaleX(-1)"><use href="#i-arrow"/></svg></button><button type="button" id="qvN" aria-label="Next image"><svg class="ic"><use href="#i-arrow"/></svg></button></div></div>
  <div class="qvinfo">
   <button class="qvx" type="button" id="qvX" aria-label="Close">{ic('x')}</button>
   <h2 id="qvT"></h2><p class="tl" id="qvL"></p><p id="qvD"></p>
   <div class="qvprice"><b id="qvPr"></b><s id="qvM"></s><span id="qvS"></span></div>
   <dl class="spec" id="qvSpec"></dl>
   <p class="lab">Available in</p><div class="qvchips"><span>Fresh Mint</span></div>
   <div class="qvqty"><span class="lab" style="margin:0">Quantity</span><div class="qty"><button type="button" id="qvQm" aria-label="Decrease quantity">{ic('minus')}</button><output id="qvQ">1</output><button type="button" id="qvQp" aria-label="Increase quantity">{ic('plus')}</button></div></div>
   <a class="qvcta" id="qvBuy" href="contact.html" target="_blank" rel="noopener">{ic('chat')}<span>Order on WhatsApp</span></a>
   <a class="qvmore" href="product.html">Full product details →</a>
  </div>
 </div>
</div>
{extra_js}<script src="assets/js/main.js"></script>
</body>
</html>
'''
    (ROOT / file).write_text(html, encoding='utf-8')


LEAF_SVG = '<svg viewBox="0 0 200 200" fill="currentColor" aria-hidden="true"><path d="M100 196C98 140 70 92 18 60c40-6 76 14 90 52 4-44 30-86 74-108-6 60-26 118-74 144-2 18-4 32-8 48z"/><path d="M100 196c-6-40-2-90 22-130" fill="none" stroke="currentColor" stroke-width="3"/></svg>'

# ================= HOME =================
MARQ = ''.join(f'<span>{ic(i)}{t}</span>' for i, t in [('tooth','Dentist formulated'),('hap','Hydroxyapatite'),('neem','Ayurvedic herbs'),('truck','Free shipping above ₹499'),('tag','5% off on UPI'),('shield','Made in India')])
home = f'''
<section class="khero" aria-label="MorVeda">
 <div class="ph"><img src="assets/img/banner.jpg" alt="MorVeda Herbal Toothpaste standing on driftwood in warm light" width="1100" height="1755" fetchpriority="high"></div>
 <div class="copy">
  <h1 class="rv d1">Ancient Wisdom.<br><em>Modern Oral Care.</em></h1>
  <p class="sub rv d2">Discover a more thoughtful approach to everyday oral wellness.</p>
  <div class="rv d3"><a class="kbtn" href="toothpaste.html">Explore MorVeda</a></div>
 </div>
 <div class="tmarq" aria-hidden="true"><div>{MARQ}{MARQ}</div></div>
</section>

<section class="ksec" id="collection">
 <div class="wrap">
  <div class="khead rv"><span class="kl">Shop</span><h2>Find your <em>pack.</em></h2></div>
  <div class="ktabs rv" role="tablist" aria-label="Collection"><button role="tab" aria-selected="true" data-tab="all">All</button><button role="tab" aria-selected="false" data-tab="single">Single</button><button role="tab" aria-selected="false" data-tab="packs">Value packs</button></div>
  <div class="kgrid" data-kgrid></div>
 </div>
</section>

<section class="kcraft">
 <div class="bg"><img src="assets/img/p-closeup.jpg" alt="" loading="lazy"></div>
 <div class="wrap">
  <div class="khead rv"><span class="kl">Why MorVeda</span><h2>Made with <em>intent.</em></h2></div>
  <div class="k3">
   <div class="rv">{ic('tooth')}<h3>The Dentist</h3><p>Formulated by Dr. Nupur Gupta, from years in the dental chair.</p></div>
   <div class="rv d1">{ic('neem')}<h3>The Herbs</h3><p>Ayurvedic botanicals, chosen with Ayurvedic practitioners.</p></div>
   <div class="rv d2">{ic('hap')}<h3>The Science</h3><p>Hydroxyapatite, the mineral your enamel is made of.</p></div>
  </div>
  
 </div>
</section>

<section class="ksec ugcsec">
 <div class="wrap">
  <div class="khead rv"><span class="kl">#MorVedaRitual</span><h2>Watch MorVeda <em>in action.</em></h2></div>
  <div class="ugcrow" data-ugc></div>
  <div class="arrows" style="justify-content:center;margin-top:22px"><button type="button" data-udir="-1" aria-label="Previous videos"><svg class="ic" style="transform:scaleX(-1)"><use href="#i-arrow"/></svg></button><button type="button" data-udir="1" aria-label="Next videos">{ic('arrow')}</button></div>
 </div>
</section>

<section class="ksec soft">
 <div class="wrap">
  <div class="khead rv"><span class="kl">Reviews</span><h2>What customers <em>say.</em></h2><p class="note">Sample reviews for demo</p></div>
  <div class="kquotes" data-kquotes></div>
 </div>
</section>

<section class="ksec">
 <div class="wrap fnd">
  <figure class="rv"><img src="assets/img/founder.jpg" alt="Dr. Nupur Gupta, founder of MorVeda" loading="lazy" width="900" height="1277"></figure>
  <div>
   <span class="kl rv">From our founder</span>
   <blockquote class="rv d1">“The question I heard most in the dental chair was simple: which toothpaste should I use? MorVeda is my answer.”</blockquote>
   <p class="sig rv d2"><b>Dr. Nupur Gupta</b><span>Dentist and public health professional</span></p>
   <a class="kbtn o rv d3" href="founder.html">Read her story</a>
  </div>
 </div>
</section>
'''
layout('index.html', 'MorVeda · Ancient Wisdom. Modern Oral Care.', 'Dentist-formulated Ayurvedic herbal toothpaste with hydroxyapatite. Shop MorVeda Fresh Mint in packs of 1, 2 and 3.', home, 'home')

# ================= TOOTHPASTE (product) =================
slides = [('p-front.jpg', 'Front of the MorVeda Herbal Toothpaste tube'), ('p-angle1.jpg', 'MorVeda tube, angled view'), ('p-angle2.jpg', 'MorVeda tube, side view'),
          ('p-closeup.jpg', 'Close-up of the MorVeda label and botanical artwork'), ('pack2.jpg', 'MorVeda pack of 2'), ('pack3.jpg', 'MorVeda pack of 3'), ('p-lifestyle.jpg', 'MorVeda on driftwood')]
sl = ''.join(f'<div class="slide zm" hidden><img src="assets/img/{f}" alt="{a}" width="1200" height="1200"{" loading=lazy" if i else ""}></div>' for i, (f, a) in enumerate(slides))
th = ''.join(f'<button type="button" aria-pressed="false" data-go="{i}" aria-label="{a}"><img src="assets/img/{f}" alt="" loading="lazy" width="1200" height="1200"></button>' for i, (f, a) in enumerate(slides))
ING = [('Hydroxyapatite', 'Calcium hydroxyapatite', '10%'), ('Neem', 'Azadirachta indica', '1%'), ('Clove', 'Syzygium aromaticum', '0.5%'), ('Licorice (mulethi)', 'Glycyrrhiza glabra', '0.5%'),
       ('Babool', 'Acacia arabica', '0.5%'), ('Peppermint', 'Mentha piperita', '0.3%'), ('Base ingredients', 'Toothpaste base', 'q.s.')]
ing = ''.join(f'<tr><td>{a}</td><td><i>{b}</i></td></tr>' for a, b, c in ING if a != 'Base ingredients')
FAQ = [('What makes MorVeda different?', 'It pairs hydroxyapatite, the mineral enamel is made of, with Ayurvedic herbs. It is formulated by a dentist with a clean, toxin-free approach.'),
       ('What is hydroxyapatite?', 'A calcium phosphate mineral that makes up most of your tooth enamel. In toothpaste it offers a biomimetic way to care for the tooth surface.'),
       ('Is it safe for daily use?', 'Yes, it is made for twice-daily use by adults. For children or specific dental conditions, check with your dentist first.'),
       ('Does it contain fluoride?', 'MorVeda uses hydroxyapatite as its enamel-care mineral. The full ingredient list is printed on the pack.'),
       ('How do I order?', 'Choose your pack and tap Buy now. WhatsApp opens with your order filled in. Send it and we confirm payment and delivery.'),
       ('How long does delivery take?', 'Orders are usually dispatched in 1–2 business days and delivered in 3–7 business days, depending on your pincode.'),
       ('Is shipping free?', 'Shipping is free on orders above ₹499. A flat ₹49 shipping fee applies below that.'),
       ('What if my order arrives damaged?', 'Message us within 48 hours of delivery with photos and we will replace it or refund you.')]
faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
prod = f'''
<div class="wrap">
 <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / <a href="toothpaste.html">Toothpaste</a> / Fresh Mint</nav>
 <div class="pdp">
  <div class="gal">
   <div class="main">
    <button class="zbtn" id="zb" type="button" aria-label="Zoom image" hidden>{ic('zoom')}</button>
    <button class="navb p" type="button" aria-label="Previous image">{ic('arrow')}</button><button class="navb n" type="button" aria-label="Next image">{ic('arrow')}</button>
    {sl}
   </div>
   <div class="thumbs" role="group" aria-label="Product images">{th}</div>
  </div>

  <div class="pi">
   <h1>Herbal Toothpaste with Hydroxyapatite</h1>
   <p class="var">Fresh Mint · 100 g</p>
   <div class="rate"><span class="stars">{"".join('<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>' for _ in range(5))}</span><a href="#reviews">4.8 · 126 reviews</a></div>
   <div class="price"><b id="pPrice"></b><s id="pMrp"></s><span class="sv" id="pSave"></span></div>
   <p class="tax">MRP inclusive of all taxes · <span id="pPer"></span></p>
   <div class="offers">
    <div class="offer">{ic('tag')}<span><b>Extra 5% off</b> on prepaid UPI orders</span></div>
    <div class="offer">{ic('truck')}<span><b>Free shipping</b> on orders above ₹499</span></div>
   </div>
   <p class="lbl">Pack size <span id="pkName"></span></p>
   <fieldset class="tiles" id="tiles"><legend class="sr">Pack size</legend></fieldset>
   <p class="lbl">Flavour <span>Fresh Mint</span></p>
   <div class="chips"><span class="chip">Fresh Mint</span></div>
   <div class="buyrow">
    <div class="qty"><button type="button" id="qm" aria-label="Decrease quantity">{ic('minus')}</button><output id="q" aria-live="polite">1</output><button type="button" id="qp" aria-label="Increase quantity">{ic('plus')}</button></div>
    <a class="btn btn-g" id="enq" href="contact.html">{ic('chat')}Buy now · <span id="tot"></span></a>
   </div>
   <p class="note" style="margin:0">Opens WhatsApp with your order filled in.</p>
   <p class="stock"><i></i>In stock, ready to ship</p>
   <div class="tlx" aria-label="Estimated delivery">
    <div><span>{ic('box')}</span><b>Ordered</b><em id="d0"></em></div>
    <div><span>{ic('truck')}</span><b>Shipped</b><em id="d1"></em></div>
    <div><span>{ic('home')}</span><b>Delivered</b><em id="d2"></em></div>
   </div>
   <div class="b4"><div>{ic('tooth')}Dentist formulated</div><div>{ic('neem')}Ayurvedic herbs</div><div>{ic('hap')}Hydroxyapatite</div><div>{ic('shield')}Clean formula</div></div>
   <div class="acc">
    <details open><summary>Description</summary><div class="in"><p>A premium herbal toothpaste that brings Ayurvedic botanicals together with hydroxyapatite. It cleans gently, freshens breath and cares for enamel, supporting a balanced mouth instead of stripping it.</p></div></details>
    <details><summary>Key benefits</summary><div class="in"><ul><li>Cares for enamel with hydroxyapatite</li><li>Herbal clean with neem, clove and licorice</li><li>Long-lasting Fresh Mint breath</li><li>Clean, toxin-free formulation approach</li></ul></div></details>
    <details><summary>Product information</summary><div class="in"><table class="info"><tbody>
     <tr><th>Net quantity</th><td>100 g</td></tr><tr><th>Country of origin</th><td>India</td></tr>
     <tr><th>Manufactured by</th><td class="ph">Manufacturer name and address</td></tr><tr><th>Marketed by</th><td>MorVeda</td></tr>
     <tr><th>Shelf life</th><td>24 months from manufacture</td></tr><tr><th>Customer care</th><td><span style="white-space:nowrap">+91 98224 14886</span> (WhatsApp)</td></tr></tbody></table></div></details>
    <details><summary>Shipping & returns</summary><div class="in"><p>Dispatched in 1–2 business days. Free shipping above ₹499. Damaged or wrong items are replaced or refunded. See our <a href="shipping-policy.html">shipping</a> and <a href="return-refund.html">returns</a> policies.</p></div></details>
   </div>
  </div>
 </div>
</div>

<section class="sec" style="background:var(--soft)">
 <div class="wrap">
  <div class="sh c"><h2 class="d rv d1">How to use</h2></div>
  <div class="steps3">
   <div class="rv"><h3>Brush gently</h3><p>A pea-sized amount on a soft brush. Small circles along the gumline for two minutes.</p></div>
   <div class="rv d1"><h3>Spit, don't rinse</h3><p>Spit out the excess and skip the rinse, so the formula keeps working.</p></div>
   <div class="rv d2"><h3>Twice a day</h3><p>Morning and night. Clean between your teeth and your tongue too.</p></div>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap" style="max-width:980px">
  <div class="sh"><div><h2 class="d rv d1">Ingredients</h2></div></div>
  <table class="ingt rv"><thead><tr><th scope="col">Ingredient</th><th scope="col">Botanical name</th></tr></thead><tbody>{ing}</tbody></table>
 </div>
</section>

<section class="sec ugcsec" style="padding-top:0">
 <div class="wrap">
  <div class="sh"><div><h2 class="d">Watch MorVeda in action</h2></div><div class="arrows"><button type="button" data-udir="-1" aria-label="Previous videos"><svg class="ic" style="transform:scaleX(-1)"><use href="#i-arrow"/></svg></button><button type="button" data-udir="1" aria-label="Next videos">{ic('arrow')}</button></div></div>
  <div class="ugcrow" data-ugc></div>
 </div>
</section>

<section class="sec" id="reviews" style="padding-top:0">
 <div class="wrap">
  <div class="sh"><div><h2 class="d">Customer reviews</h2></div><span class="note">Sample reviews for demo</span></div>
  <div class="rtop"><div class="revsum"><b>4.8</b><div><span class="stars">{"".join('<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>' for _ in range(5))}</span><div class="note">Based on 126 reviews</div></div></div><div class="bars" id="bars"></div><a class="btn btn-o" data-wa="Hi MorVeda, I'd like to share a review of the toothpaste." href="contact.html">Write a review</a></div>
  <div class="ugc"><img src="assets/img/p-lifestyle.jpg" alt="" loading="lazy"><img src="assets/img/pack2.jpg" alt="" loading="lazy"><img src="assets/img/p-closeup.jpg" alt="" loading="lazy"><img src="assets/img/p-angle1.jpg" alt="" loading="lazy"><img src="assets/img/pack3.jpg" alt="" loading="lazy"><img src="assets/img/p-angle2.jpg" alt="" loading="lazy"></div>
  <div class="rgrid" data-reviews="grid"></div>
  <div style="text-align:center;margin-top:28px"><button class="btn btn-o" type="button" id="moreRev">Load more reviews</button></div>
 </div>
</section>

<section class="sec faq" style="padding-top:0">
 <div class="wrap" style="max-width:900px">
  <div class="sh c"><h2 class="d">Frequently asked questions</h2></div>
  {faq}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="wrap">
  <div class="sh"><h2 class="d">You may also like</h2></div>
  <div class="cards" data-cards></div>
 </div>
</section>
<div class="mbar"><div><b id="mName"></b><span id="mPrice"></span></div><a class="btn btn-g" id="enq2" href="contact.html">Buy now</a></div>
<div class="vm" id="vm" hidden role="dialog" aria-label="Video"><video controls playsinline></video><button class="btn btn-o" type="button">Close</button></div>
<div class="lb" id="lb" hidden role="dialog" aria-label="Zoomed image"><img alt=""><button class="btn btn-o" type="button">Close</button></div>
'''
layout('product.html', 'MorVeda Herbal Toothpaste with Hydroxyapatite · Fresh Mint 100 g', 'Dentist-formulated Ayurvedic toothpaste with hydroxyapatite, neem and clove. Fresh Mint, 100 g. Packs of 1, 2 and 3.', prod, 'toothpaste')

coll = f'''
<section class="kpage">
 <div class="wrap">
  <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / Toothpaste</nav>
  <div class="khead rv"><span class="kl">Collection</span><h1>Herbal <em>Toothpaste.</em></h1><p>Fresh Mint with hydroxyapatite. Choose a single tube or save with a value pack.</p></div>
  <div class="ktabs rv" role="tablist" aria-label="Collection"><button role="tab" aria-selected="true" data-tab="all">All</button><button role="tab" aria-selected="false" data-tab="single">Single</button><button role="tab" aria-selected="false" data-tab="packs">Value packs</button></div>
  <div class="kgrid" data-kgrid></div>
 </div>
</section>
<section class="ksec">
 <div class="wrap">
  <div class="k4">
   <div class="rv">{ic('tooth')}<b>Dentist formulated</b><span>Designed by a practising dentist</span></div>
   <div class="rv d1">{ic('truck')}<b>Free shipping</b><span>On orders above ₹499</span></div>
   <div class="rv d2">{ic('tag')}<b>5% off on UPI</b><span>On every prepaid order</span></div>
   <div class="rv d3">{ic('chat')}<b>Order on WhatsApp</b><span>Confirmed in minutes</span></div>
  </div>
 </div>
</section>
<section class="ksec soft">
 <div class="wrap">
  <div class="khead rv"><span class="kl">Reviews</span><h2>What customers <em>say.</em></h2><p class="note">Sample reviews for demo</p></div>
  <div class="kquotes" data-kquotes></div>
 </div>
</section>
<section class="ksec faq">
 <div class="wrap" style="max-width:900px">
  <div class="khead rv"><span class="kl">FAQ</span><h2>Good to <em>know.</em></h2></div>
  {faq}
 </div>
</section>
'''
layout('toothpaste.html', 'Herbal Toothpaste Collection · MorVeda', 'Shop MorVeda Herbal Toothpaste with hydroxyapatite: single tube and value packs, ordered on WhatsApp.', coll, 'toothpaste')

# ================= BLOGS =================
POSTS = [
 ('blog-hydroxyapatite.html', 'p-closeup.jpg', 'Science', 'What is hydroxyapatite, and why is it in toothpaste?', 'The enamel mineral behind a new generation of oral care, explained simply.', '5 min read'),
 ('blog-ayurveda-oral-care.html', 'p-lifestyle.jpg', 'Ayurveda', 'Ayurveda for your mouth: the herbs behind traditional oral care', 'Neem, babool, clove and the daily rituals Indian homes trusted for centuries.', '6 min read'),
 ('blog-brushing-routine.html', 'p-angle1.jpg', 'Routine', 'The two-minute routine dentists wish everyone followed', 'Seven small habits that make a big difference to your smile.', '4 min read')]
f0 = POSTS[0]
blogs = f'''
<div class="wrap phead"><h1 class="d">Blogs</h1><p class="lede">Oral care myths, Ayurvedic rituals and modern dental science, explained simply.</p></div>
<section class="wrap" style="padding-bottom:clamp(56px,7vw,100px)">
 <a class="feat-post rv" href="{f0[0]}"><div class="im"><img src="assets/img/{f0[1]}" alt="" width="1200" height="1200"></div><div><span class="m">{f0[2]} · {f0[5]}</span><h2 class="d">{f0[3]}</h2><p class="lede">{f0[4]}</p><span class="link">Read article{ic('arrow')}</span></div></a>
 <div class="bgrid" style="grid-template-columns:repeat(2,minmax(0,1fr))">{''.join(f'<a class="post rv" href="{p[0]}"><div class="im"><img src="assets/img/{p[1]}" alt="" loading="lazy" width="1200" height="1200"></div><span class="m" style="margin-top:18px">{p[2]} · {p[5]}</span><h3>{p[3]}</h3><p>{p[4]}</p></a>' for p in POSTS[1:])}</div>
</section>'''
layout('blogs.html', 'Blogs · MorVeda Journal', 'Articles on hydroxyapatite, Ayurvedic oral care and better brushing habits.', blogs, 'blogs')

ARTS = {
'blog-hydroxyapatite.html': '''
<p>If you have browsed the oral care aisle recently, you may have noticed a new word on the label: hydroxyapatite. It sounds like a lab invention, but it is something you have had in your mouth all your life.</p>
<h2>The mineral your teeth are made of</h2>
<p>Hydroxyapatite is a naturally occurring form of calcium phosphate. It is the main mineral in tooth enamel and dentine, and in bone too. Enamel, the hard, glossy outer layer of each tooth, is made up overwhelmingly of mineral, and most of that mineral is hydroxyapatite.</p>
<p>Every day, enamel goes through a cycle. Acids from food, drinks and plaque pull minerals out, and saliva helps put minerals back. Healthy teeth depend on that balance tipping the right way.</p>
<h2>Why put it in toothpaste?</h2>
<p>The idea is biomimetic: rather than relying only on agents foreign to the tooth, hydroxyapatite toothpastes deliver particles of the very mineral enamel is built from. These particles are studied for their ability to settle into tiny surface irregularities and support natural remineralisation.</p>
<blockquote>Caring for teeth with the material they are already made of is a simple, elegant idea.</blockquote>
<p>Hydroxyapatite toothpastes have been used in Japan for decades, and interest has grown worldwide as research has accumulated on early enamel care, surface smoothness and sensitivity.</p>
<h2>Where Ayurveda fits in</h2>
<p>At MorVeda, hydroxyapatite is paired with Ayurvedic botanicals. The mineral focuses on the tooth surface, while the herbs reflect a centuries-old tradition of caring for the whole mouth: gums, breath and balance.</p>
<h2>The bottom line</h2>
<p>Hydroxyapatite is a well-studied, biocompatible ingredient that fits a gentle daily routine. If you have cavities, sensitivity or a specific condition, talk to your dentist about what is best for you.</p>''',
'blog-ayurveda-oral-care.html': '''
<p>Long before tubes and plastic brushes, Indian households cared for their teeth with twigs, powders and oils drawn from plants. Ayurveda treats the mouth as a gateway to overall wellbeing, and its daily routine, dinacharya, begins with oral care.</p>
<h2>The chewing stick: neem and babool</h2>
<p>The neem twig, or datun, is the best-known Ayurvedic oral care tool. Chewed at one end until it frays into bristles, it was used to clean teeth and massage gums. Babool (acacia) twigs were used the same way, valued for their astringent quality.</p>
<h2>Clove, the warming spice</h2>
<p>Clove has a long history in traditional mouth care across Asia. Its aroma comes largely from eugenol, which is why clove oil has historically been used for comfort in the mouth.</p>
<h2>Licorice root (mulethi)</h2>
<p>Sweet, soothing licorice root appears throughout Ayurvedic practice, valued in oral care for its gentle, calming character.</p>
<h2>Rituals beyond brushing</h2>
<ul><li><b>Tongue scraping (jihwa nirlekhana):</b> gently cleaning the tongue each morning.</li><li><b>Oil pulling (gandusha and kavala):</b> swishing oil as part of a morning routine.</li><li><b>Gum massage:</b> fingertips and herbal powders to stimulate the gums.</li></ul>
<blockquote>Ayurveda's goal was never to sterilise the mouth, but to keep it in balance.</blockquote>
<h2>Old wisdom, modern formula</h2>
<p>MorVeda brings this philosophy into a refined toothpaste: botanicals inspired by Ayurveda, paired with hydroxyapatite for enamel care. Traditional practices complement, not replace, regular brushing and dental check-ups.</p>''',
'blog-brushing-routine.html': '''
<p>Most people brush every day, yet many miss the small details that make the biggest difference. These are the habits dentists most often wish their patients knew.</p>
<h2>1. Two minutes, twice a day</h2><p>Most of us brush for far less time than we think. Give each quarter of your mouth about 30 seconds, morning and night.</p>
<h2>2. Soft brush, gentle pressure</h2><p>Scrubbing hard does not clean better and can wear enamel and irritate gums. Angle a soft brush about 45 degrees towards the gumline and use small circles.</p>
<h2>3. Spit, don't rinse</h2><p>Rinsing straight after brushing washes away the toothpaste's active ingredients. Spit out the excess and let the rest keep working.</p>
<h2>4. Clean between your teeth</h2><p>Floss or interdental brushes once a day reach the spaces where plaque likes to hide.</p>
<h2>5. Don't forget your tongue</h2><p>Much of the bacteria behind bad breath lives on the tongue. A gentle scrape each morning helps.</p>
<h2>6. Wait after acidic food</h2><p>After citrus, fizzy drinks or wine, enamel is temporarily softer. Wait around 30 minutes before brushing.</p>
<h2>7. Replace your brush every three months</h2><p>Sooner if the bristles splay. And keep up regular dental check-ups.</p>'''}
for p in POSTS:
    others = [o for o in POSTS if o[0] != p[0]]
    body = f'''
<article>
 <div class="art phead"><nav class="crumb" style="padding-top:0"><a href="index.html">Home</a> / <a href="blogs.html">Blogs</a></nav><h1 class="d" style="font-size:clamp(36px,4.6vw,60px)">{p[3]}</h1><p class="lede">{p[4]}</p></div>
 <div class="cover"><img src="assets/img/{p[1]}" alt="" width="1200" height="1200"></div>
 <div class="art">{ARTS[p[0]]}
  <div class="endcta"><p>Bring the ritual home.</p><a class="btn btn-g" href="toothpaste.html">Shop MorVeda</a></div>
 </div>
</article>
<section class="sec"><div class="wrap"><div class="sh"><h2 class="d">Keep reading</h2><a class="link" href="blogs.html">All blogs{ic('arrow')}</a></div><div class="bgrid" style="grid-template-columns:repeat(2,minmax(0,1fr))">{''.join(f'<a class="post rv" href="{o[0]}"><div class="im"><img src="assets/img/{o[1]}" alt="" loading="lazy" width="1200" height="1200"></div><span class="m" style="margin-top:18px">{o[2]} · {o[5]}</span><h3>{o[3]}</h3></a>' for o in others)}</div></div></section>'''
    layout(p[0], f'{p[3]} · MorVeda', p[4], body, 'blogs')

# ================= CONTACT =================
contact = f'''
<div class="wrap phead"><h1 class="d">We're here to help</h1><p class="lede">Questions about the formula, an order or a partnership? We reply personally on WhatsApp.</p></div>
<section class="wrap ct" style="padding-bottom:clamp(56px,7vw,100px)">
 <div class="cinfo rv">
  <div><b>WhatsApp</b><span style="white-space:nowrap">+91 98224 14886</span></div>
  <div><b>Support hours</b><span>Mon – Sat, 10 am – 6 pm</span></div>
  <div><b>Orders</b><span>Packs of 1, 2 and 3</span></div>
  <a class="btn btn-g" data-wa href="contact.html" style="margin-top:28px">{ic('chat')}Chat on WhatsApp</a>
 </div>
 <form class="f rv d1" id="cf" novalidate>
  <label>Name<input id="fn" autocomplete="name" required><span class="err" id="e-fn"></span></label>
  <label>Phone<input id="fp" type="tel" inputmode="tel" autocomplete="tel" required><span class="err" id="e-fp"></span></label>
  <label>City<input id="fc" autocomplete="address-level2"></label>
  <label>Topic<select id="ft"><option>Product question</option><option>Order help</option><option>Bulk / wholesale</option><option>Dental clinic partnership</option><option>Other</option></select></label>
  <label class="full">Message<textarea id="fm" placeholder="How can we help?"></textarea></label>
  <div class="full"><button class="btn" type="submit" style="width:100%">Continue to WhatsApp</button><p class="note" style="margin:10px 0 0">Your message is prepared for WhatsApp. Nothing is stored on this site.</p></div>
  <div class="ok" id="ok" hidden><p><b>Your message is ready.</b> Tap below to open WhatsApp and send it.</p><a class="btn btn-g" id="okl" href="contact.html">{ic('chat')}Open WhatsApp</a></div>
 </form>
</section>'''
layout('contact.html', 'Contact · MorVeda', 'Contact MorVeda on WhatsApp for product questions, orders and partnerships.', contact, 'contact')

# ================= ABOUT =================
about = f'''
<div class="wrap phead"><h1 class="d" style="max-width:16ch">Where Ayurveda meets the dental chair</h1></div>
<section class="wrap split" style="padding-bottom:clamp(64px,9vw,128px)">
 <div class="media rv"><img data-parallax src="assets/img/lifestyle.jpg" alt="MorVeda on driftwood" loading="lazy" width="1200" height="1914"></div>
 <div>
  <p class="lede rv" style="color:var(--ink);font-size:20px">MorVeda began with a question patients ask dentists every day: which toothpaste should I use?</p>
  <p class="rv">Working closely with a dental office in the US, our founder Dr. Nupur Gupta saw that even in an advanced healthcare system, many people were unsure how to care for their teeth. A few newer brands offered cleaner ingredients, but none brought the time-tested science of Ayurveda together with modern dental technology.</p>
  <p class="rv">So she created one. Formulated with Ayurvedic practitioners, MorVeda is made to suit both Indian and Western routines, and to bring real awareness to oral care.</p>
  <a class="link rv" href="founder.html">Meet our founder{ic('arrow')}</a>
 </div>
</section>
<section class="sec" style="background:var(--soft)">
 <div class="wrap">
  <div class="sh"><div><h2 class="d">What makes MorVeda different</h2></div></div>
  <div class="pillars">
   <div class="pillar rv">{ic('neem')}<h3>Ayurvedic botanicals</h3><p>Herbs Indian households have trusted for generations, chosen with Ayurvedic practitioners.</p></div>
   <div class="pillar rv d1">{ic('hap')}<h3>Hydroxyapatite</h3><p>A biomimetic mineral from the same family that makes up most of your enamel.</p></div>
   <div class="pillar rv d2">{ic('shield')}<h3>Clean by design</h3><p>A toxin-free approach for something you use twice a day, every day of your life.</p></div>
  </div>
 </div>
</section>
<section class="sec">
 <div class="wrap mv">
  <div class="rv"><p>To bring a sense of luxury to natural oral care by combining ancient Ayurvedic principles with refined, modern formulations that nurture both health and ritual.</p></div>
  <div class="rv d1"><p>A wellness brand that balances the oral ecosystem with Ayurvedic herbs, with eco-conscious packaging, clean formulations and ethical sourcing.</p></div>
 </div>
</section>
<section class="sec" style="padding-top:0">
 <div class="wrap" style="max-width:980px">
  <div class="sh"><div><h2 class="d">MorVeda vs a typical toothpaste</h2></div></div>
  <table class="cmp rv"><thead><tr><th scope="col"></th><th scope="col">MorVeda</th><th scope="col">Typical</th></tr></thead><tbody>
   <tr><td>Formulated by a dentist</td><td class="us">Yes</td><td class="th">Varies</td></tr>
   <tr><td>Hydroxyapatite mineral</td><td class="us">Yes</td><td class="th">Rarely</td></tr>
   <tr><td>Ayurvedic botanicals</td><td class="us">Yes</td><td class="th">Sometimes</td></tr>
   <tr><td>Goal</td><td class="us">Balance the oral ecosystem</td><td class="th">Kill all bacteria</td></tr>
  </tbody></table>
  <div style="margin-top:48px"><a class="btn btn-g" href="toothpaste.html">Shop the toothpaste</a></div>
 </div>
</section>'''
layout('about.html', 'About · MorVeda', 'MorVeda brings Ayurvedic botanicals and modern dental science together in a dentist-formulated toothpaste.', about)

# ================= FOUNDER =================
QA = [('Background', 'Dr. Nupur Gupta is a dentist and public health professional. She practised dentistry in India for around six years before moving to the United States.'),
      ('The gap she saw', 'Close to a dental office in the US, the most common question she heard from patients was which toothpaste is best. Even in an advanced healthcare system, many people were not sure how to maintain good oral hygiene.'),
      ('Why she built MorVeda', 'Researching the American market, she found a few newer brands with cleaner ingredients, but none that integrated the age-old science of Ayurveda with modern dental technology.'),
      ('The turning point', 'With no herbal-backed, clean-ingredient toothpaste on the shelf, she decided to formulate one with Ayurvedic practitioners, made for both Western and Indian routines.'),
      ('Today', 'As MorVeda launches, her focus has grown: bringing awareness to oral care in India and busting the myths that hold people back from a healthier smile.')]
founder = f'''
<section class="wrap fhero" style="padding:clamp(40px,6vw,88px) clamp(18px,4vw,48px) clamp(64px,9vw,128px)">
 <figure class="rv"><img src="assets/img/founder.jpg" alt="Dr. Nupur Gupta, founder of MorVeda" width="900" height="1277"></figure>
 <div>
  <h1 class="d rv d1">Dr. Nupur Gupta</h1>
  <p class="lede rv d2">Dentist · Public health professional · Founder of MorVeda</p>
  <p class="big-q rv d3" style="margin-top:36px">“I wanted a toothpaste I could recommend without hesitation.”</p>
 </div>
</section>
<section class="sec" style="padding-top:0">
 <div class="wrap"><div class="qa">{''.join(f'<div class="rv"><h3>{q}</h3><p>{a}</p></div>' for q, a in QA)}</div>
 <div style="margin-top:56px;display:flex;gap:14px;flex-wrap:wrap"><a class="btn btn-g" href="toothpaste.html">Shop MorVeda</a><a class="btn btn-o" href="about.html">About the brand</a></div></div>
</section>'''
layout('founder.html', 'Dr. Nupur Gupta, Founder · MorVeda', 'Meet Dr. Nupur Gupta, dentist and public health professional, and founder of MorVeda.', founder)

# ================= POLICIES =================
TMPL = '<p class="tmpl">Template policy with sample terms for the demo. Please have it reviewed by a legal advisor before launch.</p>'
POL = {
'privacy-policy.html': ('Privacy policy', '''<p>MorVeda ("we", "us") respects your privacy. This policy explains what we collect when you visit our website or contact us, and how we use it.</p>
<h2>Information we collect</h2><ul><li>Details you share directly, such as your name, phone number, city and message, when you contact us on WhatsApp or through our form.</li><li>Order and delivery details, such as your shipping address.</li><li>Basic technical data, such as device type and pages visited, if analytics tools are used.</li></ul>
<h2>How we use it</h2><ul><li>To answer questions and process orders.</li><li>To arrange delivery and provide support.</li><li>To send offers, only where you have agreed.</li><li>To improve our website and products.</li></ul>
<h2>Sharing</h2><p>We do not sell your personal information. We share it only with service providers who help us run the business, such as courier and payment partners, and where required by law.</p>
<h2>WhatsApp</h2><p>Messages you send us on WhatsApp are also handled under WhatsApp's own terms and privacy policy.</p>
<h2>Your rights</h2><p>You may ask us to access, correct or delete your information at any time by messaging us on WhatsApp at +91 98224 14886.</p>'''),
'terms.html': ('Terms & conditions', '''<p>By using this website or buying MorVeda products, you agree to these terms.</p>
<h2>Products</h2><p>We aim to describe our products accurately. Images are for illustration and packaging may vary slightly. Product information is not a substitute for professional dental advice.</p>
<h2>Orders and pricing</h2><p>Orders are placed on WhatsApp and confirmed by us before payment. Prices are in Indian rupees and include all taxes. We may decline or cancel an order, for example if stock is unavailable, and will refund any amount paid.</p>
<h2>Payments</h2><p>Payment options are shared when we confirm your order.</p>
<h2>Intellectual property</h2><p>The MorVeda name, logo, packaging, images and content belong to MorVeda and may not be used without permission.</p>
<h2>Liability</h2><p>To the extent permitted by law, our total liability is limited to the amount you paid for the product concerned.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of India.</p>'''),
'shipping-policy.html': ('Shipping policy', '''<h2>Where we ship</h2><p>We ship across India. For international orders, please message us on WhatsApp.</p>
<h2>Charges</h2><p>Shipping is free on orders above ₹499. A flat fee of ₹49 applies to orders below ₹499.</p>
<h2>Dispatch</h2><p>Orders are dispatched within 1–2 business days of payment confirmation.</p>
<h2>Delivery time</h2><p>Delivery usually takes 3–7 business days depending on your pincode. Remote areas may take longer.</p>
<h2>Tracking</h2><p>We share tracking details on WhatsApp once your order ships.</p>'''),
'return-refund.html': ('Return & refund policy', '''<h2>Hygiene products</h2><p>For hygiene and safety reasons, opened or used oral care products cannot be returned.</p>
<h2>Damaged, leaking or wrong items</h2><p>If your order arrives damaged or incorrect, message us on WhatsApp within 48 hours of delivery with your order details and photos or an unboxing video. We will send a replacement or a refund.</p>
<h2>Refund timeline</h2><p>Approved refunds are processed to the original payment method within 5–7 business days.</p>'''),
'cancellation-policy.html': ('Cancellation policy', '''<h2>Before dispatch</h2><p>You can cancel any time before your order is dispatched by messaging us on WhatsApp. We refund the full amount within 5–7 business days.</p>
<h2>After dispatch</h2><p>Shipped orders cannot be cancelled. If an item arrives damaged or wrong, our return & refund policy applies.</p>
<h2>Cancellations by MorVeda</h2><p>We may cancel an order if stock is unavailable, payment cannot be verified or delivery is not possible to your address. You will receive a full refund.</p>'''),
'disclaimer.html': ('Disclaimer', '''<p>Information on this website, including our blogs, is for general education only. It is not medical or dental advice and does not replace a consultation with a qualified dentist.</p>
<p>MorVeda toothpaste is a cosmetic oral care product. It is not intended to diagnose, treat, cure or prevent any disease. Individual experiences may vary.</p>
<p>If you have a dental condition or allergies, are pregnant, or are choosing a toothpaste for a child, consult your dentist. Read the ingredient list on the pack and stop using the product if irritation occurs.</p>
<p>References to Ayurveda describe traditional practices and are not claims of clinical efficacy.</p>''')}
for f, (t, b) in POL.items():
    nav = ''.join(f'<a href="{h}">{n}</a>' for h, n in POLICIES)
    body = f'''<div class="wrap"><nav class="crumb"><a href="index.html">Home</a> / Policies</nav><div class="phead" style="padding-top:24px"><h1 class="d">{t}</h1><p class="note">Last updated: December {YEAR}</p></div>
<div class="pol"><nav aria-label="Policies">{nav}</nav><div class="body">{TMPL}{b}<p style="margin-top:2em">Questions? Message us on WhatsApp at <span style="white-space:nowrap">+91 98224 14886</span>.</p></div></div></div>'''
    layout(f, f'{t} · MorVeda', f'MorVeda {t.lower()}.', body)

print('built', len(list(ROOT.glob('*.html'))), 'pages')
