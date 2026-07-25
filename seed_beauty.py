import sqlite3

conn = sqlite3.connect('data/database.db')
cur = conn.cursor()

beauty_products = [
    {'name': 'Anti-Acne Serum', 'desc': 'Targeted blemish control with botanical extracts. Oil-free formula.', 'usd': 18, 'pkr': 5004, 'cat': 'Skincare', 'brand': 'HERBS & FACTOR', 'img': '/static/images/beauty/anti-acne-serum.jpg'},
    {'name': 'Hand & Foot Whitening Cream', 'desc': 'Brightening cream for hands and feet. Lightweight, non-greasy.', 'usd': 12, 'pkr': 3336, 'cat': 'Body Care', 'brand': 'HERBS & FACTOR', 'img': '/static/images/beauty/hand-foot-whitening-cream.jpg'},
    {'name': 'Enzyme Green Tea Powder Cleanser', 'desc': 'Gentle enzymatic cleansing powder with sencha green tea. Refines pores.', 'usd': 28, 'pkr': 7784, 'cat': 'Skincare', 'brand': 'VELY VELY', 'img': '/static/images/beauty/enzyme-green-tea-powder-cleanser.jpg'},
    {'name': 'Protein Silk Skin Cream', 'desc': 'Glow and nutrition face cream with silk proteins. Dewy finish.', 'usd': 35, 'pkr': 9730, 'cat': 'Skincare', 'brand': 'VELY VELY', 'img': '/static/images/beauty/protein-silk-skin-cream.jpg'},
    {'name': 'Flawless Concealer Set', 'desc': 'Full-coverage liquid concealer in 3 buildable nude shades.', 'usd': 22, 'pkr': 6116, 'cat': 'Makeup', 'brand': 'VELY VELY', 'img': '/static/images/beauty/flawless-concealer-set.jpg'},
    {'name': 'Fermented Balancing Mist', 'desc': 'Hydrating facial mist with fermented botanicals. Balances skin.', 'usd': 25, 'pkr': 6950, 'cat': 'Skincare', 'brand': 'VELY VELY', 'img': '/static/images/beauty/fermented-balancing-mist.jpg'},
    {'name': 'Powder Cleanser Duo Set', 'desc': 'Salting Milk + Enzyme Green Tea cleansers. Complete routine.', 'usd': 45, 'pkr': 12510, 'cat': 'Skincare', 'brand': 'VELY VELY', 'img': '/static/images/beauty/powder-cleanser-duo-set.jpg'},
    {'name': 'Collagen Booster Serum', 'desc': 'Firming collagen serum for plump, youthful skin.', 'usd': 30, 'pkr': 8340, 'cat': 'Skincare', 'brand': 'SURUM', 'img': '/static/images/beauty/collagen-booster-serum.jpg'},
    {'name': 'Glass Skin Discovery Kit', 'desc': '5-piece glass skin starter set with SPF. Complete K-beauty routine.', 'usd': 38, 'pkr': 10564, 'cat': 'Skincare', 'brand': 'PEACH & LILY', 'img': '/static/images/beauty/glass-skin-discovery-kit.jpg'},
    {'name': 'Glass Skin Kit Deluxe', 'desc': 'Deluxe edition of the iconic glass skin kit. Award-winning.', 'usd': 42, 'pkr': 11676, 'cat': 'Skincare', 'brand': 'PEACH & LILY', 'img': '/static/images/beauty/glass-skin-kit-deluxe.jpg'},
    {'name': 'Cloudberry Glow Lip + Cheek Balm', 'desc': 'Multi-use balm stick with sheer rosy flush on lips and cheeks.', 'usd': 16, 'pkr': 4448, 'cat': 'Makeup', 'brand': 'PEACH & LILY', 'img': '/static/images/beauty/cloudberry-glow-lip-cheek-balm.jpg'},
    {'name': 'Long-Lasting Eyeliner Pen', 'desc': 'Precision liquid eyeliner, ultra-fine felt tip. Waterproof 24H.', 'usd': 14, 'pkr': 3892, 'cat': 'Makeup', 'brand': 'WLICON', 'img': '/static/images/beauty/long-lasting-eyeliner-pen.jpg'},
    {'name': 'K-Beauty Skincare Collection', 'desc': 'Full cleanser, toner, moisturiser and serum set for radiant skin.', 'usd': 55, 'pkr': 15290, 'cat': 'Skincare', 'brand': 'PEACH & LILY', 'img': '/static/images/beauty/k-beauty-skincare-collection.jpg'},
    {'name': 'Complete Glow Routine Set', 'desc': 'Full 8-piece collection for head-to-toe glass skin results.', 'usd': 85, 'pkr': 23630, 'cat': 'Skincare', 'brand': 'PEACH & LILY', 'img': '/static/images/beauty/complete-glow-routine-set.jpg'},
    {'name': 'Glass Skin Refining Serum', 'desc': 'Translucent + luminous serum that visibly refines pores and texture.', 'usd': 32, 'pkr': 8896, 'cat': 'Skincare', 'brand': 'PEACH & LILY', 'img': '/static/images/beauty/glass-skin-refining-serum.jpg'},
    {'name': 'Metallic Velvet Lip Gloss Duo', 'desc': 'Rich metallic finish in warm mauve + deep copper. Long-wearing.', 'usd': 20, 'pkr': 5560, 'cat': 'Makeup', 'brand': 'LUXE', 'img': '/static/images/beauty/metallic-velvet-lip-gloss-duo.jpg'},
    {'name': 'Vitamin C Glow Set', 'desc': 'Brightening duo: Vitamin C moisturiser + oil-free eye serum.', 'usd': 25, 'pkr': 6950, 'cat': 'Skincare', 'brand': 'MUICIN', 'img': '/static/images/beauty/vitamin-c-glow-set.jpg'},
    {'name': 'Luminous Silk Foundation', 'desc': 'Buildable medium-to-full coverage. Satin finish, all skin types.', 'usd': 18, 'pkr': 5004, 'cat': 'Makeup', 'brand': 'MUICIN', 'img': '/static/images/beauty/luminous-silk-foundation.jpg'},
    {'name': 'Everyday Make-Up Set', 'desc': '3-piece starter: BB cream, setting powder and concealer.', 'usd': 35, 'pkr': 9730, 'cat': 'Makeup', 'brand': 'MUICIN', 'img': '/static/images/beauty/everyday-make-up-set.jpg'},
]

for p in beauty_products:
    cur.execute('''
        INSERT INTO products (name, description, price_usd, price_pkr, category, image, stock, is_featured, brand)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (p['name'], p['desc'], p['usd'], p['pkr'], p['cat'], p['img'], 100, 0, p['brand']))

conn.commit()
conn.close()
print(f'Inserted {len(beauty_products)} beauty products successfully!')