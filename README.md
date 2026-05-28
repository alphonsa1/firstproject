# Royal Jewels - Jewellery Website

A functional jewellery e-commerce website built with Python Flask, featuring Indian Rupee pricing and dummy product content.

## Features

- **Product Catalog**: Browse through various jewellery categories (Rings, Necklaces, Earrings, Bracelets, Bangles, Sets)
- **Product Details**: Detailed product pages with specifications, pricing, and descriptions
- **Category Filtering**: View products by category
- **Indian Rupee Pricing**: All prices displayed in Indian Rupees (₹)
- **Responsive Design**: Modern, mobile-friendly UI
- **Dummy Content**: Pre-populated with 12 sample jewellery products

## Installation

1. Install Python 3.7 or higher

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask development server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
jewellery/
├── app.py                 # Flask application main file
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page with product listing
│   ├── product_detail.html  # Individual product page
│   ├── category.html     # Category-specific product listing
│   └── about.html        # About page
└── static/
    └── css/
        └── style.css     # Stylesheet for the website
```

## Product Data

The website includes 12 dummy jewellery products across different categories:
- Rings (Diamond Solitaire, Ruby and Diamond)
- Necklaces (Kundan Choker, Antique Gold, Emerald Pendant, Polki Choker)
- Earrings (Pearl Drop, Jhumka)
- Bracelets (Gold Chain, Tennis Gold)
- Bangles (Gold Bangle Set)
- Sets (Temple Jewellery Set)

All products include:
- Product name and description
- Category classification
- Material specifications
- Weight information
- Pricing in Indian Rupees (₹)

## Technologies Used

- **Python 3**: Backend programming language
- **Flask**: Web framework
- **HTML5**: Markup language
- **CSS3**: Styling and layout
- **Jinja2**: Template engine (included with Flask)

## Notes

- Product images use placeholder images (via.placeholder.com) as actual image files are not included
- This is a functional demonstration website with dummy content
- All pricing and product information is fictional

## License

This project is created for demonstration purposes.
