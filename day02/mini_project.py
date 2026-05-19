inventory = [
    {"name": "Laptop",   "price": 75000, "rating": 4.2, "stock": 10},
    {"name": "Phone",    "price": 25000, "rating": 4.5, "stock": 0},
    {"name": "Tablet",   "price": 35000, "rating": 3.9, "stock": 5},
    {"name": "Watch",    "price": 15000, "rating": 4.7, "stock": 8},
    {"name": "Earbuds",  "price":  3000, "rating": 4.1, "stock": 15},
    {"name": "Monitor",  "price": 22000, "rating": 4.3, "stock": 0},
    {"name": "Keyboard", "price":  2500, "rating": 3.8, "stock": 20},
]

# Build these 5 functions using today's tools:

# 1. in_stock(inventory)

#    → list of products where stock > 0
def in_stock(inv):
    InStock = [i["name"] for i in inv if i["stock"]>0]
    return InStock


print(in_stock(inventory))


# 2. affordable(inventory, max_price)
#    → in-stock products below max_price
def affordable(inv, max_pr):
    # InStock = [i["name"] for i in inv if i["stock"]>0]
    Aff_Products = [i["name"] for i in inv if i["stock"]>0 and  i["price"] < max_pr ]
    return Aff_Products

print(affordable(inventory,5000))

# 3. top_rated(inventory, min_rating)
#    → names of products with rating >= min_rating
def top_rated(inv,min_rating):
    Products = [i["name"] for i in inv  if i["stock"]>0 and i["rating"] >min_rating]
    return Products
print(top_rated(inventory,4.0))



# 4. apply_discount(inventory, percent)
#    → new list with discounted prices (don't modify original)
def apply_discount(inv,per):
    discounted =  [
        {**i, "price": i["price"] - (i["price"] * per) / 100}
        for i in inv
    ]
    return discounted
print(apply_discount(inventory,25))
# 5. best_value(inventory)
#    → in-stock product with highest (rating / price) ratio
def best_value(inv):
    in_stock_only = [i for i in inv if i["stock"] > 0]  # filtered list
    ratios = [i["rating"]/i["price"] for i in in_stock_only]
    best_ratio = max(ratios)
    idx = ratios.index(best_ratio)
    return in_stock_only[idx] 

    
    

print(best_value(inventory))