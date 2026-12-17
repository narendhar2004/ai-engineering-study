def sort_products(products: list[tuple[str, float, float]]) -> list[tuple[str, float, float]]:
    return sorted(products, key=lambda item: (-item[2], item[1]))

products = [
    ("Mechanical Keyboard", 4500.0, 4.5),
    ("Wireless Mouse", 1200.0, 4.7),
    ("USB-C Hub", 1800.0, 4.5),
    ("Laptop Stand", 950.0, 4.7),
    ("Webcam", 3200.0, 4.2),
]

sorted_products = sort_products(products)
print("=== Sorted Products (BEst Rating, Lowest Price) ===")
for item in sorted_products:
    print(f"{item[0]} - Rs. {item[1]} (Rating: {item[2]})")