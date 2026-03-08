"""
Product Catalog System with Nested Dictionaries
Data Engineering Implementation
"""

from collections import defaultdict
from typing import Dict, List, Any

catalog = {
    "ELEC001": {
        "name": "Laptop Pro 15",
        "price": 45000.0,
        "category": "electronics",
        "stock": 12,
        "rating": 4.5,
        "tags": ["computer", "portable", "work", "gaming"]
    },
    "ELEC002": {
        "name": "Smartphone X12",
        "price": 28000.0,
        "category": "electronics",
        "stock": 0,
        "rating": 4.2,
        "tags": ["mobile", "camera", "5g", "portable"]
    },
    "ELEC003": {
        "name": "Wireless Headphones",
        "price": 3500.0,
        "category": "electronics",
        "stock": 25,
        "rating": 4.0,
        "tags": ["audio", "bluetooth", "wireless", "music"]
    },
    "ELEC004": {
        "name": "Smart Watch Ultra",
        "price": 18000.0,
        "category": "electronics",
        "stock": 8,
        "rating": 4.3,
        "tags": ["wearable", "fitness", "smart", "portable"]
    },
    "ELEC005": {
        "name": "Tablet Pro 11",
        "price": 32000.0,
        "category": "electronics",
        "stock": 15,
        "rating": 4.1,
        "tags": ["tablet", "portable", "work", "entertainment"]
    },
    "CLOT001": {
        "name": "Denim Jacket",
        "price": 2500.0,
        "category": "clothing",
        "stock": 20,
        "rating": 4.0,
        "tags": ["casual", "denim", "outerwear", "unisex"]
    },
    "CLOT002": {
        "name": "Cotton T-Shirt",
        "price": 800.0,
        "category": "clothing",
        "stock": 0,
        "rating": 3.5,
        "tags": ["casual", "cotton", "summer", "basic"]
    },
    "CLOT003": {
        "name": "Running Shoes",
        "price": 3200.0,
        "category": "clothing",
        "stock": 18,
        "rating": 4.4,
        "tags": ["sports", "running", "athletic", "comfortable"]
    },
    "CLOT004": {
        "name": "Winter Coat",
        "price": 4500.0,
        "category": "clothing",
        "stock": 12,
        "rating": 4.6,
        "tags": ["winter", "warm", "outerwear", "formal"]
    },
    "BOOK001": {
        "name": "Python Programming Guide",
        "price": 1200.0,
        "category": "books",
        "stock": 30,
        "rating": 4.7,
        "tags": ["programming", "python", "technical", "educational"]
    },
    "BOOK002": {
        "name": "Data Science Handbook",
        "price": 1800.0,
        "category": "books",
        "stock": 0,
        "rating": 4.5,
        "tags": ["data-science", "technical", "analytics", "educational"]
    },
    "BOOK003": {
        "name": "Fiction Novel Collection",
        "price": 900.0,
        "category": "books",
        "stock": 25,
        "rating": 3.9,
        "tags": ["fiction", "literature", "entertainment", "story"]
    },
    "FOOD001": {
        "name": "Organic Honey",
        "price": 450.0,
        "category": "food",
        "stock": 40,
        "rating": 4.8,
        "tags": ["organic", "natural", "sweet", "healthy"]
    },
    "FOOD002": {
        "name": "Premium Coffee Beans",
        "price": 1200.0,
        "category": "food",
        "stock": 0,
        "rating": 4.6,
        "tags": ["coffee", "premium", "beverage", "aromatic"]
    },
    "FOOD003": {
        "name": "Dark Chocolate Box",
        "price": 750.0,
        "category": "food",
        "stock": 35,
        "rating": 4.4,
        "tags": ["chocolate", "sweet", "dessert", "gift"]
    }
}

def search_by_tag(tag: str) -> Dict[str, Dict[str, Any]]:
    tagged_products = defaultdict(dict)
    
    for sku, product in catalog.items():
        tags = product.get('tags', [])
        if tag in tags:
            tagged_products[sku] = product
    
    return dict(tagged_products)

def out_of_stock() -> Dict[str, Dict[str, Any]]:
    return {
        sku: product 
        for sku, product in catalog.items() 
        if product.get('stock', 0) == 0
    }

def price_range(min_price: float, max_price: float) -> Dict[str, Dict[str, Any]]:
    return {
        sku: product 
        for sku, product in catalog.items() 
        if min_price <= product.get('price', 0) <= max_price
    }

def category_summary() -> Dict[str, Dict[str, float]]:
    category_data = defaultdict(list)
    
    for product in catalog.values():
        category = product.get('category', 'unknown')
        category_data[category].append(product)
    
    summary = {}
    for category, products in category_data.items():
        count = len(products)
        avg_price = sum(p.get('price', 0) for p in products) / count if count > 0 else 0
        avg_rating = sum(p.get('rating', 0) for p in products) / count if count > 0 else 0
        
        summary[category] = {
            'count': count,
            'avg_price': round(avg_price, 2),
            'avg_rating': round(avg_rating, 2)
        }
    
    return summary

def apply_discount(category: str, percent: float) -> Dict[str, Dict[str, Any]]:
    discount_factor = 1 - (percent / 100)
    
    return {
        sku: {
            **product,
            'price': round(product['price'] * discount_factor, 2) 
            if product.get('category') == category 
            else product['price']
        }
        for sku, product in catalog.items()
    }

def merge_catalogs(cat1: Dict[str, Dict[str, Any]], cat2: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    return cat1 | cat2

if __name__ == "__main__":
    print("=== PRODUCT CATALOG SYSTEM ===\n")
    
    print("1. Products with 'portable' tag:")
    portable_products = search_by_tag('portable')
    for sku, product in portable_products.items():
        print(f"  {sku}: {product['name']} - {product['price']}")
    print()
    
    print("2. Out of stock products:")
    out_stock = out_of_stock()
    for sku, product in out_stock.items():
        print(f"  {sku}: {product['name']} (Stock: {product['stock']})")
    print()
    
    print("3. Products in price range 1000-5000:")
    price_filtered = price_range(1000, 5000)
    for sku, product in price_filtered.items():
        print(f"  {sku}: {product['name']} - {product['price']}")
    print()
    
    print("4. Category Summary:")
    summary = category_summary()
    for category, data in summary.items():
        print(f"  {category}: {data}")
    print()
    
    print("5. Electronics with 10% discount:")
    discounted_catalog = apply_discount('electronics', 10)
    for sku, product in discounted_catalog.items():
        if product['category'] == 'electronics':
            original_price = catalog[sku]['price']
            print(f"  {sku}: {product['name']} - {original_price} -> {product['price']}")
    print()
    
    print("6. Merge catalogs example:")
    small_catalog1 = {
        "TEMP001": {"name": "Temp Product 1", "price": 1000, "category": "temp", "stock": 5, "rating": 4.0, "tags": ["temp"]},
        "ELEC001": {"name": "Updated Laptop", "price": 40000, "category": "electronics", "stock": 15, "rating": 4.6, "tags": ["computer"]}
    }
    small_catalog2 = {
        "TEMP002": {"name": "Temp Product 2", "price": 2000, "category": "temp", "stock": 3, "rating": 3.5, "tags": ["temp"]},
        "ELEC001": {"name": "Conflict Laptop", "price": 42000, "category": "electronics", "stock": 10, "rating": 4.7, "tags": ["computer"]}
    }
    
    merged = merge_catalogs(small_catalog1, small_catalog2)
    print(f"  Merged catalog has {len(merged)} products")
    print(f"  ELEC001 (conflict): {merged['ELEC001']['name']} - {merged['ELEC001']['price']}")
    print()
