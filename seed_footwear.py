import sqlite3

conn = sqlite3.connect('data/database.db')
cur = conn.cursor()

footwear_products = [
    {'name': 'Classic Black Leather Loafers', 'desc': 'Premium pebbled leather with polka-dot lining & metal buckle detail.', 'usd': 22, 'pkr': 6160, 'cat': 'Men Shoes', 'tag': 'Loafers', 'img': '/static/images/footwear/classic-black-leather-loafers.jpg', 'badge': 'Bestseller'},
    {'name': 'Croc Tassel Slip-On Loafers', 'desc': 'Patent croc-embossed leather with statement tassel front detail.', 'usd': 28, 'pkr': 7840, 'cat': 'Men Shoes', 'tag': 'Loafers', 'img': '/static/images/footwear/croc-tassel-slip-on-loafers.jpg', 'badge': 'New'},
    {'name': 'Sport Fashion White Sneakers', 'desc': 'Clean white canvas with bold tri-colour stripe accent on the side.', 'usd': 18, 'pkr': 5040, 'cat': 'Men Shoes', 'tag': 'Sneakers', 'img': '/static/images/footwear/sport-fashion-white-sneakers.jpg', 'badge': 'Popular'},
    {'name': 'Classic Brown High-Top Boots', 'desc': 'Suede high-top with metal H-buckle strap & lace-up design.', 'usd': 32, 'pkr': 8960, 'cat': 'Men Shoes', 'tag': 'Boots', 'img': '/static/images/footwear/classic-brown-high-top-boots.jpg', 'badge': 'New'},
    {'name': 'Fashion Chunky Velcro Sneakers', 'desc': 'Multi-colour chunky sole sneakers with velcro strap & bold panels.', 'usd': 20, 'pkr': 5600, 'cat': 'Men Shoes', 'tag': 'Sneakers', 'img': '/static/images/footwear/fashion-chunky-velcro-sneakers.jpg', 'badge': 'Trending'},
    {'name': 'Vangelo Patent Croc Loafers', 'desc': 'Luxury Italian-inspired patent leather with croc embossing & gold trim.', 'usd': 45, 'pkr': 12600, 'cat': 'Men Shoes', 'tag': 'Formal', 'img': '/static/images/footwear/vangelo-patent-croc-loafers.jpg', 'badge': 'Bestseller'},
    {'name': 'Brown Leather Boat Shoes', 'desc': 'Classic tan leather boat shoes with contrasting lace & white sole.', 'usd': 26, 'pkr': 7280, 'cat': 'Men Shoes', 'tag': 'Casual', 'img': '/static/images/footwear/brown-leather-boat-shoes.jpg', 'badge': 'New'},
    {'name': 'Navy Canvas Espadrilles', 'desc': 'Lightweight navy slip-on with jute rope sole & red tab accent.', 'usd': 16, 'pkr': 4480, 'cat': 'Men Shoes', 'tag': 'Casual', 'img': '/static/images/footwear/navy-canvas-espadrilles.jpg', 'badge': 'Popular'},
    {'name': 'White Floral Comfort Flats', 'desc': 'Soft white leather flats with crystal flower brooch on toe.', 'usd': 16, 'pkr': 4480, 'cat': 'Women Shoes', 'tag': 'Flats', 'img': '/static/images/footwear/white-floral-comfort-flats.jpg', 'badge': 'Bestseller'},
    {'name': 'Black Bow Tie Moccasins', 'desc': 'Classic black leather moccasins with dainty bow detail on vamp.', 'usd': 18, 'pkr': 5040, 'cat': 'Women Shoes', 'tag': 'Moccasins', 'img': '/static/images/footwear/black-bow-tie-moccasins.jpg', 'badge': 'New'},
    {'name': 'Floral Wedge Comfort Sandals', 'desc': 'Beige open-toe sandals with 3D floral accent on strap.', 'usd': 15, 'pkr': 4200, 'cat': 'Women Shoes', 'tag': 'Sandals', 'img': '/static/images/footwear/floral-wedge-comfort-sandals.jpg', 'badge': 'Popular'},
    {'name': 'White Sunflower Ankle Strap Heels', 'desc': 'Elegant white & copper heels with gold sunflower embellishment.', 'usd': 24, 'pkr': 6720, 'cat': 'Women Shoes', 'tag': 'Heels', 'img': '/static/images/footwear/white-sunflower-ankle-strap-heels.jpg', 'badge': 'Trending'},
    {'name': 'Nude Double Strap Stilettos', 'desc': 'Minimal beige leather stilettos with elegant double cross strap.', 'usd': 28, 'pkr': 7840, 'cat': 'Women Shoes', 'tag': 'Heels', 'img': '/static/images/footwear/nude-double-strap-stilettos.jpg', 'badge': 'New'},
    {'name': 'Crisscross Ballet Flats', 'desc': 'Available in black, nude & red — crisscross ankle strap ballet flat.', 'usd': 14, 'pkr': 3920, 'cat': 'Women Shoes', 'tag': 'Ballet Flats', 'img': '/static/images/footwear/crisscross-ballet-flats.jpg', 'badge': 'Bestseller'},
    {'name': 'Royal Blue Cage Stilettos', 'desc': 'Bold cobalt satin cage-style high heel sandals with ankle strap.', 'usd': 26, 'pkr': 7280, 'cat': 'Women Shoes', 'tag': 'Heels', 'img': '/static/images/footwear/royal-blue-cage-stilettos.jpg', 'badge': 'Sale'},
    {'name': 'Classic Red Patent Pumps', 'desc': 'Iconic glossy red patent leather pointed-toe pump — timeless elegance.', 'usd': 30, 'pkr': 8400, 'cat': 'Women Shoes', 'tag': 'Pumps', 'img': '/static/images/footwear/classic-red-patent-pumps.jpg', 'badge': 'Popular'},
    {'name': 'Fuchsia Satin Stiletto Pump', 'desc': 'Vibrant hot pink satin pump with pointed toe & slim stiletto heel.', 'usd': 28, 'pkr': 7840, 'cat': 'Women Shoes', 'tag': 'Pumps', 'img': '/static/images/footwear/fuchsia-satin-stiletto-pump.jpg', 'badge': 'New'},
    {'name': 'Black Block Heel Oxfords', 'desc': 'Sleek black leather oxford with lace-up front and chunky block heel.', 'usd': 24, 'pkr': 6720, 'cat': 'Women Shoes', 'tag': 'Oxford Heels', 'img': '/static/images/footwear/black-block-heel-oxfords.jpg', 'badge': 'Bestseller'},
    {'name': 'Ivory Satin Ruffle Pumps', 'desc': 'Soft ivory satin with delicate ruffle detail and peep-toe design.', 'usd': 26, 'pkr': 7280, 'cat': 'Women Shoes', 'tag': 'Heels', 'img': '/static/images/footwear/ivory-satin-ruffle-pumps.jpg', 'badge': 'New'},
    {'name': 'Tan Crossover Platform Sandals', 'desc': 'Comfortable tan platform sandals with wide cross-strap vamp design.', 'usd': 18, 'pkr': 5040, 'cat': 'Women Shoes', 'tag': 'Sandals', 'img': '/static/images/footwear/tan-crossover-platform-sandals.jpg', 'badge': 'Popular'},
    {'name': 'Black Low-Heel Classic Pumps', 'desc': 'Timeless black leather low-heel pump — perfect for office or evening.', 'usd': 20, 'pkr': 5600, 'cat': 'Women Shoes', 'tag': 'Pumps', 'img': '/static/images/footwear/black-low-heel-classic-pumps.jpg', 'badge': 'Trending'},
    {'name': 'Gold Glitter Open-Toe Mules', 'desc': 'Statement gold glitter mules with transparent acrylic block heel.', 'usd': 22, 'pkr': 6160, 'cat': 'Women Shoes', 'tag': 'Mules', 'img': '/static/images/footwear/gold-glitter-open-toe-mules.jpg', 'badge': 'New'},
    {'name': 'Black PVC T-Strap Stilettos', 'desc': 'Edgy black patent with clear PVC T-strap panel & red sole detail.', 'usd': 34, 'pkr': 9520, 'cat': 'Women Shoes', 'tag': 'Heels', 'img': '/static/images/footwear/black-pvc-t-strap-stilettos.jpg', 'badge': 'Popular'},
    {'name': 'Rose Gold Braided Heel Sandals', 'desc': 'Glamorous gold braided strap sandals with metallic rose-gold finish.', 'usd': 26, 'pkr': 7280, 'cat': 'Women Shoes', 'tag': 'Sandals', 'img': '/static/images/footwear/rose-gold-braided-heel-sandals.jpg', 'badge': 'Sale'},
    {'name': 'Crystal Butterfly Heeled Sandals', 'desc': 'Purple embellished sandals with rhinestone butterfly & kitten heel.', 'usd': 20, 'pkr': 5600, 'cat': 'Women Shoes', 'tag': 'Sandals', 'img': '/static/images/footwear/crystal-butterfly-heeled-sandals.jpg', 'badge': 'Trending'},
    {'name': 'Black Chain Wedge Loafers', 'desc': 'Knit-mesh black loafers with gold chain detail and wedge platform sole.', 'usd': 19, 'pkr': 5320, 'cat': 'Women Shoes', 'tag': 'Loafers', 'img': '/static/images/footwear/black-chain-wedge-loafers.jpg', 'badge': 'New'},
    {'name': 'Sky Blue High-Top Canvas', 'desc': 'Classic high-top canvas in bright sky blue with white rubber toe.', 'usd': 12, 'pkr': 3360, 'cat': 'Children Shoes', 'tag': 'Kids Sneakers', 'img': '/static/images/footwear/sky-blue-high-top-canvas.jpg', 'badge': 'Bestseller'},
    {'name': 'Blue Velcro Sport Sneakers', 'desc': 'Lightweight mesh sneakers with velcro strap in blue & neon yellow.', 'usd': 14, 'pkr': 3920, 'cat': 'Children Shoes', 'tag': 'Kids Sneakers', 'img': '/static/images/footwear/blue-velcro-sport-sneakers.jpg', 'badge': 'Popular'},
    {'name': 'Multi-Colour Fun Toddler Shoes', 'desc': 'Vibrant orange & blue velcro toddler shoes with grippy chunky sole.', 'usd': 11, 'pkr': 3080, 'cat': 'Children Shoes', 'tag': 'Toddler', 'img': '/static/images/footwear/multi-colour-fun-toddler-shoes.jpg', 'badge': 'New'},
    {'name': 'White Leather Baby Boots', 'desc': 'Soft white leather baby boots with zip closure and padded collar.', 'usd': 10, 'pkr': 2800, 'cat': 'Children Shoes', 'tag': 'Baby Shoes', 'img': '/static/images/footwear/white-leather-baby-boots.jpg', 'badge': 'Cute'},
    {'name': 'Rainbow Girls Sport Sneakers', 'desc': 'Eye-catching purple and hot-pink multi-colour girls running sneakers.', 'usd': 13, 'pkr': 3640, 'cat': 'Children Shoes', 'tag': 'Girls Sneakers', 'img': '/static/images/footwear/rainbow-girls-sport-sneakers.jpg', 'badge': 'Popular'},
    {'name': 'Navy & Orange Boys Hi-Top', 'desc': 'Smart navy blue hi-top with orange laces & tan leather trim for boys.', 'usd': 14, 'pkr': 3920, 'cat': 'Children Shoes', 'tag': 'Boys Shoes', 'img': '/static/images/footwear/navy-orange-boys-hi-top.jpg', 'badge': 'New'},
    {'name': 'Red Patent Baby Ballet Shoes', 'desc': 'Adorable red patent ballet shoes with satin ribbon bow for babies.', 'usd': 9, 'pkr': 2520, 'cat': 'Children Shoes', 'tag': 'Baby Girls', 'img': '/static/images/footwear/red-patent-baby-ballet-shoes.jpg', 'badge': 'Cute'},
    {'name': 'Yellow Versace-Style Kids Loafers', 'desc': 'Bold yellow leather loafers with silver medallion badge for kids.', 'usd': 16, 'pkr': 4480, 'cat': 'Children Shoes', 'tag': 'Kids Loafers', 'img': '/static/images/footwear/yellow-versace-style-kids-loafers.jpg', 'badge': 'Bestseller'},
]

for p in footwear_products:
    cur.execute('''
        INSERT INTO products (name, description, price_usd, price_pkr, category, image, stock, is_featured, tag, badge)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (p['name'], p['desc'], p['usd'], p['pkr'], p['cat'], p['img'], 100, 0, p['tag'], p['badge']))

conn.commit()
conn.close()
print(f'Inserted {len(footwear_products)} footwear products successfully!')