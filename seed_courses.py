import sqlite3

conn = sqlite3.connect('data/database.db')
cur = conn.cursor()

courses = [
    ('Web Development', 'Learn HTML CSS JavaScript and responsive designing.', 25, 7000, '6 weeks', 'https://images.unsplash.com/photo-1498050108023-c5249f4df085'),
    ('Graphic Designing', 'Learn Photoshop Illustrator and Canva professionally.', 20, 5500, '4 weeks', 'https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d'),
    ('Freelancing', 'Learn Fiverr Upwork and client hunting professionally.', 18, 5000, '3 weeks', 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3'),
    ('Digital Marketing', 'Learn SEO Facebook Ads and social media marketing.', 22, 6000, '5 weeks', 'https://images.unsplash.com/photo-1552664730-d307ca884978'),
    ('Video Editing', 'Learn Premiere Pro After Effects and cinematic editing.', 19, 5200, '4 weeks', 'https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e'),
    ('Shopify Dropshipping', 'Create Shopify stores and learn product hunting.', 24, 6800, '5 weeks', 'https://images.unsplash.com/photo-1522202176988-66273c2fd55f'),
]

for c in courses:
    cur.execute('''
        INSERT INTO courses (title, description, price_usd, price_pkr, duration, image)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', c)

conn.commit()
conn.close()
print(f'Inserted {len(courses)} courses successfully!')
