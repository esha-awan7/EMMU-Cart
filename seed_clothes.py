import sqlite3

conn = sqlite3.connect('data/database.db')
cur = conn.cursor()

clothes_products = [
    ('Teal Embroidered Kurti Set', 'Clothing item', 11.51, 3200, 'Clothing', '/static/images/clothes/teal-embroidered-kurti-set.webp', 100, 0),
    ('Hot Pink Anarkali Suit', 'Clothing item', 16.19, 4500, 'Clothing', '/static/images/clothes/hot-pink-anarkali-suit.webp', 100, 0),
    ('Mint Green Formal Suit', 'Clothing item', 20.86, 5800, 'Clothing', '/static/images/clothes/mint-green-formal-suit.webp', 100, 0),
    ('Maroon Embroidered 3-Piece', 'Clothing item', 15.11, 4200, 'Clothing', '/static/images/clothes/maroon-embroidered-3-piece.webp', 100, 0),
    ('Printed Casual Maxi', 'Clothing item', 10.07, 2800, 'Clothing', '/static/images/clothes/printed-casual-maxi.webp', 100, 0),
    ('Yellow Bridal Gharara', 'Clothing item', 43.17, 12000, 'Bridal', '/static/images/clothes/yellow-bridal-gharara.webp', 100, 0),
    ('Teal Embroidered Formal', 'Clothing item', 23.38, 6500, 'Clothing', '/static/images/clothes/teal-embroidered-formal.webp', 100, 0),
    ('Navy Sharara Set', 'Clothing item', 19.78, 5500, 'Clothing', '/static/images/clothes/navy-sharara-set.webp', 100, 0),
    ('Teal Bridal Suit', 'Clothing item', 35.25, 9800, 'Bridal', '/static/images/clothes/teal-bridal-suit.webp', 100, 0),
    ('Floral Midi Dress', 'Clothing item', 12.59, 3500, 'Western', '/static/images/clothes/floral-midi-dress.webp', 100, 0),
    ('Burgundy Evening Gown', 'Clothing item', 17.27, 4800, 'Western', '/static/images/clothes/burgundy-evening-gown.webp', 100, 0),
    ('Girls Navy Lehenga', 'Clothing item', 11.51, 3200, 'Kids', '/static/images/clothes/girls-navy-lehenga.webp', 100, 0),
    ('Girls Green Anarkali', 'Clothing item', 10.07, 2800, 'Kids', '/static/images/clothes/girls-green-anarkali.webp', 100, 0),
    ('Girls Black Lehenga', 'Clothing item', 8.99, 2500, 'Kids', '/static/images/clothes/girls-black-lehenga.webp', 100, 0),
    ('Red Bridal Lehenga', 'Clothing item', 64.75, 18000, 'Bridal', '/static/images/clothes/red-bridal-lehenga.webp', 100, 0),
    ('Kids Traditional Dress', 'Clothing item', 7.91, 2200, 'Kids', '/static/images/clothes/kids-traditional-dress.webp', 100, 0),
    ('Boys Sherwani Set', 'Clothing item', 10.07, 2800, 'Kids', '/static/images/clothes/boys-sherwani-set.webp', 100, 0),
    ('Olive Green Formal Suit', 'Clothing item', 18.71, 5200, 'Clothing', '/static/images/clothes/olive-green-formal-suit.webp', 100, 0),
    ('Blush Bridal Lehenga', 'Clothing item', 79.14, 22000, 'Bridal', '/static/images/clothes/blush-bridal-lehenga.webp', 100, 0),
    ('Charcoal Mens Shalwar Kameez', 'Clothing item', 10.07, 2800, 'Men', '/static/images/clothes/charcoal-mens-shalwar-kameez.webp', 100, 0),
    ('Maroon Printed Sherwani Jacket', 'Clothing item', 17.27, 4800, 'Men', '/static/images/clothes/maroon-printed-sherwani-jacket.webp', 100, 0),
    ('Grey Waistcoat Kurta Set', 'Clothing item', 13.67, 3800, 'Men', '/static/images/clothes/grey-waistcoat-kurta-set.webp', 100, 0),
    ('Olive Green Shalwar Kameez', 'Clothing item', 7.91, 2200, 'Men', '/static/images/clothes/olive-green-shalwar-kameez.jpg', 100, 0),
    ('Navy Blue Embroidered Kurta', 'Clothing item', 10.07, 2800, 'Men', '/static/images/clothes/navy-blue-embroidered-kurta.jpg', 100, 0),
    ('Classic White Shalwar Kameez', 'Clothing item', 6.47, 1800, 'Men', '/static/images/clothes/classic-white-shalwar-kameez.webp', 100, 0),
]

for p in clothes_products:
    cur.execute('''
        INSERT INTO products (name, description, price_usd, price_pkr, category, image, stock, is_featured)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', p)

conn.commit()
conn.close()
print(f'Inserted {len(clothes_products)} clothes products successfully!')