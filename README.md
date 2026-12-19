# Petals

Niche and designer fragrance e-commerce website, built with **Flask**, **SQLite** and **Bootstrap 5**.

The design takes its cues from Byredo (stark, monochrome, lots of space) and Abbott NYC (warm paper tones and photos of the raw ingredients behind each scent).

## Features

- **Accounts:** register and log in (passwords are hashed with Werkzeug).
- **Homepage:** full-screen campaign panels that stack as you scroll, bestsellers, shop-by-ingredient tiles and a brand story.
- **Collections:** Fresh, Men's and Winter category pages with a price filter and swipe navigation on phones, plus an Explore page.
- **Search:** by name, brand, description or note (e.g. *vanilla*, *bergamot*).
- **Product pages:** gallery, 100 / 200 / 300 ml sizes, main accords and top / heart / base notes.
- **Bag and checkout:** stock checks, server-side pricing, and card / GCash / cash on delivery (demo only, no real payments).
- **Responsive:** every page works on desktop and mobile.

## Run it locally

```bash
git clone https://github.com/Patdu-G/Petals.git
cd Petals
python -m venv venv
venv\Scripts\activate          # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Then open **http://localhost:5000** and create an account.

On the first run the app creates `petals.db` and fills it with the products from `catalog.py`. Accounts (`users.json`) and orders (`order.json`) are created as people use the site and are kept out of Git.

## Project structure

```
app.py               Flask routes: accounts, shop pages, bag, checkout, search
catalog.py           Product details: gallery, accords, notes, descriptions
stocks.json          Stock per product id
templates/
  base.html          Shared navbar, footer and modals
  auth_base.html     Shared split-screen layout for login / register
  website.html       Homepage
  category.html      Shared layout for Fresh / Men's / Winter
  product_details.html
  explore.html       Explore + search results
  cart.html, checkout.html, order_success.html
static/
  petals.css         The Petals theme on top of Bootstrap
  fonts/             Jost + Cormorant Garamond (self-hosted)
  ...                Product photos, ingredient photos, campaign videos
```

### Adding a product page

1. Add an entry to `PRODUCTS` in `catalog.py` (the key is the URL slug, e.g. `"sauvage"` → `/sauvage-info.html`).
2. Restart the app. It adds the product to the database and gives it a starting stock in `stocks.json`.

## Notes

- This is a school project and a demo store. Checkout does not take real payments.
- Product names and photos belong to their respective fragrance houses.
