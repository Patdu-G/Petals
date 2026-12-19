"""
Petals product catalog: the rich details for each product page.

The database (petals.db) holds what the shop needs to sell: id, name, brand,
base price, main image, category. This file holds what the product page needs
to look good: gallery, accords, notes and description.

Keyed by the URL slug, e.g.  /althair-info.html  ->  "althair"
Accord = (label, strength %, bar colour, text colour)
Note   = (name, image file in /static)
"""

# Price multiplier for each bottle size (100 ml is the base price)
SIZE_MULTIPLIER = {"100": 1.0, "200": 1.9, "300": 2.7}

PRODUCTS = {
    "bal-afrique": {
        "name": "Bal D'Afrique", "brand": "Byredo", "price": 1445, "category": "Niche",
        "image": "bal-pic.webp",
        "gallery": ["bal-pic.webp", "bal-pic4.png", "bal-pic2.jpg", "bal-pic3.webp"],
        "accords": [
            ("woody", 100, "#6d4c41", "#fff"), ("aromatic", 95, "#4d9e88", "#fff"),
            ("earthy", 90, "#756653", "#fff"), ("violet", 85, "#b388eb", "#fff"),
            ("floral", 80, "#f48fb1", "#fff"), ("powdery", 75, "#eeddcc", "#444"),
            ("fresh", 70, "#cceeee", "#444"), ("green", 65, "#81c784", "#fff"),
        ],
        "notes": {
            "top": [("African Marigold", "marigold.jpg"), ("Bergamot", "bergamot.avif"), ("Agathosma", "agathosma.jpg")],
            "middle": [("Violet", "violet-pic.jpg"), ("Cyclamen", "cyclamen-pic.jpg")],
            "base": [("Vetiver", "vetiver-pic.jpg"), ("Cedar", "cedarwood-pic.jpg")],
        },
        "reviews": [
            ("@User123", "Absolutely stunning scent!", "bal-review.png"),
            ("@FragranceLvr", "Spicy, sweet, and lasts all day.", "bal-review2.png"),
        ],
    },
    "babycat": {
        "name": "Babycat", "brand": "Yves Saint Laurent", "price": 1445, "category": "Designer",
        "image": "baby-pic3.png",
        "gallery": ["baby-pic3.png", "baby-pic.png", "baby-pic1.png", "baby-pic2.png"],
        "accords": [
            ("vanilla", 100, "#f8f976", "#464646"), ("fresh spicy", 88, "#a8ec77", "#464646"),
            ("warm spicy", 80, "#e67965", "#fff"), ("leather", 75, "#a57668", "#fff"),
        ],
        "notes": {
            "top": [("Black & Pink Pepper", "bp pepper.jpg"), ("Black Pepper", "pepper.avif"), ("Elemi", "elemi.webp")],
            "middle": [("Olibanum", "olibanum.webp"), ("Saffron", "saffron.webp")],
            "base": [("Bourbon Vanilla", "bvanilla.jpg"), ("Suede", "suede.jpg")],
        },
        "reviews": [
            ("@User123", "Absolutely stunning scent!", "bal-review.png"),
            ("@FragranceLvr", "Spicy, sweet, and lasts all day.", "bal-review2.png"),
        ],
    },
    "althair": {
        "name": "Althair", "brand": "Parfums De Marly", "price": 1445, "category": "Niche",
        "image": "alt-pic1.png",
        "gallery": ["alt-pic1.png", "alt-pic.png", "alt-pic2.png", "alt-pic3.png"],
        "description": "<b>Althaïr</b> explores a majestic, subtle and surprisingly fresh vanilla.",
        "accords": [
            ("sweet", 98, "#ef585b", "#fff"), ("vanilla", 89, "#fcfaaf", "#666"),
            ("warm spicy", 82, "#d66529", "#fff"), ("cinnamon", 75, "#c0936b", "#fff"),
            ("aromatic", 63, "#93cdbb", "#666"),
        ],
        "notes": {"top": [("Bourbon Vanilla", "bvanilla.jpg")]},
    },
    "torino21": {
        "name": "Torino 21", "brand": "Xerjoff", "price": 1445, "category": "Niche",
        "image": "torino-pic.webp",
        "gallery": ["torino-pic.webp", "torino-pic1.webp", "torino-pic3.png", "torino-pic2.png"],
        "description": "<b>Inspired</b> by the highly competitive world of professional tennis.",
        "accords": [
            ("aromatic", 100, "#449282", "#fff"), ("fresh spicy", 92, "#47a59b", "#fff"),
            ("green", 82, "#61a773", "#fff"), ("citrus", 72, "#a7cced", "#fff"),
            ("musky", 68, "#dbcae1", "#fff"),
        ],
        "notes": {"top": [("Mint", "mint.jpg"), ("Basil", "basil.jpg")]},
    },
    "dylan-blue": {
        "name": "Dylan Blue", "brand": "Versace", "price": 1445, "category": "Designer",
        "image": "dylan-pic2.png",
        "gallery": ["dylan-pic2.png", "dylan-pic3.png", "dylan-pic.png", "dylan-pic4.png"],
        "description": (
            "<b>Versace Dylan Blue</b> is the essence of the Versace man today. It is full of character and "
            "individuality, an expression of man’s strength and charisma. Inspired by the Mediterranean sea — "
            "strong &amp; sensual. A highly distinctive woody-aromatic-fougère fragrance with hints of bergamot and "
            "fine citrus, patchouli for powerful warmth, and musk for an intense and sensual drydown."
            "<br><br>A strong, masculine fragrance, Dylan Blue encapsulates the sensual scents of the Mediterranean. "
            "The fragrance with strong aquatic notes is refreshed with citrus hints of bergamot and grapefruit, "
            "enriched with spicy notes of rare saffron and musky base notes."
        ),
        "accords": [
            ("amber", 100, "#c55a0a", "#fff"), ("citrus", 92, "#f8f976", "#666"),
            ("fresh spicy", 85, "#eaff93", "#666"), ("musky", 78, "#cbe4dd", "#666"),
            ("aquatic", 75, "#b6e5f8", "#666"), ("warm spicy", 60, "#d7835a", "#fff"),
            ("woody", 55, "#b09b89", "#fff"), ("fresh", 48, "#e1f5f0", "#666"),
            ("aromatic", 43, "#b5d3c9", "#666"), ("smoky", 40, "#bcb5ba", "#666"),
        ],
        "notes": {
            "top": [("Calabrian Bergamot", "calabarian.jpg"), ("Water Note", "aqua.jpeg"),
                    ("Grapefruit", "grapefruit.jpg"), ("Fig Leaf", "fig.jpg")],
            "middle": [("Ambroxan", "ambroxan.png"), ("Black Pepper", "pepper.avif"), ("Patchouli", "patchouli.webp"),
                       ("Violet Leaf", "violetleaf.jpg"), ("Papyrus", "papyrus.jpg")],
            "base": [("Incense", "incense.jpg"), ("Musk", "musk.jpeg"), ("Tonka Bean", "tonka.jpg"), ("Saffron", "saffron.webp")],
        },
    },
    "pour-homme": {
        "name": "Pour Homme", "brand": "Versace", "price": 1445, "category": "Designer",
        "image": "pourpic2.png",
        "gallery": ["pourpic2.png", "pourpic.png", "pourpic1.png", "pour-pic.png"],
        "description": 'In the words of <b>Donatella Versace</b>, "I sought an intense and decided fragrance."',
        "accords": [
            ("citrus", 100, "#f8f976", "#333"), ("aromatic", 75, "#7bb0aa", "#333"),
            ("fresh spicy", 70, "#b6e88e", "#333"), ("floral", 55, "#fbcad2", "#333"),
        ],
        "notes": {"top": [("Lemon", "lemon.avif"), ("Neroli", "neroli.jpg")]},
    },
}

# Look up a product's details by its name (as stored in the database)
BY_NAME = {details["name"]: details for details in PRODUCTS.values()}
