import sqlite3

conn = sqlite3.connect('data/database.db')
cur = conn.cursor()

# The original 8 home-page featured/trending products, restored with their real images
home_products = [
    # name, description, usd, pkr, category, tag, img, badge, is_featured, is_hero, rating, reviews_count
    ('AI Smart Watch', 'Smart wearable with AI-powered health tracking.', 45, 12600, 'Wearable', 'Smart Watch', '/static/images/home/ai-smart-watch.jpg', 'AI Featured', 1, 0, '★★★★★', 124),
    ('Wireless Earbuds Pro', 'Premium wireless earbuds with noise cancellation.', 32, 8960, 'Audio', 'Earbuds', '/static/images/home/wireless-earbuds-pro.jpg', 'Hot Deal', 1, 0, '★★★★★', 89),
    ('Floral Lawn Suit', 'Beautiful floral printed lawn suit for summer.', 12, 3360, 'Clothing', 'Lawn Suit', '/static/images/home/floral-lawn-suit.jpg', 'Best Seller', 1, 0, '★★★★★', 156),
    ('Leather Handbag', 'Elegant genuine leather handbag for everyday use.', 30, 8400, 'Handbags', 'Handbag', '/static/images/home/leather-handbag.jpg', 'Premium', 1, 1, '★★★★★', 78),
    ('Vitamin C Serum', 'Brightening vitamin C serum for glowing skin.', 8, 2240, 'Skincare', 'Serum', '/static/images/home/vitamin-c-serum.jpg', '', 1, 0, '★★★★★', 0),
    ('Gold Hoop Earrings', 'Classic gold-toned hoop earrings.', 10, 2800, 'earring', 'Earrings', '/static/images/home/gold-hoop-earrings.jpg', 'New', 1, 0, '★★★★★', 0),
    ('Running Shoes Pro', 'Lightweight running shoes for daily workouts.', 27, 7560, 'Men Shoes', 'Sneakers', '/static/images/home/running-shoes-pro.jpg', 'Best Seller', 1, 0, '★★★★★', 0),
    ('Aesthetic Mug Set', 'Cute aesthetic ceramic mug set for your kitchen.', 6, 1680, 'Kitchen', 'Mug Set', '/static/images/home/aesthetic-mug-set.jpg', '', 1, 0, '★★★★★', 0),
]

for p in home_products:
    cur.execute('''
        INSERT INTO products (name, description, price_usd, price_pkr, category, tag, image, badge, is_featured, is_hero, stock, rating, reviews_count)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[8], p[9], 100, p[10], p[11]))

conn.commit()
conn.close()
print(f'Inserted {len(home_products)} home featured products successfully!')
