import sqlite3

conn = sqlite3.connect('data/database.db')
cur = conn.cursor()

bags_products = [
    {'name': 'Grey Woven Tassel Handbag', 'desc': 'Elegant grey woven leather handbag with gold charm tassel & crossbody strap.', 'usd': 35, 'pkr': 9800, 'cat': 'Handbags', 'tag': 'Handbag', 'img': '/static/images/bags/grey-woven-tassel-handbag.jpg', 'badge': 'Bestseller'},
    {'name': 'Brown Vintage Leather Handbag', 'desc': 'Rich tan brown vintage leather bag with tassel zip & structured frame.', 'usd': 42, 'pkr': 11760, 'cat': 'Handbags', 'tag': 'Handbag', 'img': '/static/images/bags/brown-vintage-leather-handbag.jpg', 'badge': 'Popular'},
    {'name': 'Camel Soft Leather Hobo Bag', 'desc': 'Slouchy camel leather hobo bag with whipstitch detail & dual handles.', 'usd': 38, 'pkr': 10640, 'cat': 'Handbags', 'tag': 'Hobo Bag', 'img': '/static/images/bags/camel-soft-leather-hobo-bag.jpg', 'badge': 'New'},
    {'name': 'Dark Brown Monogram Shoulder Bag', 'desc': 'Classic dark brown monogram print shoulder bag with gold chain strap.', 'usd': 55, 'pkr': 15400, 'cat': 'Handbags', 'tag': 'Shoulder Bag', 'img': '/static/images/bags/dark-brown-monogram-shoulder-bag.jpg', 'badge': 'Trending'},
    {'name': 'Burgundy Leather Bucket Bag', 'desc': 'Structured burgundy leather bucket bag with gold lock detail & drawstring top.', 'usd': 48, 'pkr': 13440, 'cat': 'Handbags', 'tag': 'Bucket Bag', 'img': '/static/images/bags/burgundy-leather-bucket-bag.jpg', 'badge': 'Popular'},
    {'name': 'Bronze Stitched Leather Handbag', 'desc': 'Metallic bronze handbag with geometric stitch pattern & tassel charm.', 'usd': 40, 'pkr': 11200, 'cat': 'Handbags', 'tag': 'Handbag', 'img': '/static/images/bags/bronze-stitched-leather-handbag.jpg', 'badge': 'New'},
    {'name': 'Black & Red Embossed Tassel Bag', 'desc': 'Pair of embossed leather bags — classic black & deep red with tassel zip.', 'usd': 44, 'pkr': 12320, 'cat': 'Handbags', 'tag': 'Handbag', 'img': '/static/images/bags/black-red-embossed-tassel-bag.jpg', 'badge': 'Bestseller'},
    {'name': 'Charm Pendant Handbag — 3 Colours', 'desc': 'Available in black, grey & red — structured bag with star & pearl charm pendant.', 'usd': 32, 'pkr': 8960, 'cat': 'Handbags', 'tag': 'Handbag', 'img': '/static/images/bags/charm-pendant-handbag-3-colours.jpg', 'badge': 'Sale'},
    {'name': 'LV Monogram Tote — 3 Styles', 'desc': 'Iconic LV monogram tote in damier ebene, damier azur & red — gold hardware.', 'usd': 120, 'pkr': 33600, 'cat': 'Luxury', 'tag': 'Luxury Tote', 'img': '/static/images/bags/lv-monogram-tote-3-styles.jpg', 'badge': 'Luxury'},
    {'name': 'Designer Mini Bag Collection', 'desc': 'Curated set — Hermes Kelly, LV Speedy & Chanel Classic Flap in blush pink.', 'usd': 150, 'pkr': 42000, 'cat': 'Luxury', 'tag': 'Designer', 'img': '/static/images/bags/designer-mini-bag-collection.jpg', 'badge': 'Luxury'},
    {'name': 'Navy Quilted Chain Tote', 'desc': 'Navy blue quilted leather tote with silver chain strap & CC logo clasp.', 'usd': 135, 'pkr': 37800, 'cat': 'Luxury', 'tag': 'Luxury Tote', 'img': '/static/images/bags/navy-quilted-chain-tote.jpg', 'badge': 'Luxury'},
    {'name': 'Gucci GG Supreme Hobo Bag', 'desc': 'Gucci GG supreme canvas hobo with tan leather trim & gold chain detail.', 'usd': 145, 'pkr': 40600, 'cat': 'Luxury', 'tag': 'Gucci', 'img': '/static/images/bags/gucci-gg-supreme-hobo-bag.jpg', 'badge': 'Luxury'},
    {'name': 'Gucci Black Guccissima Tote', 'desc': 'All-black Guccissima embossed leather tote with gold hardware & crossbody strap.', 'usd': 160, 'pkr': 44800, 'cat': 'Luxury', 'tag': 'Gucci', 'img': '/static/images/bags/gucci-black-guccissima-tote.jpg', 'badge': 'Luxury'},
    {'name': 'Gucci GG Marmont Shoulder Bag', 'desc': 'Gucci GG canvas & brown leather Marmont bag with iconic double G gold clasp.', 'usd': 155, 'pkr': 43400, 'cat': 'Luxury', 'tag': 'Gucci', 'img': '/static/images/bags/gucci-gg-marmont-shoulder-bag.jpg', 'badge': 'Luxury'},
    {'name': 'Dark Croc Embossed Luxury Bag', 'desc': 'Statement dark brown croc-embossed structured bag — runway-inspired design.', 'usd': 140, 'pkr': 39200, 'cat': 'Luxury', 'tag': 'Designer', 'img': '/static/images/bags/dark-croc-embossed-luxury-bag.jpg', 'badge': 'Luxury'},
    {'name': 'Multi-Colour Leather Tote Collection', 'desc': 'Set of colourful structured leather totes in pink, orange, green, black & grey.', 'usd': 45, 'pkr': 12600, 'cat': 'Tote', 'tag': 'Tote Bag', 'img': '/static/images/bags/multi-colour-leather-tote-collection.jpg', 'badge': 'Bestseller'},
    {'name': 'Tan Genuine Leather Tote Bag', 'desc': 'Spacious tan full-grain leather tote with open top & sturdy rolled handles.', 'usd': 50, 'pkr': 14000, 'cat': 'Tote', 'tag': 'Tote Bag', 'img': '/static/images/bags/tan-genuine-leather-tote-bag.jpg', 'badge': 'New'},
    {'name': 'Damask Print Canvas Tote Bag', 'desc': 'Cream canvas tote with elegant damask print & brown leather trim handles.', 'usd': 30, 'pkr': 8400, 'cat': 'Tote', 'tag': 'Tote Bag', 'img': '/static/images/bags/damask-print-canvas-tote-bag.jpg', 'badge': 'Popular'},
]

for p in bags_products:
    cur.execute('''
        INSERT INTO products (name, description, price_usd, price_pkr, category, image, stock, is_featured, tag, badge)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (p['name'], p['desc'], p['usd'], p['pkr'], p['cat'], p['img'], 100, 0, p['tag'], p['badge']))

conn.commit()
conn.close()
print(f'Inserted {len(bags_products)} bags products successfully!')