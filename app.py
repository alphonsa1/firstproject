from flask import Flask, render_template
import json

app = Flask(__name__)

# Dummy jewellery products data with Indian Rupee pricing
# Using high-quality jewellery images from Unsplash
JEWELLERY_PRODUCTS = [
    {
        "id": 1,
        "name": "Diamond Solitaire Ring",
        "category": "Rings",
        "description": "Exquisite 1-carat diamond solitaire ring crafted in 22K gold. Perfect for engagements and special occasions.",
        "price": 125000,
        "image": "https://images.unsplash.com/photo-1603561591411-07134e71a2a9?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Diamond",
        "weight": "2.5 grams"
    },
    {
        "id": 2,
        "name": "Kundan Choker Set",
        "category": "Necklaces",
        "description": "Traditional Kundan choker necklace set with matching earrings. Handcrafted by skilled artisans.",
        "price": 85000,
        "image": "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Kundan, Precious Stones",
        "weight": "45 grams"
    },
    {
        "id": 3,
        "name": "Pearl Drop Earrings",
        "category": "Earrings",
        "description": "Elegant pearl drop earrings with gold accents. Classic design that never goes out of style.",
        "price": 25000,
        "image": "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, South Sea Pearls",
        "weight": "8 grams"
    },
    {
        "id": 4,
        "name": "Gold Chain Bracelet",
        "category": "Bracelets",
        "description": "Heavy gold chain bracelet with intricate link design. A statement piece for any occasion.",
        "price": 65000,
        "image": "https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold",
        "weight": "35 grams"
    },
    {
        "id": 5,
        "name": "Antique Gold Necklace",
        "category": "Necklaces",
        "description": "Stunning antique-style gold necklace with traditional Indian motifs. Perfect for weddings and festivals.",
        "price": 95000,
        "image": "https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Enamel Work",
        "weight": "60 grams"
    },
    {
        "id": 6,
        "name": "Ruby and Diamond Ring",
        "category": "Rings",
        "description": "Beautiful ruby and diamond cluster ring. The vibrant red ruby is surrounded by sparkling diamonds.",
        "price": 75000,
        "image": "https://images.unsplash.com/photo-1605100804763-247f67b3557e?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Ruby, Diamonds",
        "weight": "4 grams"
    },
    {
        "id": 7,
        "name": "Jhumka Earrings",
        "category": "Earrings",
        "description": "Traditional jhumka earrings with intricate filigree work. A classic Indian jewellery piece.",
        "price": 35000,
        "image": "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Kundan",
        "weight": "12 grams"
    },
    {
        "id": 8,
        "name": "Tennis Gold Bracelet",
        "category": "Bracelets",
        "description": "Elegant tennis bracelet with alternating diamonds and gold beads. Timeless sophistication.",
        "price": 120000,
        "image": "https://images.unsplash.com/photo-1611955167811-4711904bb5f0?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Diamonds",
        "weight": "18 grams"
    },
    {
        "id": 9,
        "name": "Temple Jewellery Set",
        "category": "Sets",
        "description": "Complete temple jewellery set including necklace, earrings, and maang tikka. Traditional South Indian design.",
        "price": 150000,
        "image": "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Precious Stones",
        "weight": "120 grams"
    },
    {
        "id": 10,
        "name": "Emerald Pendant Necklace",
        "category": "Necklaces",
        "description": "Gorgeous emerald pendant necklace on a delicate gold chain. The emerald is of exceptional quality.",
        "price": 110000,
        "image": "https://images.unsplash.com/photo-1596944924616-7b38e7cfac36?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Emerald, Diamonds",
        "weight": "25 grams"
    },
    {
        "id": 11,
        "name": "Polki Choker",
        "category": "Necklaces",
        "description": "Exquisite Polki choker with uncut diamonds set in traditional Indian style. Heirloom quality piece.",
        "price": 180000,
        "image": "https://images.unsplash.com/photo-1596944924616-7b38e7cfac36?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold, Polki Diamonds",
        "weight": "55 grams"
    },
    {
        "id": 12,
        "name": "Gold Bangle Set",
        "category": "Bangles",
        "description": "Set of six gold bangles with intricate engravings. Traditional design with modern finish.",
        "price": 95000,
        "image": "https://images.unsplash.com/photo-1611955167811-4711904bb5f0?w=800&h=800&fit=crop&q=80",
        "material": "22K Gold",
        "weight": "80 grams"
    }
]

def format_currency(amount):
    """Format amount as Indian Rupee"""
    return f"₹{amount:,}"

@app.route('/')
def index():
    """Home page displaying all jewellery products"""
    return render_template('index.html', products=JEWELLERY_PRODUCTS, format_currency=format_currency)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    product = next((p for p in JEWELLERY_PRODUCTS if p["id"] == product_id), None)
    if product:
        return render_template('product_detail.html', product=product, format_currency=format_currency)
    return "Product not found", 404

@app.route('/category/<category>')
def category_page(category):
    """Category page displaying products of a specific category"""
    category_products = [p for p in JEWELLERY_PRODUCTS if p["category"].lower() == category.lower()]
    return render_template('category.html', products=category_products, category=category, format_currency=format_currency)

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
