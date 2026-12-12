def total(items):
    return sum(item["price"] for item in items)
try:
    print(total([{"price": 10}, {"cost": 5}]))
except KeyError as e:
    print("Missing key:", e, "-> check item shape before summing")
