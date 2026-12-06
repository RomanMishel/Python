def mango(quantity, price):
    count = 0
    total = 0
    for x in range(1,quantity + 1, 1):
        count +=1
        if count % 3 == 0:
            continue
        total += price
    return total