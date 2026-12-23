def order_info(product, price, count=1, delivery=15000):
    products_total = price * count
    total = products_total + delivery
    return f"""Mahsulot: {product}
Bitta narxi: {price}
Soni: {count}
Mahsulotlar jami: {products_total}
Yetkazib berish: {delivery}
Umumiy to'lov: {total}"""

print(order_info("Klaviatura", 100000, 2))