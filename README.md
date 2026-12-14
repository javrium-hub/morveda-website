# MorVeda storefront (demo template)

A static e-commerce template for MorVeda Herbal Toothpaste. Every **Buy now** button opens WhatsApp (+91 98224 14886) with the order already filled in. There is no cart or payment gateway yet.

## Pages

| Menu | Footer |
|---|---|
| `index.html` Home (photo banner) | `about.html` About us |
| `toothpaste.html` Collection (tabs + quick view) | `founder.html` Founder |
| `product.html` Full product details | |
| `blogs.html` + 3 articles | `privacy-policy.html`, `terms.html`, `shipping-policy.html`, `return-refund.html`, `cancellation-policy.html`, `disclaimer.html` |
| `contact.html` | |

## Structure

```
index.html … (16 pages)
assets/css/style.css   theme (colours, type, layout)
assets/js/main.js      WhatsApp ordering, packs, product page, reviews, forms
assets/js/hero3d.js    360° product viewer (and an optional 3D hero scene) (Three.js r149 from jsDelivr)
assets/img/            logo, product shots, founder photo, 3D tube texture
build.py               optional: regenerates all pages from one shared header/footer
```

## Deploy

- **GitHub Pages:** push this folder to a repo, then Settings → Pages → Deploy from branch → `main` / root.
- **Vercel / Netlify:** import the repo; no build command, output directory is the root.

## Editing

- **Prices and packs:** `PACKS` at the top of `assets/js/main.js`.
- **WhatsApp number:** `WA` at the top of `assets/js/main.js`.
- **Header, footer or any page text:** edit `build.py` and run `python3 build.py`, or edit the `.html` files directly (then don't re-run the build).

## Replace before launch

Items marked with a yellow **Sample** tag are demo content:
- Reviews, rating (4.8 · 126) and review photos
- UGC videos (Video #1–#5): put MP4s in `assets/video/` and set `video:` (and an optional `poster:`) for each item in the `UGC` list in `assets/js/main.js`
- Ingredient amounts (use the approved formula)
- Prices, ₹499 free-shipping rule, ₹49 shipping fee, 5% UPI offer, delivery times
- Manufacturer name and address (Product information)
- Policy pages (have them reviewed by a legal advisor)

## Icons

- Interface icons: [Tabler Icons](https://tabler.io/icons) (MIT licence).
- Visa and Mastercard marks: [Simple Icons](https://simpleicons.org) (CC0).
- UPI and RuPay are text badges. Public-domain logos are on Wikimedia Commons (`File:UPI-Logo-vector.svg`, `File:RuPay.svg`) if you want to swap them in.
