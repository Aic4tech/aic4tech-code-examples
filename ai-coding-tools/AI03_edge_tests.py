def discount(price, percent):
    if price < 0 or not 0 <= percent <= 100:
        raise ValueError("bad input")
    return round(price * (1 - percent/100), 2)
for args, expected in [((100,10),90.0),((0,50),0.0),((100,100),0.0)]:
    assert discount(*args) == expected
print("all edge tests passed")
